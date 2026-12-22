"""Config: app_env is a closed vocabulary — anything else is a startup error."""

import pytest
from pydantic import ValidationError

from apps.api.app.core.config import Settings

ENV = {
    "APP_SECRET_KEY": "x" * 64,
    "JWT_SECRET": "x" * 64,
    "DATABASE_URL": "postgresql+asyncpg://u:p@localhost:5432/d",
}


def _apply(monkeypatch: pytest.MonkeyPatch) -> None:
    # monkeypatch (not os.environ.update): the bare update leaked the
    # throwaway DATABASE_URL into every later test in the same process
    # (found 2026-12-22 while bisecting the golden-regression poisoning).
    for key, value in ENV.items():
        monkeypatch.setenv(key, value)


def test_valid_envs(monkeypatch: pytest.MonkeyPatch):
    _apply(monkeypatch)
    assert Settings(app_env="dev").app_env == "dev"
    assert Settings(app_env="prod").app_env == "prod"


def test_invalid_env_rejected(monkeypatch: pytest.MonkeyPatch):
    _apply(monkeypatch)
    with pytest.raises(ValidationError):
        Settings(app_env="production-ish")
