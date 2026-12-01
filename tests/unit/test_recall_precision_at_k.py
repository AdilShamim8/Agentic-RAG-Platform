"""Retrieval metrics: recall/precision@k edge cases."""

from src.evaluation.retrieval_metrics import precision_at_k, recall_at_k


def test_perfect():
    assert recall_at_k(["a", "b"], ["a", "b"], k=2) == 1.0
    assert precision_at_k(["a", "b"], ["a", "b"], k=2) == 1.0


def test_empty_relevant():
    assert recall_at_k(["a"], [], k=2) == 0.0


def test_k_truncates():
    # only the first k retrieved count
    assert recall_at_k(["a", "b"], ["b"], k=1) == 0.0
    assert recall_at_k(["a", "b"], ["a"], k=1) == 1.0


def test_duplicates_in_retrieved_do_not_double_count():
    assert precision_at_k(["a", "a"], ["a"], k=2) == 0.5
