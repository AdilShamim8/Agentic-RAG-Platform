"""LLM provider: the mock provider is deterministic and classifier-aware."""

import json

from src.llm.provider import _MockLLMProvider

PROMPT = "You are a query classifier. Query: What is our remote work policy?"


async def test_deterministic():
    llm = _MockLLMProvider()
    a = await llm.complete(PROMPT)
    b = await llm.complete(PROMPT)
    assert a.text == b.text


async def test_classifier_prompt_returns_valid_class():
    llm = _MockLLMProvider()
    parsed = json.loads((await llm.complete(PROMPT)).text)
    assert parsed["class"] == "simple_factual"
