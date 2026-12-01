"""Freshness boost: expired 0.5x, currently-effective 1.1x, future 1.0x, re-sorted."""

from datetime import date, timedelta

from src.retrieval.freshness import apply_freshness_boost
from src.retrieval.types import ScoredChunk

TODAY = date.today()


def _c(i, score, **kw):
    base = {
        "chunk_id": f"c{i}",
        "document_id": "d",
        "document_title": "T",
        "content": "x",
        "score": score,
    }
    base.update(kw)
    return ScoredChunk(**base)


def test_boost_multipliers_and_resort():
    chunks = [
        _c(1, 1.0, effective_to=TODAY - timedelta(days=1)),  # expired
        _c(2, 1.0, effective_from=TODAY - timedelta(days=1)),  # current
        _c(3, 1.0, effective_from=TODAY + timedelta(days=1)),  # future
    ]
    out = apply_freshness_boost(chunks)
    by_id = {c.chunk_id: c.score for c in out}
    assert abs(by_id["c1"] - 0.5) < 1e-9
    assert abs(by_id["c2"] - 1.1) < 1e-9
    assert abs(by_id["c3"] - 1.0) < 1e-9
    assert out[0].chunk_id == "c2"  # re-sorted by adjusted score


def test_empty_list_ok():
    assert apply_freshness_boost([]) == []
