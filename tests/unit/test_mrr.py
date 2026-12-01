"""Retrieval metrics: MRR by first relevant rank."""

from src.evaluation.retrieval_metrics import mrr


def test_rank_one():
    assert mrr(["a", "b"], ["a"]) == 1.0


def test_rank_three():
    assert abs(mrr(["x", "y", "a"], ["a"]) - 1 / 3) < 1e-12


def test_missing_relevant_is_zero():
    assert mrr(["x", "y"], ["a"]) == 0.0


def test_best_rank_wins():
    assert mrr(["x", "a", "b"], ["a", "b"]) == 0.5
