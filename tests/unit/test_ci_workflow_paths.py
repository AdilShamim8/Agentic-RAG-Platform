"""CI consistency: the workflow's pytest dirs and scripts exist."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_pytest_paths_exist():
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    for d in re.findall(r"pytest (tests/[a-z]+)", workflow):
        assert (ROOT / d).is_dir(), d


def test_seeded_scripts_exist():
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    for mod in re.findall(r"python -m (scripts\.[a-z_]+)", workflow):
        assert (ROOT / mod.replace(".", "/")).with_suffix(".py").is_file(), mod
