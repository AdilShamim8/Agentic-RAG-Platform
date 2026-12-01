"""Evals: exactly the six shipped baselines."""

from evals.run import BASELINE_NAMES


def test_six_baselines():
    assert BASELINE_NAMES == [
        "baseline_1_naive",
        "baseline_2_dense",
        "baseline_3_lexical",
        "baseline_4_hybrid",
        "baseline_5_hybrid_reranked",
        "baseline_6_agentic",
    ]
