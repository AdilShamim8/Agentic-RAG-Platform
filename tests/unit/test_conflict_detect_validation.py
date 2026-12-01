"""Conflict detector: LLM output is validated against known chunk ids."""

from src.agents.conflict_detector import detect_conflicts
from src.retrieval.types import ScoredChunk


class _CannedLLM:
    def __init__(self, conflicts):
        self._conflicts = conflicts

    async def complete_json(self, prompt, *, temperature=0.0):
        return {"conflicts": self._conflicts}


def _chunk(cid, doc):
    return ScoredChunk(
        chunk_id=cid, document_id=doc, document_title=f"Doc {doc}", content="content", score=1.0
    )


async def test_unknown_ids_filtered():
    chunks = [_chunk("a", "d1"), _chunk("b", "d2")]
    llm = _CannedLLM([{"a": "zzz", "b": "a", "topic": "t"}])
    assert await detect_conflicts("q", chunks, llm) == []


async def test_self_conflict_filtered():
    chunks = [_chunk("a", "d1"), _chunk("b", "d2")]
    llm = _CannedLLM([{"a": "a", "b": "a", "topic": "t"}])
    assert await detect_conflicts("q", chunks, llm) == []


async def test_valid_pair_kept():
    chunks = [_chunk("a", "d1"), _chunk("b", "d2")]
    llm = _CannedLLM([{"a": "a", "b": "b", "topic": "remote days"}])
    out = await detect_conflicts("q", chunks, llm)
    assert len(out) == 1 and out[0].topic == "remote days"


async def test_single_chunk_short_circuits():
    llm = _CannedLLM([])  # would be ignored anyway
    assert await detect_conflicts("q", [_chunk("a", "d1")], llm) == []
