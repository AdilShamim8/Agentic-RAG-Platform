"""Chunking: the four strategies are registered; unknown names raise."""

import pytest

from src.ingestion.chunking import (
    FixedTokenChunker,
    SemanticChunker,
    SlidingWindowChunker,
    StructureAwareChunker,
    get_chunker,
)


def test_all_strategies():
    assert isinstance(get_chunker("fixed"), FixedTokenChunker)
    assert isinstance(get_chunker("sliding"), SlidingWindowChunker)
    assert isinstance(get_chunker("semantic"), SemanticChunker)
    assert isinstance(get_chunker("structure-aware"), StructureAwareChunker)


def test_unknown_strategy_raises():
    with pytest.raises(ValueError):
        get_chunker("no-such-strategy")
