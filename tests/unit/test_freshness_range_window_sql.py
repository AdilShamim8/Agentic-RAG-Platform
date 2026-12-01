"""Freshness: explicit range is interval intersection with named binds."""

from datetime import date

from src.retrieval.freshness import effective_window_sql


def test_range_binds():
    sql, params = effective_window_sql(
        {"effective_from_gte": "2026-01-01", "effective_to_lte": "2026-06-30"}
    )
    assert "d.effective_from <= :eff_to" in sql
    assert "d.effective_to >= :eff_from" in sql
    assert params == {"eff_from": date(2026, 1, 1), "eff_to": date(2026, 6, 30)}


def test_open_ended_range_still_binds_both():
    _sql, params = effective_window_sql({"effective_from_gte": "2026-01-01"})
    assert params["eff_from"] == date(2026, 1, 1)
    assert "eff_to" in params  # interval intersection needs both bounds
