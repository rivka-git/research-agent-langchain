"""
Test Suite for NotebookLM-like Research Agent

Tests cover:
- Agent initialization
- Tavily tool integration
- Session management
- State persistence
- End-to-end research flow
"""

import pytest
import os
from unittest.mock import Mock, patch, MagicMock
from agent import ResearchAgent, initialize_agent, AgentState
from session import SessionManager, session_manager as _sm_module


class TestAgentInitialization:
    """Tests for agent initialization"""

    def test_agent_initializes_successfully(self):
        """Test that agent initializes without errors"""
        agent = initialize_agent()
        assert agent is not None
        assert isinstance(agent, ResearchAgent)

    def test_agent_has_required_tools(self):
        """Test that agent has Tavily search tool"""
        agent = initialize_agent()
        tool_names = [tool.name for tool in agent.tools]
        assert "tavily_search_results_json" in tool_names or "tavily" in str(
            tool_names
        ).lower()

    def test_agent_has_system_prompt(self):
        """Test that agent has a system prompt defined"""
        agent = initialize_agent()
        assert agent.system_prompt is not None
        assert len(agent.system_prompt) > 0
        assert "research" in agent.system_prompt.lower()

    def test_llm_configured_correctly(self):
        """Test that LLM is configured with correct model"""
        agent = initialize_agent()
        assert agent.llm is not None


class TestTavilyIntegration:
    """Tests for Tavily search tool integration"""

    @pytest.mark.skip(reason="Requires live Tavily API key")
    def test_tavily_search_returns_results(self):
        """Test that Tavily search returns structured results"""
        agent = initialize_agent()
        results = agent.search_web("Python programming")

        assert isinstance(results, (list, dict))
        if isinstance(results, list):
            assert len(results) > 0

    def test_format_sources_for_display(self):
        """Test source formatting for display"""
        agent = initialize_agent()

        mock_sources = [
            {
                "title": "Test Article",
                "url": "https://example.com",
                "snippet": "This is a test snippet",
            }
        ]

        formatted = agent.format_sources_for_display(mock_sources)

        assert "Test Article" in formatted
        assert "https://example.com" in formatted
        assert "test snippet" in formatted


class TestSessionManagement:
    """Tests for session management"""

    def test_session_manager_initializes(self):
        """Test session manager initialization"""
        manager = SessionManager()
        assert manager is not None

    def test_new_thread_id_returns_uuid(self):
        """Test that new_thread_id returns a valid UUID"""
        manager = SessionManager()
        thread_id = manager.new_thread_id()

        assert thread_id is not None
        assert len(thread_id) == 36
        assert "-" in thread_id

    def test_parse_sources_from_text(self):
        """Test parsing sources from agent response text"""
        sample_text = """
        SEARCH_COMPLETE
        SOURCE_START
        Title: Test Article
        URL: https://example.com
        Snippet: This is a test snippet
        SOURCE_END
        """
        sources = SessionManager.parse_sources_from_text(sample_text)
        assert len(sources) == 1
        assert sources[0]["title"] == "Test Article"
        assert sources[0]["url"] == "https://example.com"


class TestAgentState:
    """Tests for agent state management"""

    def test_agent_state_structure(self):
        """Test that AgentState has required fields"""
        # AgentState is a TypedDict, so we check its annotations
        required_fields = [
            "messages",
            "approved_sources",
            "search_summary",
            "current_topic",
            "search_results",
            "user_approved",
            "phase",
        ]

        # Check that all required fields are in the TypedDict annotations
        assert hasattr(AgentState, "__annotations__")
        for field in required_fields:
            assert field in AgentState.__annotations__


class TestSystemPrompt:
    """Tests for system prompt"""

    def test_system_prompt_mentions_research(self):
        """Test that system prompt mentions research role"""
        agent = initialize_agent()
        prompt = agent.system_prompt.lower()

        assert "research" in prompt
        assert "tavily" in prompt or "search" in prompt

    def test_system_prompt_mentions_human_approval(self):
        """Test that system prompt mentions human approval/HITL"""
        agent = initialize_agent()
        prompt = agent.system_prompt.lower()

        assert "user" in prompt or "human" in prompt or "approve" in prompt

    def test_system_prompt_mentions_summarization(self):
        """Test that system prompt mentions summarization"""
        agent = initialize_agent()
        prompt = agent.system_prompt.lower()

        assert "summar" in prompt


class TestEndToEnd:
    """End-to-end integration tests"""

    @pytest.mark.skip(reason="Requires live API keys and takes time")
    def test_full_research_flow(self):
        """Test complete research flow: topic -> search -> approval -> summary"""
        manager = SessionManager()

        # 1. Start session
        session_id = manager.start_session("Artificial Intelligence")
        assert session_id is not None

        # 2. Get initial state
        state = manager.get_session_state(session_id)
        assert state is not None
        assert state["current_topic"] == "Artificial Intelligence"

        # 3. Submit approval
        mock_approved_sources = [
            {
                "title": "AI Overview",
                "url": "https://example.com/ai",
                "snippet": "AI is transforming the world",
            }
        ]
        approval_result = manager.submit_source_approval(
            session_id, mock_approved_sources
        )
        assert "✅" in approval_result or "Approved" in approval_result

        # 4. Verify state is updated
        updated_state = manager.get_session_state(session_id)
        assert updated_state["user_approved"] is True

    def test_mock_search_flow(self):
        """Test research flow with mocked API calls"""
        with patch("agent.TavilySearchResults") as mock_tavily:
            # Mock Tavily to return sample results
            mock_tavily.return_value = MagicMock()
            mock_tavily.return_value.invoke.return_value = [
                {
                    "title": "Test Result 1",
                    "url": "https://test1.com",
                    "snippet": "Test snippet 1",
                },
                {
                    "title": "Test Result 2",
                    "url": "https://test2.com",
                    "snippet": "Test snippet 2",
                },
            ]

            manager = SessionManager()
            session_id = manager.start_session("Test Topic")

            assert session_id is not None


# Fixtures for pytest
@pytest.fixture
def agent():
    """Fixture providing initialized agent"""
    return initialize_agent()


@pytest.fixture
def session_manager_fixture():
    """Fixture providing session manager"""
    return SessionManager()


if __name__ == "__main__":
    print("🧪 Running tests for NotebookLM Research Agent...")
    pytest.main([__file__, "-v"])
