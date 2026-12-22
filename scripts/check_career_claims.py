"""Career-kit claims checker — the interview-selection contract.

1. Every (baseline, metric) quoted in docs/career/measured-numbers.md must
   equal the value in evals/reports/comparison.md.
2. The retired unbacked numbers (84.2%, 62.4%, $0.0007, ...) must not
   appear anywhere in docs/career/ unless the line carries an explicit
   design-estimate / not-measured / blocked label.
Exit 1 with a message per violation.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ALLOW_LABELS = ("design estimate", "not measured", "not-measured", "design target", "blocked")

# Retired in the 2026-11-30 audit: quoted in the career kit with no backing
# artifact anywhere in the repository.
FORBIDDEN = [
    "84.2%",
    "62.4%",
    "78.6%",
    "76.8%",
    "96.2%",
    "94.8%",
    "3.2%",
    "24.1%",
    "+39.6%",
    "$0.0007",
    "2.8 seconds",
    "2.8s",
    "100,000",
    "tenant_id = :current_tenant",
]


def parse_comparison(path: Path) -> dict[str, dict[str, float]]:
    """Parse evals/reports/comparison.md baseline summary into {baseline: {metric: value}}."""
    rows: dict[str, dict[str, float]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*(baseline_\w+)\s*\|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8:
            continue
        name = cells[0]

        # Cells may carry provenance after the value: "0.960 (n=50, 95% CI [0.865, 0.989])".
        # The leading float is the measured value the career kit asserts against.
        def _num(cell: str) -> float:
            return float(cell.split("(")[0].strip())

        try:
            rows[name] = {
                "behavior_compliance": _num(cells[1]),
                "pattern_faithfulness": _num(cells[2]),
                "recall_at_k": _num(cells[3]),
                "mrr": _num(cells[4]),
                "source_hit": _num(cells[5]),
                "verified_citations": _num(cells[6]),
                "unexpected_failures": _num(cells[7]),
            }
        except ValueError:
            continue
    return rows


def check_measured_numbers(comparison: dict[str, dict[str, float]]) -> list[str]:
    doc = ROOT / "docs" / "career" / "measured-numbers.md"
    problems: list[str] = []
    for line in doc.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*(baseline_\w+)\s*\|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8 or not cells[1].replace(".", "").isdigit():
            continue
        name = cells[0]
        if name not in comparison:
            problems.append(f"measured-numbers.md row {name} is not in comparison.md")
            continue
        got = [float(c) for c in cells[1:8]]
        want = [
            comparison[name]["behavior_compliance"],
            comparison[name]["pattern_faithfulness"],
            comparison[name]["recall_at_k"],
            comparison[name]["mrr"],
            comparison[name]["source_hit"],
            comparison[name]["verified_citations"],
            comparison[name]["unexpected_failures"],
        ]
        if any(abs(g - w) > 1e-9 for g, w in zip(got, want)):
            problems.append(f"measured-numbers.md row {name} disagrees with comparison.md")
    return problems


def check_forbidden_numbers() -> list[str]:
    problems: list[str] = []
    for md in sorted((ROOT / "docs" / "career").glob("*.md")):
        for i, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if any(label in line.lower() for label in ALLOW_LABELS):
                continue
            for token in FORBIDDEN:
                if token in line:
                    problems.append(f"{md.name}:{i}: retired unbacked number {token!r}")
    return problems


def main() -> int:
    comparison = parse_comparison(ROOT / "evals" / "reports" / "comparison.md")
    if not comparison:
        print("FAIL: could not parse evals/reports/comparison.md")
        return 1
    problems = check_measured_numbers(comparison) + check_forbidden_numbers()
    for p in problems:
        print(f"FAIL: {p}")
    print(f"CAREER CLAIMS: {len(problems)} violation(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
