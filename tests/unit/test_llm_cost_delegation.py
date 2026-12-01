"""Cost tracking: compute_request_cost delegates to the provider price model."""

from src.llm.provider import compute_cost
from src.observability.cost import compute_request_cost


def test_delegation():
    assert compute_request_cost("gpt-4o-mini", 1000, 1000) == compute_cost(
        "gpt-4o-mini", 1000, 1000
    )
