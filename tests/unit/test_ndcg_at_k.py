"""Retrieval metrics: nDCG@k rewards ideal ordering."""

from src.evaluation.retrieval_metrics import ndcg_at_k


def test_ideal_ordering_is_one():
    assert abs(ndcg_at_k(["a", "b"], ["a", "b"], k=2) - 1.0) < 1e-9


def test_degraded_beats_reversed_not_ideal():
    degraded = ndcg_at_k(["x", "a"], ["a"], k=2)
    assert 0.0 < degraded < 1.0


def test_no_relevant_is_zero():
    assert ndcg_at_k(["x", "y"], ["a"], k=2) == 0.0
