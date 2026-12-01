"""ScoredChunk: field defaults match the retrieval contract."""

from src.retrieval.types import ScoredChunk


def test_defaults():
    c = ScoredChunk(chunk_id="a", document_id="d", document_title="T", content="x", score=0.5)
    assert c.page is None and c.section is None and c.url is None
    assert c.version == 1
    assert c.effective_from is None and c.effective_to is None
    assert c.access_policy is None
