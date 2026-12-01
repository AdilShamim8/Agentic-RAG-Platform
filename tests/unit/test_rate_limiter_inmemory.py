"""Rate limiting: sliding window blocks, expires, resets (in-memory backend)."""

from apps.api.app.core.rate_limit import InMemoryLoginRateLimiter


async def test_block_after_max_failures():
    lim = InMemoryLoginRateLimiter(max_failures=3, window_seconds=300.0)
    for t in (1.0, 2.0, 3.0):
        assert not await lim.is_blocked("c", "u", now=t)
        await lim.record_failure("c", "u", now=t)
    assert await lim.is_blocked("c", "u", now=4.0)


async def test_window_expires():
    lim = InMemoryLoginRateLimiter(max_failures=2, window_seconds=10.0)
    await lim.record_failure("c", "u", now=1.0)
    await lim.record_failure("c", "u", now=2.0)
    assert await lim.is_blocked("c", "u", now=3.0)
    assert not await lim.is_blocked("c", "u", now=100.0)  # window slid past


async def test_reset_clears_everything():
    lim = InMemoryLoginRateLimiter(max_failures=1, window_seconds=300.0)
    await lim.record_failure("c", "u", now=1.0)
    await lim.reset()
    assert not await lim.is_blocked("c", "u", now=2.0)


async def test_keys_are_isolated():
    lim = InMemoryLoginRateLimiter(max_failures=1, window_seconds=300.0)
    await lim.record_failure("c1", "u", now=1.0)
    assert await lim.is_blocked("c1", "u", now=2.0)
    assert not await lim.is_blocked("c2", "u", now=2.0)
