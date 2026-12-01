"""Generator: evidence is XML-isolated with citation indexes and chunk ids."""

from src.agents.generator import _wrap_evidence
from src.retrieval.types import ScoredChunk


def _chunk(i):
    return ScoredChunk(
        chunk_id=f"chunk-{i}",
        document_id="d",
        document_title="T",
        content=f"content {i}",
        score=1.0,
    )


def test_wrap_format():
    wrapped = _wrap_evidence([_chunk(1), _chunk(2)])
    assert '<retrieved_document index="1" chunk_id="chunk-1">' in wrapped
    assert '<retrieved_document index="2" chunk_id="chunk-2">' in wrapped
    assert "content 1" in wrapped
