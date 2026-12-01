"""Citations: [N] marker parsing — order, multiplicity, absence."""

from src.citations.builder import parse_markers


def test_order_and_multiplicity():
    assert parse_markers("a [2] b [1] c [2]") == [2, 1, 2]


def test_none_and_adjacent():
    assert parse_markers("no markers here") == []
    assert parse_markers("[1][2]") == [1, 2]


def test_not_bracketed_numbers():
    assert parse_markers("see section 3 and 12") == []
