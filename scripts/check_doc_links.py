"""Repo-relative markdown link checker (stdlib only). Exits 1 on broken links.

Scans every tracked-relevant .md file, extracts [text](target) links, and
verifies relative targets resolve to existing files. http(s)/mailto/anchor
targets are out of scope. Found while auditing: 20 broken links across 5
docs (renamed ADRs, modules that moved, reports that never existed).
"""

from __future__ import annotations

import re
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKIP_DIRS = {".git", "node_modules", ".venv", ".next", "__pycache__", ".mypy_cache"}


def find_broken_links(root: Path) -> list[tuple[str, str]]:
    """Return (file, target) for every relative markdown link that does not resolve."""
    broken: list[tuple[str, str]] = []
    for md in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in md.parts):
            continue
        text = md.read_text(encoding="utf-8", errors="ignore")
        for m in LINK_RE.finditer(text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#")[0].strip()
            if not path:
                continue
            resolved = (md.parent / path).resolve()
            if not resolved.exists():
                broken.append((str(md.relative_to(root)), target))
    return broken


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    broken = find_broken_links(root)
    for f, t in broken:
        print(f"BROKEN: {f} -> {t}")
    print(f"DOC LINKS: {len(broken)} broken")
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
