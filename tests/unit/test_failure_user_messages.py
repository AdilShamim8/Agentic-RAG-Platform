"""Core: every failure state has a distinct, non-empty user-safe message."""

from src.core.failures import USER_MESSAGES, Failure, user_message


def test_every_member_covered_exactly_once():
    assert set(USER_MESSAGES) == set(Failure)
    assert len(USER_MESSAGES) == len(set(USER_MESSAGES.values()))


def test_messages_are_user_safe():
    for failure in Failure:
        msg = user_message(failure)
        assert msg and len(msg) > 10
        assert "traceback" not in msg.lower() and "error:" not in msg.lower()
