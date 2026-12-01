"""LLM economics: compute_cost follows the price table exactly."""

from src.llm.provider import PRICE_TABLE, compute_cost


def test_known_model_math():
    # gpt-4o-mini: $0.00015/$0.0006 per 1k tokens
    assert abs(compute_cost("gpt-4o-mini", 1500, 500) - (1.5 * 0.00015 + 0.5 * 0.0006)) < 1e-12


def test_unknown_model_is_free_by_contract():
    assert compute_cost("not-a-model", 1000, 1000) == 0.0


def test_table_shapes():
    for model, prices in PRICE_TABLE.items():
        assert prices["input"] > 0 and prices["output"] > 0, model
