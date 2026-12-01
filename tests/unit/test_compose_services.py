"""Deployment consistency: the compose stack matches the documented services."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMPOSE = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
services = set(re.findall(r"^  ([a-z-]+):", COMPOSE, re.M))


def test_documented_stack_present():
    assert {"postgres", "api", "web", "worker"} <= services


def test_worker_and_api_are_separate_services():
    # ingestion is decoupled from the API worker (the queue exists for a reason)
    assert "worker" in services and "api" in services
