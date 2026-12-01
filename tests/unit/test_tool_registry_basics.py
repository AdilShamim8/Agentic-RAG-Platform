"""Tool registry: registration, listing, and unknown-tool handling."""

from src.agents.tools.registry import get_tool, list_tools


def test_known_tools_registered():
    names = {t.name for t in list_tools()}
    assert {"search_documents", "search_by_date", "memory_search"} <= names


def test_get_tool_known_and_unknown():
    assert get_tool("search_documents") is not None
    assert get_tool("no_such_tool") is None


def test_registered_tool_carries_contract():
    tool = get_tool("search_documents")
    assert tool.description
    assert isinstance(tool.schema, dict)
    assert "properties" in tool.schema
