"""Guard: the community/ops files that make escalation one click exist."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_community_files_present():
    expected = [
        ".github/CODEOWNERS",
        ".github/dependabot.yml",
        ".github/PULL_REQUEST_TEMPLATE.md",
        ".github/ISSUE_TEMPLATE/bug_report.md",
        ".github/ISSUE_TEMPLATE/feature_request.md",
        ".github/ISSUE_TEMPLATE/security_report.md",
        ".github/ISSUE_TEMPLATE/config.yml",
        "CONTRIBUTING.md",
        "SECURITY.md",
    ]
    for rel in expected:
        p = ROOT / rel
        assert p.is_file(), rel
        assert p.stat().st_size > 50, rel
