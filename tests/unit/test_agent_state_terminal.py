"""Agent state: terminal transitions are explicit and failure-aware."""

from src.agents.state import AgentState, AgentStateName
from src.core.failures import Failure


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


def test_not_terminal_at_start():
    assert not _state().is_terminal()


def test_force_terminal_end_vs_failed():
    s = _state()
    s.force_terminal(reason="done")
    assert s.current_state == AgentStateName.END
    assert s.failure is None

    s2 = _state()
    s2.force_terminal(reason="loop", failure=Failure.AGENT_LOOP)
    assert s2.current_state == AgentStateName.FAILED
    assert s2.failure == Failure.AGENT_LOOP
    assert s2.is_terminal()
