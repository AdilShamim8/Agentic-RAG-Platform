"""RRF: top_n truncates and the input lists are never mutated."""

from src.retrieval.hybrid import rrf_fuse
from src.retrieval.types import ScoredChunk


def _c(i, score=0.5):
    return ScoredChunk(
        chunk_id=f"c{i}", document_id="d1", document_title="T", content="x", score=score
    )


def test_top_n_truncates():
    dense = [_c(i) for i in range(1, 11)]
    fused = rrf_fuse(dense, [], top_n=3)
    assert len(fused) == 3


def test_inputs_untouched():
    dense = [_c(1, 0.9), _c(2, 0.1)]
    lex = [_c(1, 0.5), _c(3, 0.4)]
    rrf_fuse(dense, lex, top_n=5)
    assert dense[0].score == 0.9 and dense[1].score == 0.1
    assert lex[0].score == 0.5 and lex[1].score == 0.4


def test_fused_are_new_objects():
    dense = [_c(1, 0.9)]
    fused = rrf_fuse(dense, [], top_n=5)
    assert fused[0] is not dense[0]
