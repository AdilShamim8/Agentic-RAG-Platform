"""The career kit's numbers are the artifacts' numbers (machine-checked)."""

from pathlib import Path

from scripts.check_career_claims import (
    check_forbidden_numbers,
    check_measured_numbers,
    parse_comparison,
)

ROOT = Path(__file__).resolve().parents[2]


def test_measured_numbers_match_comparison_report():
    comparison = parse_comparison(ROOT / "evals" / "reports" / "comparison.md")
    assert len(comparison) == 6, "six baselines must be summarized"
    assert not check_measured_numbers(comparison)


def test_no_retired_unbacked_numbers():
    assert not check_forbidden_numbers()
