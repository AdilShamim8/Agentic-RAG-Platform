"""LLM provider: unrecoverable JSON raises (fail closed, never silent)."""

import pytest

from src.llm.provider import BaseLLMProvider, LLMResponse


class _GarbageProvider(BaseLLMProvider):
    async def complete(self, prompt, *, temperature=0.0, max_tokens=1024, stop=None):
        return LLMResponse(
            text="I have no idea what you mean",
            model="mock",
            tokens_in=10,
            tokens_out=5,
            cost_usd=0.0,
        )


async def test_garbage_raises():
    with pytest.raises(ValueError):
        await _GarbageProvider().complete_json("classify this")
