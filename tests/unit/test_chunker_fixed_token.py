"""Chunker A: fixed-token windows with overlap, hermetic via a fake encoding."""

from types import SimpleNamespace

import pytest

from src.ingestion import chunking


class _FakeEnc:
    """Word-level tokens — deterministic, no network, no BPE downloads."""

    def encode(self, text):
        return text.split()

    def decode(self, tokens):
        return " ".join(tokens)


@pytest.fixture(autouse=True)
def _fake_tiktoken(monkeypatch):
    monkeypatch.setattr(chunking.tiktoken, "get_encoding", lambda name: _FakeEnc())


def test_size_and_overlap():
    parsed = SimpleNamespace(markdown_text=" ".join(f"w{i}" for i in range(10)))
    chunks = chunking.FixedTokenChunker(size=4, overlap=1).chunk(parsed)
    assert all(c.token_count <= 4 for c in chunks)
    assert len(chunks) >= 3  # 10 tokens, window 4, overlap 1
    assert [c.chunk_index for c in chunks] == list(range(len(chunks)))


def test_short_text_single_chunk():
    parsed = SimpleNamespace(markdown_text="one two three")
    chunks = chunking.FixedTokenChunker(size=4, overlap=1).chunk(parsed)
    assert len(chunks) == 1
    assert chunks[0].token_count == 3
