"""Guard: the failure-states reference equals the Failure enum."""

import re
from pathlib import Path

from src.core.failures import Failure

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "references" / "failure-states.md"


def test_doc_states_equal_enum():
    doc_states = set(re.findall(r"^\| `([a-z_]+)` \|", DOC.read_text(encoding="utf-8"), re.M))
    assert doc_states == {f.value for f in Failure}
