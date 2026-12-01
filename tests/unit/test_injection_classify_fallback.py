"""Injection defense: judge failure is conservative-allow, never a crash."""


class _BrokenLLM:
    async def complete(self, *a, **k):
        raise RuntimeError("provider down")

    async def complete_json(self, *a, **k):
        raise RuntimeError("provider down")


async def test_broken_judge_allows_and_labels():
    from src.security.prompt_injection import classify_input

    result = await classify_input("What is our remote work policy?", _BrokenLLM())
    assert result.is_injection is False
    assert result.reason == "classifier_failed"
