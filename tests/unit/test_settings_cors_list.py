"""Config: CORS origins parse from a comma string, blanks dropped."""

import pytest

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


def test_cors_parse(monkeypatch: pytest.MonkeyPatch):
    _apply(monkeypatch)
    s = Settings(cors_origins="http://a:3000, http://b:3000 ,,")
    assert s.cors_origins_list == ["http://a:3000", "http://b:3000"]


def test_default_cors(monkeypatch: pytest.MonkeyPatch):
    _apply(monkeypatch)
    assert Settings(_env_file=None).cors_origins_list == ["http://localhost:3000"]
