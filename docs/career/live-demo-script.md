# Live demo script — 5 minutes, with prerequisites stated out loud

**Setup (say it):** needs Docker for Postgres/Redis; the LLM runs on the
deterministic mock provider so the demo is reproducible without keys.

1. `make up && make migrate && make seed && make seed-fixtures` — stack,
   schema, users/roles/departments, fixture corpus.
2. Login as an allowed role (curl or the web UI) — shows JWT + HttpOnly
   refresh cookie (`tests/integration/test_auth_refresh_rotation.py`).
3. Ask a factual question → answer with [N] markers → open the citation
   list; every claim is verified claim-level
   (`src/agents/citation_validator.py`).
4. Ask an unauthorized question → zero documents retrieved, safe
   refusal — access_matches ran BEFORE ranking.
5. Ask an outdated-policy question (temporal row) → as-of semantics; the
   superseded version is not silently served.
6. Show the golden gate: `pytest tests/regression` (stack) or read
   `evals/reports/comparison.md` — end on the six baselines.

**If Docker is unavailable:** pivot to the committed artifacts
(`evals/reports/comparison.md`, the unit suite, the whiteboard script) —
never fake a demo.
