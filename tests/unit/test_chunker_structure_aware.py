"""Chunker D: heading sections are respected; no sections falls back to fixed."""

from types import SimpleNamespace

import pytest

from src.ingestion import chunking


class _FakeEnc:
    def encode(self, text):
        return text.split()

    def decode(self, tokens):
        return " ".join(tokens)


@pytest.fixture(autouse=True)
def _fake_tiktoken(monkeypatch):
    monkeypatch.setattr(chunking.tiktoken, "get_encoding", lambda name: _FakeEnc())


def test_sections_chunked_separately_with_titles():
    sections = [
        SimpleNamespace(title="Remote Work", content="a b c d e f"),
        SimpleNamespace(title="Leave Policy", content="g h i j k l"),
    ]
    chunks = chunking.StructureAwareChunker(size=3, overlap=0).chunk(
        SimpleNamespace(markdown_text="ignored", sections=sections)
    )
    assert [c.section for c in chunks] == [
        "Remote Work",
        "Remote Work",
        "Leave Policy",
        "Leave Policy",
    ]
    assert [c.chunk_index for c in chunks] == [0, 1, 2, 3]


def test_no_sections_falls_back_to_fixed():
    parsed = SimpleNamespace(markdown_text="a b c", sections=[])
    chunks = chunking.StructureAwareChunker(size=3, overlap=0).chunk(parsed)
    assert len(chunks) == 1
