"""Docs consistency: every inline 'ADR-###-slug' mention resolves to a file."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def test_adr_mentions_resolve():
    adr_files = {p.name for p in (DOCS / "decisions").glob("ADR-*.md")}
    mentions = set()
    for md in DOCS.rglob("*.md"):
        mentions |= set(re.findall(r"ADR-(\d{3})-([a-z0-9-]+)\.md", md.read_text(encoding="utf-8")))
    assert mentions, "no ADR references found"
    for num, slug in mentions:
        assert f"ADR-{num}-{slug}.md" in adr_files, f"ADR-{num}-{slug}.md"


def test_adr_links_resolve_relative():
    # every markdown LINK to a decisions/ file resolves (link-rot guard)
    for md in DOCS.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+\.md)\)", md.read_text(encoding="utf-8")):
            if target.startswith(("http", "#")):
                continue
            assert (md.parent / target.split("#")[0]).resolve().exists(), (md, target)
