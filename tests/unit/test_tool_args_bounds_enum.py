"""Tool args: numeric bounds, enum membership, string lengths."""

import pytest

from src.agents.tools.registry import _validate

SCHEMA = {
    "type": "object",
    "properties": {
        "k": {"type": "integer", "minimum": 1, "maximum": 50},
        "mode": {"type": "string", "enum": ["fast", "slow"]},
        "name": {"type": "string", "minLength": 2, "maxLength": 8},
    },
}


def test_bounds_enforced():
    _validate({"k": 1}, SCHEMA, path="a")
    _validate({"k": 50}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"k": 0}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"k": 51}, SCHEMA, path="a")


def test_enum_enforced():
    _validate({"mode": "fast"}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"mode": "turbo"}, SCHEMA, path="a")


def test_lengths_enforced():
    _validate({"name": "ok"}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"name": "x"}, SCHEMA, path="a")
    with pytest.raises(ValueError):
        _validate({"name": "waytoolong"}, SCHEMA, path="a")
