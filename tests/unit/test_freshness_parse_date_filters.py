"""Freshness: filter parsing accepts iso strings, dates, and one-sided ranges."""

from datetime import date

from src.retrieval.freshness import parse_date_filters


def test_none_when_absent():
    assert parse_date_filters(None) == (None, None)
    assert parse_date_filters({}) == (None, None)


def test_iso_strings_and_dates():
    assert parse_date_filters({"effective_from_gte": "2026-01-01"}) == (date(2026, 1, 1), None)
    assert parse_date_filters({"effective_to_lte": date(2026, 6, 1)}) == (None, date(2026, 6, 1))


def test_one_sided_range():
    f, t = parse_date_filters(
        {"effective_from_gte": "2026-02-01", "effective_to_lte": "2026-03-01"}
    )
    assert (f, t) == (date(2026, 2, 1), date(2026, 3, 1))
