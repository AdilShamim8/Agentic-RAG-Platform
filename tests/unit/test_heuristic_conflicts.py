"""Conflict heuristics: same unit pattern, different values, different docs."""

from src.agents.conflict_detector import heuristic_conflicts
from src.retrieval.types import ScoredChunk


def _chunk(cid, doc, content):
    return ScoredChunk(
        chunk_id=cid, document_id=doc, document_title=f"Doc {doc}", content=content, score=1.0
    )


def test_different_values_across_docs_conflict():
    chunks = [
        _chunk("a", "d1", "Employees may work 3 days per week remotely."),
        _chunk("b", "d2", "The policy allows 2 days per week of remote work."),
    ]
    conflicts = heuristic_conflicts(chunks)
    assert len(conflicts) == 1
    assert {conflicts[0].a_chunk_id, conflicts[0].b_chunk_id} == {"a", "b"}


def test_identical_values_never_conflict():
    chunks = [
        _chunk("a", "d1", "3 days per week"),
        _chunk("b", "d2", "3 days per week"),
    ]
    assert heuristic_conflicts(chunks) == []


def test_same_document_never_conflicts_with_itself():
    chunks = [
        _chunk("a", "d1", "3 days per week"),
        _chunk("b", "d1", "2 days per week"),
    ]
    assert heuristic_conflicts(chunks) == []
