"""sqlfilters: optional predicates only when set — the AmbiguousParameterError fix."""

from src.retrieval.sqlfilters import optional_filter_sql


def test_none_and_empty_are_noops():
    assert optional_filter_sql(None) == ("", {})
    assert optional_filter_sql({}) == ("", {})


def test_department_only():
    sql, params = optional_filter_sql({"department": "engineering"})
    assert sql == "AND d.department = :department"
    assert params == {"department": "engineering"}


def test_both_filters():
    sql, params = optional_filter_sql({"department": "eng", "doc_type": "policy"})
    assert "AND d.department = :department" in sql
    assert "AND d.doc_type = :doc_type" in sql
    assert params == {"department": "eng", "doc_type": "policy"}


def test_falsy_value_is_skipped():
    # empty-string filter must NOT produce a NULL bind (the original bug)
    assert optional_filter_sql({"department": ""}) == ("", {})
