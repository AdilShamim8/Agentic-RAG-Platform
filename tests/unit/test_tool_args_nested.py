"""Tool args: arrays validate their items; objects recurse."""

import pytest

from src.agents.tools.registry import _validate

SCHEMA = {
    "type": "object",
    "properties": {
        "tags": {"type": "array", "items": {"type": "string"}},
        "nested": {
            "type": "object",
            "properties": {"deep": {"type": "integer"}},
            "required": ["deep"],
        },
    },
}


def test_array_items_validated():
    _validate({"tags": ["a", "b"]}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"tags": ["a", 3]}, SCHEMA, path="a")


def test_nested_object_recurses():
    _validate({"nested": {"deep": 1}}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"nested": {}}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"nested": {"deep": "x"}}, SCHEMA, path="a")
