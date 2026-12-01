# Evidence map — claim → artifact → command

> The interview-selection contract: any number you say out loud must be
> openable in under 30 seconds. Machine-checked by
> `scripts/check_career_claims.py` (CI-wired).

| If you claim... | The artifact | Regenerate with |
|---|---|---|
| Hybrid beats lexical 0.943 vs 0.486 Recall@k | `evals/reports/comparison.md` | `make eval-compare` |
| Agentic behavior compliance 0.960 | `evals/reports/comparison.md` | `make eval-compare` |
| Verified-citation rate 1.000, unauthorized citations 0 | `evals/reports/comparison.md` + CI gate `.github/workflows/ci.yml` | `make eval-smoke` |
| 50-row golden set, 10 categories, 7 behaviors | `evals/datasets/golden.jsonl` | `pytest tests/regression` (stack) |
| Agent caps (8 steps / 10 tools / 30 s / 1 replan) | `src/agents/state.py` | `pytest tests/unit/test_agent_state*.py` |
| Deterministic loop detection (sha256 args) | `src/agents/state.py` | `pytest tests/unit/test_agent_loop_detection.py` |
| 10 injection patterns, regex short-circuit | `src/security/prompt_injection.py` | `pytest tests/unit/test_prompt_injection.py` |
| RBAC pre-retrieval (rag.access_matches) | `alembic/versions/0002_*`, `src/security/rbac.py` | `pytest tests/security` (postgres) |
| CI quality gates (behavior ≥ .90, recall ≥ .80, ...) | `.github/workflows/ci.yml` eval-smoke job | push, watch the gate |
| 6 baselines exist | `evals/run.py` `BASELINE_NAMES` | `python -c "from evals.run import BASELINE_NAMES; print(BASELINE_NAMES)"` |
| Mock-provider smoke 1.0/1.0/1.0, p95 5 ms | `evals/reports/eval-20261023-104203.json` | `make eval-smoke` (stack) |
| LLM-judge layer implemented + blocked | `docs/reviews/llm_judge_methodology.md` | read the status table |
| 5 roles, permission matrix | `src/security/rbac.py` `ROLES` | `pytest tests/unit/test_rbac_matrix.py` |
| Price table for cost estimates | `src/llm/provider.py` `PRICE_TABLE` | `pytest tests/unit/test_llm_pricing.py` |
| Job queue with orphan requeue | `apps/api/app/core/jobs.py` | `pytest tests/unit/test_jobs_queue_roundtrip.py` |
| RRF fusion math (k=60, rank-only) | `src/retrieval/hybrid.py` | `pytest tests/unit/test_rrf_*.py` |
| Freshness as-of semantics | `src/retrieval/freshness.py` | `pytest tests/unit/test_freshness_*.py` |
| The audit that fixed 20 broken doc links | `scripts/check_doc_links.py` | `python scripts/check_doc_links.py` |

## Rules of engagement

1. Never quote a number that is not in this map or `measured-numbers.md`.
2. Design estimates (real-LLM cost, live latency) are allowed ONLY with the
   words "design estimate" in the same sentence.
3. When something is blocked (real provider, real models), saying "blocked,
   here is exactly what would unblock it" is a stronger answer than a
   number you cannot defend.
