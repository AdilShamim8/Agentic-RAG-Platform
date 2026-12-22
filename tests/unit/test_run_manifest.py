"""Run-manifest tests (Phase 1, mission 2026-12-22).

The manifest is the reproducibility contract: every evaluation report must
carry enough configuration identity that any number in it can be traced to
the provider, models, dataset, prompts and code state that produced it.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.evaluation.manifest import (
    RunManifest,
    _config_fingerprint,
    build_run_manifest,
)

pytestmark = pytest.mark.usefixtures()


def _build(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> RunManifest:
    """Build a manifest against the real repo layout (read-only)."""
    monkeypatch.chdir(Path(__file__).resolve().parents[2])
    return build_run_manifest(
        dataset="evals/datasets/golden_smoke.jsonl",
        corpus="evals/datasets/corpus_fixtures.jsonl",
        corpus_sha256="0" * 16,
    )


def test_manifest_records_required_fields(tmp_path, monkeypatch):
    m = _build(tmp_path, monkeypatch)
    d = m.to_dict()
    for key in (
        "experiment_id",
        "created_at",
        "provider_mode",
        "embedding_model",
        "reranker_model",
        "llm_model",
        "dataset",
        "dataset_sha256",
        "corpus",
        "corpus_sha256",
        "prompts_fingerprint",
        "git",
        "python_version",
        "config_fingerprint",
    ):
        assert key in d, f"missing manifest field: {key}"
    # experiment id is unique-shaped and timestamped
    assert m.experiment_id.startswith("exp-")
    assert len(m.experiment_id.split("-")[-1]) == 6
    # dataset digest is the REAL digest of the smoke dataset
    import hashlib

    expected = hashlib.sha256(
        Path("evals/datasets/golden_smoke.jsonl").read_bytes()
    ).hexdigest()
    assert m.dataset_sha256 == expected


def test_manifest_provider_mode_follows_key(monkeypatch):
    from src.evaluation.manifest import _provider_mode

    class S:
        openai_api_key = "sk-test"

    assert _provider_mode(S()) == "mock"
    S.openai_api_key = ""
    assert _provider_mode(S()) == "mock"
    S.openai_api_key = "sk-real-key"
    assert _provider_mode(S()) == "real"


def test_config_fingerprint_deterministic_and_sensitive():
    base = RunManifest(
        experiment_id="exp-x",
        created_at="2026-12-22T00:00:00",
        provider_mode="mock",
        embedding_model="test-hashed-bag",
        reranker_model="test-passthrough",
        llm_model="gpt-4o-mini",
        dataset="d.jsonl",
        dataset_sha256="d" * 64,
        corpus="c.jsonl",
        corpus_sha256="c" * 64,
        prompts_fingerprint="p" * 16,
    )
    same = RunManifest(
        experiment_id="exp-y",  # different id: NOT part of the fingerprint
        created_at="2026-12-22T09:00:00",  # different time: same
        provider_mode="mock",
        embedding_model="test-hashed-bag",
        reranker_model="test-passthrough",
        llm_model="gpt-4o-mini",
        dataset="d.jsonl",
        dataset_sha256="d" * 64,
        corpus="c.jsonl",
        corpus_sha256="c" * 64,
        prompts_fingerprint="p" * 16,
    )
    assert _config_fingerprint(base) == _config_fingerprint(same)

    # a provider change is a config change: fingerprints differ
    real = RunManifest(
        experiment_id="exp-z",
        created_at="2026-12-22T00:00:00",
        provider_mode="real",
        embedding_model="test-hashed-bag",
        reranker_model="test-passthrough",
        llm_model="gpt-4o-mini",
        dataset="d.jsonl",
        dataset_sha256="d" * 64,
        corpus="c.jsonl",
        corpus_sha256="c" * 64,
        prompts_fingerprint="p" * 16,
    )
    assert _config_fingerprint(base) != _config_fingerprint(real)

    # an embedding change is a config change
    other = RunManifest(
        experiment_id="exp-w",
        created_at="2026-12-22T00:00:00",
        provider_mode="mock",
        embedding_model="BAAI/bge-m3",
        reranker_model="test-passthrough",
        llm_model="gpt-4o-mini",
        dataset="d.jsonl",
        dataset_sha256="d" * 64,
        corpus="c.jsonl",
        corpus_sha256="c" * 64,
        prompts_fingerprint="p" * 16,
    )
    assert _config_fingerprint(base) != _config_fingerprint(other)


def test_prompt_files_recorded(tmp_path, monkeypatch):
    m = _build(tmp_path, monkeypatch)
    # the repo has a prompts/ directory; fingerprints must cover its files
    prompts_dir = Path("prompts")
    files = [p for p in prompts_dir.rglob("*") if p.is_file()]
    assert files, "repo must carry prompt files for the manifest to track"
    assert set(m.prompt_files) == {
        str(p.relative_to(prompts_dir)) for p in files
    }
    # each recorded digest is the real one
    import hashlib

    for rel, digest in m.prompt_files.items():
        actual = hashlib.sha256((prompts_dir / rel).read_bytes()).hexdigest()
        assert digest == actual, rel


def test_manifest_json_serializable(tmp_path, monkeypatch):
    m = _build(tmp_path, monkeypatch)
    blob = json.dumps(m.to_dict())  # must not raise
    assert "experiment_id" in json.loads(blob)
