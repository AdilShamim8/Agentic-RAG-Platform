"""Core: the failure taxonomy is exactly the 17 shipped states."""

from src.core.failures import Failure


def test_exactly_seventeen_states():
    assert len(Failure) == 17


def test_key_states_present():
    names = {f.name for f in Failure}
    assert {
        "INSUFFICIENT_EVIDENCE",
        "AGENT_LOOP",
        "HALLUCINATION_DETECTED",
        "CITATION_MISMATCH",
        "UNSAFE_CONTENT",
        "RATE_LIMIT",
        "DB_FAILURE",
    } <= names
