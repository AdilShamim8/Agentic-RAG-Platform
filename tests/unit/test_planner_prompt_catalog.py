"""Planner: the prompt carries the live tool catalog with schemas."""

from src.agents.planner import build_planner_prompt


def test_prompt_contains_catalog_and_query():
    prompt = build_planner_prompt("What is our remote work policy?", "simple_factual")
    assert "search_documents" in prompt
    assert "remote work policy" in prompt


def test_prompt_carries_feedback_on_replan():
    prompt = build_planner_prompt("q", "multi_hop", feedback="evidence was insufficient")
    assert "evidence was insufficient" in prompt
