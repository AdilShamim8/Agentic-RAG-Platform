"""Docs-drift guard: every relative markdown link in the repo must resolve.

The audit that introduced this test found 20 broken links across 5 docs
(renamed ADR files, modules that moved, a report that never existed).
This test makes that class of rot impossible to merge again.
"""

from pathlib import Path

from scripts.check_doc_links import find_broken_links

ROOT = Path(__file__).resolve().parents[2]


def test_no_broken_doc_links():
    broken = find_broken_links(ROOT)
    assert not broken, f"broken markdown links: {broken}"
