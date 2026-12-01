"""Injection defense: retrieved content is XML-isolated with citation indexes."""

from src.retrieval.types import ScoredChunk


def _c(i):
    return ScoredChunk(
        chunk_id=f"chunk-{i}",
        document_id="d",
        document_title="T",
        content=f"content {i}",
        score=1.0,
    )


def test_wrap_isolates_every_chunk():
    from src.security.prompt_injection import wrap_retrieved_content

    wrapped = wrap_retrieved_content([_c(1), _c(2)])
    assert '<retrieved_document index="1">' in wrapped
    assert '<retrieved_document index="2">' in wrapped
    assert "</retrieved_document>" in wrapped
    assert "content 1" in wrapped and "content 2" in wrapped
