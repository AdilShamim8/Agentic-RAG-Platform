"""Rate limiting: backend resolution + the never-take-auth-down fallback."""

from apps.api.app.core import rate_limit as rl


async def test_memory_backend(monkeypatch):
    monkeypatch.setattr(rl, "_login_limiter", None)
    monkeypatch.setattr(rl.settings, "rate_limit_backend", "memory")
    limiter = await rl.get_login_limiter()
    assert isinstance(limiter, rl.InMemoryLoginRateLimiter)
    assert rl.current_limiter_backend() == "memory"


async def test_unreachable_redis_falls_back_in_memory(monkeypatch):
    # RATE_LIMIT_BACKEND=redis with Redis down must NEVER take auth down
    monkeypatch.setattr(rl, "_login_limiter", None)
    monkeypatch.setattr(rl.settings, "rate_limit_backend", "redis")
    monkeypatch.setattr(rl.settings, "redis_url", "redis://127.0.0.1:1/0")
    limiter = await rl.get_login_limiter()
    assert isinstance(limiter, rl.InMemoryLoginRateLimiter)
    assert rl.current_limiter_backend() == "memory"


def test_unresolved_before_first_resolution(monkeypatch):
    monkeypatch.setattr(rl, "_login_limiter", None)
    assert rl.current_limiter_backend() == "unresolved"
