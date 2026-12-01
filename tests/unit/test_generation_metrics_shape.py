"""Generation metrics: the rubric dataclass carries the judged dimensions."""

from src.evaluation.generation_metrics import GenerationMetrics


def test_fields_and_default():
    m = GenerationMetrics(
        faithfulness=1.0,
        answer_correctness=1.0,
        context_relevance=1.0,
        citation_correctness=1.0,
        citation_completeness=1.0,
        hallucination_rate=0.0,
    )
    assert m.abstention_correctness is None  # positive queries have no abstention score
