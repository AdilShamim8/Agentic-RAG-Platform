"""Chunker B: sliding window advances by stride, covering the tail."""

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


def test_stride_coverage():
    parsed = SimpleNamespace(markdown_text=" ".join(f"w{i}" for i in range(10)))
    chunks = chunking.SlidingWindowChunker(size=4, stride=4).chunk(parsed)
    # 10 tokens / stride 4 -> starts at 0,4,8: the tail is covered
    assert len(chunks) == 3
    assert chunks[-1].token_count == 2


def test_no_stride_overlap_unlike_fixed():
    parsed = SimpleNamespace(markdown_text=" ".join(f"w{i}" for i in range(8)))
    sliding = chunking.SlidingWindowChunker(size=4, stride=4).chunk(parsed)
    fixed = chunking.FixedTokenChunker(size=4, overlap=0).chunk(parsed)
    assert len(sliding) == len(fixed) == 2
