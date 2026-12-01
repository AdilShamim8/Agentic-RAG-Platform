"""Classifier: the routing vocabulary is exactly the seven documented classes."""

from src.agents.classifier import QueryClass


def test_seven_classes():
    assert {c.value for c in QueryClass} == {
        "simple_factual",
        "comparative",
        "temporal",
        "multi_hop",
        "analytical",
        "ambiguous",
        "unsupported",
    }
