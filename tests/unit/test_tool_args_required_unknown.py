"""Tool args: required keys enforced, unknown keys rejected (additionalProperties: false)."""

import pytest

from src.agents.tools.registry import _validate

SCHEMA = {
    "type": "object",
    "properties": {"query": {"type": "string"}, "top_k": {"type": "integer"}},
    "required": ["query"],
}


def test_valid_args_pass():
    _validate({"query": "remote work"}, SCHEMA, path="args")


def test_missing_required_rejected():
    with pytest.raises(ValueError, match="query"):
        _validate({"top_k": 5}, SCHEMA, path="args")


def test_unknown_key_rejected():
    with pytest.raises(ValueError):
        _validate({"query": "q", "sneaky": "x"}, SCHEMA, path="args")
