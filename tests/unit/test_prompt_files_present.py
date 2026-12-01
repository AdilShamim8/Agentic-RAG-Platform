"""Prompts: the nine versioned v1 prompts exist with substance."""

from pathlib import Path

PROMPTS = Path(__file__).resolve().parents[2] / "prompts" / "v1"

EXPECTED = {
    "abstention.md",
    "answer-generation.md",
    "citation_verification.md",
    "evidence_sufficiency.md",
    "intent_classification.md",
    "memory_extraction.md",
    "planning.md",
    "safety.md",
    "system.md",
}


def test_nine_prompts_with_substance():
    files = {p.name for p in PROMPTS.glob("*.md")}
    assert files == EXPECTED
    for name in files:
        text = (PROMPTS / name).read_text(encoding="utf-8")
        assert len(text.splitlines()) >= 5, name


def test_system_prompt_grounding_rules():
    text = (PROMPTS / "system.md").read_text(encoding="utf-8")
    assert "evidence" in text.lower()
    assert "cite" in text.lower()
