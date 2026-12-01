"""Guard: the make-targets reference table equals the Makefile."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_doc_targets_equal_makefile():
    targets = set(
        re.findall(r"^([a-zA-Z0-9_-]+):", (ROOT / "Makefile").read_text(encoding="utf-8"), re.M)
    )
    doc = (ROOT / "docs" / "references" / "make-targets.md").read_text(encoding="utf-8")
    doc_targets = set(re.findall(r"\| `make ([a-zA-Z0-9_-]+)`", doc))
    assert doc_targets == targets, targets ^ doc_targets
