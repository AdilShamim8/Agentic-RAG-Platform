"""Freshness: the Python mirror of the SQL predicate, boundaries included."""

from datetime import date

from src.retrieval.types import ScoredChunk


def _c(**kw):
    base = {
        "chunk_id": "a",
        "document_id": "d",
        "document_title": "T",
        "content": "x",
        "score": 1.0,
    }
    base.update(kw)
    return ScoredChunk(**base)


TODAY = date(2026, 6, 15)


def test_open_and_current_windows():
    assert _c().effective_from is None
    assert _c(effective_from=date(2026, 1, 1), effective_to=None) is not None


def test_effective_today_boundary():
    from src.retrieval.freshness import is_currently_effective

    # starts today -> effective
    assert is_currently_effective(_c(effective_from=TODAY), today=TODAY)
    # ends today -> still effective (>= today)
    assert is_currently_effective(_c(effective_to=TODAY), today=TODAY)
    # ended yesterday -> expired
    assert not is_currently_effective(_c(effective_to=date(2026, 6, 14)), today=TODAY)
    # starts tomorrow -> future-dated, excluded
    assert not is_currently_effective(_c(effective_from=date(2026, 6, 16)), today=TODAY)
