"""Guard: the env-vars reference equals Settings.model_fields, exactly."""

import re
from pathlib import Path

from apps.api.app.core.config import Settings

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "references" / "env-vars.md"


def test_doc_variables_equal_settings():
    doc_vars = set(re.findall(r"^\| `([A-Z0-9_]+)` \|", DOC.read_text(encoding="utf-8"), re.M))
    settings_vars = {name.upper() for name in Settings.model_fields}
    assert doc_vars == settings_vars, doc_vars ^ settings_vars
