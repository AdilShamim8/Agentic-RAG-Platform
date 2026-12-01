"""Ragas faithfulness: implemented as a documented stub returning 0.0.

The judge layer is blocked without ragas runtime wiring (see
docs/reviews/llm_judge_methodology.md); the honest contract today is 0.0,
never a fabricated score.
"""

import inspect

from src.evaluation.generation_metrics import faithfulness_via_ragas


async def test_stub_returns_zero_honestly():
    assert await faithfulness_via_ragas("answer", ["evidence"]) == 0.0
    assert "TODO" in inspect.getsource(faithfulness_via_ragas)
