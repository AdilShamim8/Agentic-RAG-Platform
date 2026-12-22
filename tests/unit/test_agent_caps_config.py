"""Config: the agent caps in settings mirror the state-machine defaults."""

import pytest

from apps.api.app.core.config import Settings

ENV = {
    "APP_SECRET_KEY": "x" * 64,
    "JWT_SECRET": "x" * 64,
    "DATABASE_URL": "postgresql+asyncpg://u:p@localhost:5432/d",
}


def test_caps(monkeypatch: pytest.MonkeyPatch):
    # monkeypatch (not os.environ.update): the bare update leaked the
    # throwaway DATABASE_URL into every later test in the same process —
    # found live 2026-12-22: a full `pytest tests/unit tests/regression`
    # run made the golden-dataset regression subprocess read the poisoned
    # URL and report behavior=0.4 (tool failures) on a stack that works.
    for key, value in ENV.items():
        monkeypatch.setenv(key, value)
    s = Settings(_env_file=None)
    assert s.agent_max_steps == 8
    assert s.agent_global_timeout_seconds == 30
