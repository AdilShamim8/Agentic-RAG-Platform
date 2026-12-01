"""Ingestion cleaning: boilerplate removal keeps short repeated strings."""

from src.ingestion.cleaning import remove_boilerplate


def test_long_repeated_strings_removed():
    footer = "Copyright 2026 Acme Corp - Confidential Internal Use Only"
    out = remove_boilerplate(f"content\n{footer}", {footer})
    assert footer not in out
    assert "content" in out


def test_short_repeated_strings_kept():
    out = remove_boilerplate("abc", {"abc"})
    assert out == "abc"


def test_none_is_passthrough():
    assert remove_boilerplate("text", None) == "text"
