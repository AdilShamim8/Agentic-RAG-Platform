"""RRF: empty inputs degrade to the non-empty side, never raise."""

from src.retrieval.hybrid import rrf_fuse
from src.retrieval.types import ScoredChunk


def _c(i, score=0.5):
    return ScoredChunk(
        chunk_id=f"c{i}", document_id="d1", document_title="T", content="x", score=score
    )


def test_both_empty():
    assert rrf_fuse([], []) == []


def test_dense_only_passthrough_order():
    dense = [_c(1, 0.9), _c(2, 0.8), _c(3, 0.7)]
    fused = rrf_fuse(dense, [], top_n=2)
    assert [c.chunk_id for c in fused] == ["c1", "c2"]


def test_lexical_only_passthrough_order():
    lex = [_c(5, 0.1), _c(6, 0.2)]
    fused = rrf_fuse([], lex)
    assert [c.chunk_id for c in fused] == ["c5", "c6"]
