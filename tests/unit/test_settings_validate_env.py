"""Config: app_env is a closed vocabulary — anything else is a startup error."""

import os

import pytest
from pydantic import ValidationError

from apps.api.app.core.config import Settings

ENV = {
    "APP_SECRET_KEY": "x" * 64,
    "JWT_SECRET": "x" * 64,
    "DATABASE_URL": "postgresql+asyncpg://u:p@localhost:5432/d",
}


def test_valid_envs():
    os.environ.update(ENV)
    assert Settings(app_env="dev").app_env == "dev"
    assert Settings(app_env="prod").app_env == "prod"


def test_invalid_env_rejected():
    os.environ.update(ENV)
    with pytest.raises(ValidationError):
        Settings(app_env="production-ish")
