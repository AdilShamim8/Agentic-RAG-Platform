"""Freshness: default window is server-side CURRENT_DATE with no binds."""

from src.retrieval.freshness import effective_window_sql


def test_default_window_fragments():
    sql, params = effective_window_sql(None)
    assert "CURRENT_DATE" in sql
    assert "d.effective_from IS NULL OR d.effective_from <=" in sql
    assert "d.effective_to IS NULL OR d.effective_to >=" in sql
    assert params == {}


def test_empty_filters_same_as_none():
    assert effective_window_sql({}) == effective_window_sql(None)
