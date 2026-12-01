"""The interview-selection kit exists, with substance floors."""

from pathlib import Path

KIT = Path(__file__).resolve().parents[2] / "docs" / "career"

REQUIRED = [
    "interview-guide.md",
    "project-story.md",
    "resume-bullets.md",
    "measured-numbers.md",
    "evidence-map.md",
    "question-bank.md",
    "star-stories.md",
    "behavioral-questions.md",
    "deep-dive.md",
    "interviewer-roles.md",
    "whiteboard-system-design.md",
    "elevator-pitches.md",
    "honest-limits.md",
    "failure-stories.md",
    "code-reading-tour.md",
    "live-demo-script.md",
    "README.md",
]


def test_kit_complete():
    for name in REQUIRED:
        p = KIT / name
        assert p.is_file(), f"missing career-kit file: {name}"
        assert len(p.read_text(encoding="utf-8").splitlines()) >= 15, name
