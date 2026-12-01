"""Config: the agent caps in settings mirror the state-machine defaults."""

import os

from apps.api.app.core.config import Settings

ENV = {
    "APP_SECRET_KEY": "x" * 64,
    "JWT_SECRET": "x" * 64,
    "DATABASE_URL": "postgresql+asyncpg://u:p@localhost:5432/d",
}


def test_caps():
    os.environ.update(ENV)
    s = Settings(_env_file=None)
    assert s.agent_max_steps == 8
    assert s.agent_global_timeout_seconds == 30
