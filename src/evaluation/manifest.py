"""Run manifests — one reproducible identity for every evaluation run.

Mission requirement (Phase 1, 2026-12-22): evaluation reports must record a
unique experiment id plus the exact configuration that produced every number,
so any figure in a report can be traced to: provider, models, dataset,
prompts, and code state. The runner previously wrote only a timestamped name,
dataset hash and provider string — a report could not be distinguished from
another run with different embedding/reranker settings.

What a manifest records (all from the resolved settings at run time):

- experiment_id: unique per run (UTC timestamp + short random suffix).
- provider_mode: mock | real (never presented as equivalent downstream).
- model versions: embedding model, reranker model, LLM (generation) model.
- dataset + corpus fingerprints: path, sha256 (16-hex short + full length).
- prompt versions: the versions directory state (mtime-invariant hash of
  file names + bytes), so prompt drift is visible across runs.
- code state: git commit (best effort), dirty flag.
- environment: python version, platform.
- a deterministic ``config_fingerprint`` over all of the above: two runs
  with the same fingerprint and same seed produce comparable numbers;
  differing fingerprints make comparisons non-comparable evidence.

Everything is best-effort: a missing git repo or prompts directory is
recorded as null rather than crashing the run.
"""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
import uuid
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path

PROMPTS_DIR = Path("prompts")


def _file_digest(path: Path) -> str:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return ""


def _git_state() -> dict[str, str | bool | None]:
    """Best-effort git provenance (repo may be an export or detached)."""
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        ).stdout.strip()
    except (subprocess.SubprocessError, OSError):
        return {"commit": None, "dirty": None}
    try:
        status = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        ).stdout.strip()
    except (subprocess.SubprocessError, OSError):
        return {"commit": commit, "dirty": None}
    return {"commit": commit, "dirty": bool(status)}


def _prompt_versions() -> dict[str, str]:
    """Version identity of the prompt files (name -> sha256)."""
    if not PROMPTS_DIR.is_dir():
        return {}
    return {
        str(p.relative_to(PROMPTS_DIR)): _file_digest(p)
        for p in sorted(PROMPTS_DIR.rglob("*"))
        if p.is_file()
    }


@dataclass
class RunManifest:
    """Everything an evaluation report needs to be reproducible."""

    experiment_id: str
    created_at: str
    provider_mode: str
    embedding_model: str
    reranker_model: str
    llm_model: str
    dataset: str
    dataset_sha256: str
    corpus: str
    corpus_sha256: str
    prompts_fingerprint: str
    prompt_files: dict[str, str] = field(default_factory=dict)
    git: dict[str, str | bool | None] = field(default_factory=dict)
    python_version: str = ""
    platform: str = ""
    config_fingerprint: str = ""

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def build_run_manifest(
    *,
    dataset: str,
    corpus: str,
    corpus_sha256: str,
) -> RunManifest:
    """Assemble the manifest from resolved settings and file state.

    Kept import-safe outside the app (git/python parts never import the
    settings machinery); model names come from the app config lazily so the
    manifest reflects the *resolved* values, including test overrides.
    """
    from apps.api.app.core.config import settings

    dataset_path = Path(dataset)
    dataset_digest = (
        hashlib.sha256(dataset_path.read_bytes()).hexdigest()
        if dataset_path.is_file()
        else ""
    )
    prompts = _prompt_versions()
    prompts_fingerprint = (
        hashlib.sha256(json.dumps(prompts, sort_keys=True).encode()).hexdigest()[:16]
        if prompts
        else ""
    )
    experiment_id = (
        f"exp-{datetime.now(UTC).strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:6]}"
    )

    manifest = RunManifest(
        experiment_id=experiment_id,
        created_at=datetime.now(UTC).isoformat(),
        provider_mode=_provider_mode(settings),
        embedding_model=settings.embedding_model,
        reranker_model=settings.reranker_model,
        llm_model=settings.openai_default_model,
        dataset=dataset,
        dataset_sha256=dataset_digest,
        corpus=corpus,
        corpus_sha256=corpus_sha256,
        prompts_fingerprint=prompts_fingerprint,
        prompt_files=prompts,
        git=_git_state(),
        python_version=sys.version.split()[0],
        platform=platform.platform(),
    )
    manifest.config_fingerprint = _config_fingerprint(manifest)
    return manifest


def _provider_mode(settings) -> str:
    key = (settings.openai_api_key or "").strip()
    if key.startswith("sk-test") or not key:
        return "mock"
    return "real"


def _config_fingerprint(manifest: RunManifest) -> str:
    """Stable digest over the configuration that produced the numbers.

    Deliberately excludes timestamps, git dirty state and experiment_id:
    two runs with identical config are comparable regardless of when they
    ran. Includes provider, all three model identities, dataset + corpus
    digests and the prompt fingerprint.
    """
    payload = {
        "provider_mode": manifest.provider_mode,
        "embedding_model": manifest.embedding_model,
        "reranker_model": manifest.reranker_model,
        "llm_model": manifest.llm_model,
        "dataset_sha256": manifest.dataset_sha256,
        "corpus_sha256": manifest.corpus_sha256,
        "prompts_fingerprint": manifest.prompts_fingerprint,
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]
