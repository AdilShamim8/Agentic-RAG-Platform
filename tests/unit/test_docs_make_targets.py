"""Docs consistency: every `make X` mentioned in the guides exists."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_make_targets_exist():
    targets = set(
        re.findall(r"^([a-zA-Z0-9_-]+):", (ROOT / "Makefile").read_text(encoding="utf-8"), re.M)
    )
    for doc in ("README.md", "QUICKSTART.md", "STEP_BY_STEP_GUIDE.md"):
        mentioned = set(re.findall(r"make ([a-z0-9-]+)", (ROOT / doc).read_text(encoding="utf-8")))
        missing = mentioned - targets
        assert not missing, f"{doc} mentions nonexistent make targets: {missing}"
