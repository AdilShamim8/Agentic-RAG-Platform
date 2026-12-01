"""RetrievalConfig: the shipped defaults are the documented pipeline."""

from src.retrieval.types import RetrievalConfig


def test_defaults():
    cfg = RetrievalConfig()
    assert cfg.strategy == "hybrid_reranked"
    assert cfg.top_k == 10
    assert cfg.candidate_count == 50
    assert cfg.similarity_threshold == 0.2
    assert cfg.reranker_top_k == 5
    assert cfg.filters is None
