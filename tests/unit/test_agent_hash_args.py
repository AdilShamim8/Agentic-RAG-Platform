"""Agent state: canonical argument hashing for loop detection."""

from src.agents.state import _hash_args


def test_key_order_irrelevant():
    assert _hash_args({"a": 1, "b": 2}) == _hash_args({"b": 2, "a": 1})


def test_different_args_differ():
    assert _hash_args({"a": 1}) != _hash_args({"a": 2})


def test_digest_is_16_hex_chars():
    d = _hash_args({"x": [1, 2, 3]})
    assert len(d) == 16
    int(d, 16)  # hex
