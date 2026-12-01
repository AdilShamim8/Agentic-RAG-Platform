"""Planner: sanitize_steps drops invalid steps and caps the count."""

from src.agents.planner import PlanStep, sanitize_steps


def _steps(n):
    steps = []
    for i in range(n):
        steps.append(PlanStep(sub_question=f"q{i}", tool="search_documents", tool_args={}))
    return steps


def test_valid_steps_kept_and_capped():
    kept = sanitize_steps(_steps(10), max_steps=4)
    assert len(kept) == 4
    assert all(s.tool == "search_documents" for s in kept)


def test_unknown_tool_dropped():
    steps = [PlanStep(sub_question="q", tool="not_a_tool", tool_args={})]
    assert sanitize_steps(steps) == []


def test_out_of_schema_args_dropped():
    steps = [
        PlanStep(sub_question="q", tool="search_documents", tool_args={"sneaky": "x"}),
    ]
    assert sanitize_steps(steps) == []


def test_empty_sub_question_dropped():
    steps = [PlanStep(sub_question="", tool="search_documents", tool_args={})]
    assert sanitize_steps(steps) == []
