"""Ingestion cleaning: NFKC, soft hyphens, line joins, whitespace collapse."""

from src.ingestion.cleaning import clean


def test_empty():
    assert clean("") == ""


def test_soft_hyphen_removed():
    assert clean("co\u00adoperative") == "cooperative"


def test_hyphenated_line_break_joined():
    assert clean("well-\nknown") == "wellknown"


def test_crlf_and_whitespace_collapse():
    assert clean("a\r\nb") == "a\nb"
    assert clean("a    b") == "a b"
    assert clean("a\n\n\n\nb") == "a\n\nb"
