"""Ingestion metadata: content hashing is stable and collision-sane."""

from src.ingestion.metadata import content_hash


def test_stable_and_distinct():
    assert content_hash("same text") == content_hash("same text")
    assert content_hash("a") != content_hash("b")


def test_hex_digest_shape():
    h = content_hash("x")
    assert len(h) >= 16
    int(h, 16)
