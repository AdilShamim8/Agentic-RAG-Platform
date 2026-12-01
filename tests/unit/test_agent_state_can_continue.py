"""Agent state: continuation caps at steps and tool calls (boundaries exact)."""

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


def test_boundary_at_max_steps():
    s = _state()
    s.steps = s.max_steps - 1
    assert s.can_continue()
    s.steps = s.max_steps
    assert not s.can_continue()


def test_boundary_at_max_tool_calls():
    s = _state()
    s.tool_calls = s.max_tool_calls - 1
    assert s.can_continue()
    s.tool_calls = s.max_tool_calls
    assert not s.can_continue()


def test_default_caps():
    s = _state()
    assert (s.max_steps, s.max_tool_calls, s.max_replans, s.global_timeout_s) == (8, 10, 1, 30)
