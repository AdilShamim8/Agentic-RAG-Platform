"""Citations: markers map to chunks by 1-based index; out-of-range skipped."""

from src.citations.builder import build_citations
from src.retrieval.types import ScoredChunk


def _c(i, content="x" * 400):
    return ScoredChunk(
        chunk_id=f"c{i}",
        document_id=f"d{i}",
        document_title=f"Doc {i}",
        content=content,
        score=0.9,
        page=i,
        section="s",
        url=f"http://x/{i}",
    )


def test_mapping_and_snippet_truncation():
    cites = build_citations("a [1] b [2]", [_c(1), _c(2)])
    assert [c.chunk_id for c in cites] == ["c1", "c2"]
    assert cites[0].document_title == "Doc 1"
    assert len(cites[0].snippet) == 300  # snippet truncation
    assert cites[0].verified is False  # validation happens later


def test_out_of_range_marker_skipped():
    cites = build_citations("[1] [3]", [_c(1)])
    assert [c.chunk_id for c in cites] == ["c1"]
