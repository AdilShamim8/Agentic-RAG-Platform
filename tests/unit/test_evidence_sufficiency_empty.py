"""Evidence validator: no chunks is insufficient WITHOUT calling the judge."""


class _ExplodingLLM:
    async def complete(self, *a, **k):  # pragma: no cover
        raise AssertionError("judge must not be called with zero chunks")

    async def complete_json(self, *a, **k):  # pragma: no cover
        raise AssertionError("judge must not be called with zero chunks")


async def test_no_chunks_is_insufficient_without_llm():
    from src.agents.evidence_validator import check_evidence_sufficiency

    assert await check_evidence_sufficiency("any query", [], _ExplodingLLM()) is False
