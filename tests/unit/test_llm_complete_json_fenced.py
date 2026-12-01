"""LLM provider: complete_json recovers JSON from markdown fences."""

import json

from src.llm.provider import BaseLLMProvider, LLMResponse


class _FencedProvider(BaseLLMProvider):
    async def complete(self, prompt, *, temperature=0.0, max_tokens=1024, stop=None):
        payload = json.dumps({"class": "simple_factual"})
        text = f"Here you go:\n```json\n{payload}\n```"
        return LLMResponse(text=text, model="mock", tokens_in=10, tokens_out=5, cost_usd=0.0)


async def test_fenced_json_parsed():
    result = await _FencedProvider().complete_json("classify this")
    assert result == {"class": "simple_factual"}
