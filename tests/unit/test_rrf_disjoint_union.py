"""RRF: disjoint lists fuse as a union ordered by reciprocal score."""

from src.retrieval.hybrid import rrf_fuse
from src.retrieval.types import ScoredChunk


def _c(i, score=0.5):
    return ScoredChunk(
        chunk_id=f"c{i}", document_id="d1", document_title="T", content="x", score=score
    )


def test_disjoint_union_contains_all():
    dense = [_c(1), _c(2)]
    lex = [_c(3), _c(4)]
    fused = rrf_fuse(dense, lex, top_n=10)
    assert {c.chunk_id for c in fused} == {"c1", "c2", "c3", "c4"}


def test_top_rank_of_each_side_leads():
    dense = [_c(1), _c(2), _c(3)]
    lex = [_c(4), _c(5), _c(6)]
    fused = rrf_fuse(dense, lex, top_n=10, k=60)
    # both rank-1 chunks score 1/61, both rank-2 score 1/62: stable order
    assert fused[0].chunk_id == "c1"
    assert fused[1].chunk_id == "c4"
