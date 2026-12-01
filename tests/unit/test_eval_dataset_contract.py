"""Evals: the golden dataset validates — every row carries the required fields."""

from evals.fixtures import all_fixture_chunk_ids
from evals.run import VALID_BEHAVIORS, VALID_ROLES, load_dataset


def test_golden_loads_and_validates():
    rows = load_dataset("evals/datasets/golden.jsonl", all_fixture_chunk_ids())
    assert len(rows) == 50
    for row in rows:
        assert row["expected_behavior"] in VALID_BEHAVIORS
        assert row["access_role"] in VALID_ROLES


def test_fixture_corpus_is_nonempty():
    ids = all_fixture_chunk_ids()
    assert len(ids) > 0
    assert all(v for v in ids.values())
