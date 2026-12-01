"""Agent state: deterministic loop detection over the last two tool calls."""

from src.agents.state import AgentState


def _state():
    return AgentState(
        query="q",
        user_id="u",
        user_role="employee",
        user_permissions=frozenset(),
        user_projects=frozenset(),
        conversation_id="c",
        trace_id="t",
    )


def test_repeated_call_is_loop():
    s = _state()
    args = {"query": "same"}
    s.record_tool_call("search_documents", args)
    s.record_tool_call("search_documents", args)
    assert s.is_looping("search_documents", args)


def test_interleaved_different_call_not_loop():
    s = _state()
    s.record_tool_call("search_documents", {"query": "a"})
    s.record_tool_call("search_by_date", {"query": "a"})
    assert not s.is_looping("search_documents", {"query": "a"})


def test_changed_args_not_loop():
    s = _state()
    s.record_tool_call("search_documents", {"query": "a"})
    s.record_tool_call("search_documents", {"query": "a"})
    assert not s.is_looping("search_documents", {"query": "different"})


def test_first_calls_never_loop():
    s = _state()
    assert not s.is_looping("search_documents", {})
