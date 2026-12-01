"""Memory policy: expired or low-confidence memories are evicted."""

from datetime import UTC, datetime, timedelta

from src.memory.policy import should_evict


class _Mem:
    def __init__(self, confidence=0.9, expires_at=None):
        self.confidence = confidence
        self.expires_at = expires_at


def test_expired_evicted():
    assert should_evict(_Mem(expires_at=datetime.now(UTC) - timedelta(seconds=1))) is True


def test_low_confidence_evicted():
    assert should_evict(_Mem(confidence=0.29)) is True


def test_boundary_confidence_kept():
    assert should_evict(_Mem(confidence=0.3)) is False


def test_fresh_confident_kept():
    future = datetime.now(UTC) + timedelta(days=10)
    assert should_evict(_Mem(confidence=0.9, expires_at=future)) is False
