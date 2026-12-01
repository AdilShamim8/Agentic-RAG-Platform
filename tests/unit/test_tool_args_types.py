"""Tool args: strict typing — bool is NOT an integer, per the contract."""

import pytest

from src.agents.tools.registry import _validate

SCHEMA = {
    "type": "object",
    "properties": {
        "s": {"type": "string"},
        "i": {"type": "integer"},
        "n": {"type": "number"},
        "b": {"type": "boolean"},
    },
}


def test_valid():
    _validate({"s": "x", "i": 3, "n": 2.5, "b": False}, SCHEMA, path="a")


def test_bool_is_not_integer():
    with pytest.raises(ValueError):
        _validate({"i": True}, SCHEMA, path="a")


def test_string_not_number():
    with pytest.raises(ValueError):
        _validate({"n": "3"}, SCHEMA, path="a")
