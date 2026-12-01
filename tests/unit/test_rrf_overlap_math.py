"""RRF: a chunk present in both lists accumulates reciprocal contributions."""

import math

from src.retrieval.hybrid import rrf_fuse
from src.retrieval.types import ScoredChunk


def _c(i, score=0.5):
    return ScoredChunk(
        chunk_id=f"c{i}", document_id="d1", document_title="T", content="x", score=score
    )


def test_overlap_chunk_outranks():
    dense = [_c(1), _c(2), _c(3)]
    lex = [_c(1), _c(2), _c(3)]
    fused = rrf_fuse(dense, lex, k=60)
    expected = 1 / (60 + 1) + 1 / (60 + 1)
    assert math.isclose(fused[0].score, expected, rel_tol=1e-12)
    assert fused[0].chunk_id == "c1"


def test_exact_reciprocal_sum():
    dense = [_c(1), _c(9)]  # ranks 1, 2
    lex = [_c(9), _c(1)]  # ranks 1, 2
    fused = {c.chunk_id: c.score for c in rrf_fuse(dense, lex, k=60)}
    assert math.isclose(fused["c1"], 1 / 61 + 1 / 62, rel_tol=1e-12)
    assert math.isclose(fused["c9"], 1 / 62 + 1 / 61, rel_tol=1e-12)
