"""
LangChain Agent for NotebookLM-like Research
"""

import os
import ssl
import sqlite3
import certifi
import httpx
from typing import Annotated, TypedDict

# Fix SSL on Windows - patch httpx to use certifi
os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

_original_init = httpx.Client.__init__
def _patched_init(self, **kwargs):
    kwargs.setdefault("verify", False)
    _original_init(self, **kwargs)
httpx.Client.__init__ = _patched_init

_original_async_init = httpx.AsyncClient.__init__
def _patched_async_init(self, **kwargs):
    kwargs.setdefault("verify", False)
    _original_async_init(self, **kwargs)
httpx.AsyncClient.__init__ = _patched_async_init

from dotenv import load_dotenv
from langchain_core.messages import BaseMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.sqlite import SqliteSaver

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash")

if not GEMINI_API_KEY or not TAVILY_API_KEY:
    raise ValueError("Missing GEMINI_API_KEY or TAVILY_API_KEY in .env file")


class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], lambda x, y: x + y]
    approved_sources: list[dict]
    search_summary: str
    current_topic: str
    search_results: list[dict]
    user_approved: bool
    phase: str


SYSTEM_PROMPT = """You are an AI research assistant. Your job is to:

1. RESEARCH PHASE:
   - Accept a research topic from the user
   - Run 3-5 different Tavily searches with varied keywords
   - After ALL searches are done, list every source you found

2. You MUST end your response with SEARCH_COMPLETE on its own line, then list sources like this:

SEARCH_COMPLETE
SOURCE_START
Title: <exact title from search result>
URL: <exact url from search result>
Snippet: <brief description>
SOURCE_END
SOURCE_START
Title: <title>
URL: <url>
Snippet: <snippet>
SOURCE_END

3. SUMMARIZATION PHASE (when user sends approved sources):
   - Generate a comprehensive 3-5 paragraph summary using ONLY the provided sources
   - Cite sources with their URLs

IMPORTANT: You MUST use the exact SOURCE_START and SOURCE_END markers. Do not skip them."""


class ResearchAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=LLM_MODEL,
            google_api_key=GEMINI_API_KEY,
            temperature=0.7,
        )
        self.tavily_tool = TavilySearch(
            max_results=5,
            search_depth="basic",
        )
        self.tools = [self.tavily_tool]
        self.system_prompt = SYSTEM_PROMPT

        # SQLite connection for checkpointer
        self._conn = sqlite3.connect("agent_state.db", check_same_thread=False)
        self.checkpointer = SqliteSaver(self._conn)

        self.agent = create_react_agent(
            model=self.llm,
            tools=self.tools,
            prompt=self.system_prompt,
            checkpointer=self.checkpointer,
        )

    def format_sources_for_display(self, sources: list[dict]) -> str:
        formatted = "## Search Results Found:\n\n"
        for i, source in enumerate(sources, 1):
            formatted += f"{i}. **{source.get('title', 'Untitled')}**\n"
            formatted += f"   URL: {source.get('url', 'N/A')}\n"
            formatted += f"   Snippet: {source.get('snippet', 'No snippet available')}\n\n"
        return formatted


def initialize_agent() -> ResearchAgent:
    return ResearchAgent()


if __name__ == "__main__":
    print("🔬 Initializing Research Agent...")
    agent = initialize_agent()
    print("✅ Agent initialized!")
    print(f"Model: {LLM_MODEL}")
    print(f"Tools: {[t.name for t in agent.tools]}")
