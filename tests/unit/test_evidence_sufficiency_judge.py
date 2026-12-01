"""Evidence validator: the judge's 'sufficient' flag is respected verbatim."""

from src.retrieval.types import ScoredChunk


class _CannedLLM:
    def __init__(self, answer):
        self._answer = answer

    async def complete_json(self, prompt, *, temperature=0.0):
        return {"sufficient": self._answer}


def _chunk():
    return ScoredChunk(
        chunk_id="c", document_id="d", document_title="T", content="policy text", score=1.0
    )


async def test_judge_true_and_false():
    from src.agents.evidence_validator import check_evidence_sufficiency

    assert await check_evidence_sufficiency("q", [_chunk()], _CannedLLM(True)) is True
    assert await check_evidence_sufficiency("q", [_chunk()], _CannedLLM(False)) is False
