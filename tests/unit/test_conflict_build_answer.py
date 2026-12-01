"""Conflict reporter: deterministic answer citing BOTH sides with markers."""

from src.agents.conflict_detector import Conflict, build_conflict_answer
from src.retrieval.types import ScoredChunk


def _chunk(cid, doc, content):
    return ScoredChunk(
        chunk_id=cid, document_id=doc, document_title=f"Doc {doc}", content=content, score=1.0
    )


def test_both_sides_cited():
    chunks = {"a": _chunk("a", "d1", "3 days per week"), "b": _chunk("b", "d2", "2 days per week")}
    conflicts = [Conflict(a_chunk_id="a", b_chunk_id="b", topic="remote days")]
    out = build_conflict_answer(conflicts, chunks)
    assert "Doc d1" in out and "Doc d2" in out
    assert "[1]" in out and "[2]" in out
    assert "confirm which source is authoritative" in out


def test_unknown_chunk_ids_skipped_gracefully():
    conflicts = [Conflict(a_chunk_id="x", b_chunk_id="y", topic="t")]
    out = build_conflict_answer(conflicts, {})
    assert "confirm which source is authoritative" in out
