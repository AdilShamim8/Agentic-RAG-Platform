"""Classifier: malformed judge output degrades to simple_factual, not a crash."""


class _CannedLLM:
    def __init__(self, payload):
        self._payload = payload

    async def complete_json(self, prompt, *, temperature=0.0):
        return self._payload


async def test_unknown_class_falls_back():
    from src.agents.classifier import QueryClass, classify_query

    result = await classify_query("any query", _CannedLLM({"class": "nonsense", "confidence": 0.9}))
    assert result.query_class == QueryClass.SIMPLE_FACTUAL


async def test_missing_keys_use_defaults():
    from src.agents.classifier import classify_query

    result = await classify_query("any query", _CannedLLM({}))
    assert result.query_class.value == "simple_factual"
    assert result.confidence == 0.5
