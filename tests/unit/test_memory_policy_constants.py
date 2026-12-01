"""Memory policy: the shipped caps are the documented contract."""

from src.memory.policy import LOW_CONFIDENCE_EXPIRY_DAYS, MAX_MEMORIES_PER_USER


def test_constants():
    assert MAX_MEMORIES_PER_USER == 500
    assert LOW_CONFIDENCE_EXPIRY_DAYS == 30
