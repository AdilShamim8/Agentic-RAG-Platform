"""Config: CORS origins parse from a comma string, blanks dropped."""

import os

from apps.api.app.core.config import Settings

ENV = {
    "APP_SECRET_KEY": "x" * 64,
    "JWT_SECRET": "x" * 64,
    "DATABASE_URL": "postgresql+asyncpg://u:p@localhost:5432/d",
}


def test_cors_parse():
    os.environ.update(ENV)
    s = Settings(cors_origins="http://a:3000, http://b:3000 ,,")
    assert s.cors_origins_list == ["http://a:3000", "http://b:3000"]


def test_default_cors():
    os.environ.update(ENV)
    assert Settings(_env_file=None).cors_origins_list == ["http://localhost:3000"]
