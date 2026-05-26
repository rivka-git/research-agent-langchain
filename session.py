"""
Session Management for Research Agent
"""

import uuid
import re
from typing import Generator

from langchain_core.messages import HumanMessage
from agent import ResearchAgent


class SessionManager:
    def __init__(self):
        self.agent_instance = ResearchAgent()
        self.db_path = "agent_state.db"

    def new_thread_id(self) -> str:
        return str(uuid.uuid4())

    def stream_research(self, topic: str, thread_id: str) -> Generator:
        """Start researching a topic, yields streamed chunks."""
        config = {"configurable": {"thread_id": thread_id}}
        message = HumanMessage(content=f"Research this topic thoroughly: {topic}")

        for chunk in self.agent_instance.agent.stream(
            {"messages": [message]},
            config=config,
            stream_mode="updates",
        ):
            yield chunk

    def extract_sources_from_chunks(self, chunks: list) -> list[dict]:
        """Extract sources directly from Tavily tool call results."""
        import json
        sources = []
        seen_urls = set()
        for chunk in chunks:
            for node_output in chunk.values():
                for msg in node_output.get("messages", []):
                    content = msg.content if isinstance(msg.content, str) else str(msg.content)
                    # Try to parse JSON results from Tavily
                    try:
                        data = json.loads(content)
                        results = data.get("results", [])
                        for r in results:
                            url = r.get("url", "")
                            if url and url not in seen_urls:
                                seen_urls.add(url)
                                sources.append({
                                    "title": r.get("title", "Untitled"),
                                    "url": url,
                                    "snippet": r.get("content", "")[:200],
                                })
                    except Exception:
                        pass
        return sources

    def stream_summarize(self, approved_sources: list[dict], thread_id: str) -> Generator:
        """Send approved sources and request summary, yields streamed chunks."""
        config = {"configurable": {"thread_id": thread_id}}

        sources_text = "\n".join(
            f"- Title: {s['title']}\n  URL: {s['url']}\n  Snippet: {s['snippet']}"
            for s in approved_sources
        )
        message = HumanMessage(
            content=f"The user approved these sources. Please generate a comprehensive summary:\n\n{sources_text}"
        )

        for chunk in self.agent_instance.agent.stream(
            {"messages": [message]},
            config=config,
            stream_mode="updates",
        ):
            yield chunk

    @staticmethod
    def parse_sources_from_text(text: str) -> list[dict]:
        """Extract structured sources from agent response text."""
        sources = []
        blocks = re.findall(r"SOURCE_START(.*?)SOURCE_END", text, re.DOTALL)
        for block in blocks:
            title = re.search(r"Title:\s*(.+)", block)
            url = re.search(r"URL:\s*(.+)", block)
            snippet = re.search(r"Snippet:\s*(.+)", block)
            if url:
                sources.append({
                    "title": title.group(1).strip() if title else "Untitled",
                    "url": url.group(1).strip(),
                    "snippet": snippet.group(1).strip() if snippet else "",
                })
        return sources
