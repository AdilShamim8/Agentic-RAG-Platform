"""Evals: validation failures raise — the harness never silently passes."""

import json

import pytest

from evals.fixtures import all_fixture_chunk_ids
from evals.run import load_dataset


def _ids():
    return all_fixture_chunk_ids()


def test_unknown_behavior_rejected(tmp_path):
    p = tmp_path / "bad.jsonl"
    p.write_text(
        json.dumps(
            {
                "id": "q",
                "category": "c",
                "query": "q?",
                "expected_behavior": "explode",
                "access_role": "employee",
            }
        )
        + "\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="expected_behavior"):
        load_dataset(str(p), _ids())


def test_unknown_role_rejected(tmp_path):
    p = tmp_path / "bad.jsonl"
    p.write_text(
        json.dumps(
            {
                "id": "q",
                "category": "c",
                "query": "q?",
                "expected_behavior": "answer",
                "access_role": "spy",
            }
        )
        + "\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="access_role"):
        load_dataset(str(p), _ids())


def test_missing_field_rejected(tmp_path):
    p = tmp_path / "bad.jsonl"
    p.write_text(json.dumps({"id": "q"}) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing field"):
        load_dataset(str(p), _ids())
