"""Planner: Plan carries steps, rationale, and dropped steps for observability."""

from src.agents.planner import Plan, PlanStep


def test_defaults():
    p = Plan()
    assert p.steps == [] and p.dropped == [] and p.rationale == ""


def test_dropped_steps_are_data_not_exceptions():
    step = PlanStep(sub_question="q", tool="bogus", tool_args={})
    p = Plan(steps=[], rationale="none valid", dropped=[step])
    assert p.dropped == [step]
