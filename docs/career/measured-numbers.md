# Measured numbers — the only values the career kit may quote

> Every number below is read from a committed artifact you can regenerate
> with one command. If an interviewer asks "where does that come from?",
> the answer is the artifact path in the right column — never a memory.
> Provider mode for every measured value: **mock** (deterministic); the
> LLM-judge layer is implemented but **blocked** in this environment
> (see `docs/reviews/llm_judge_methodology.md`).

## Pipeline baselines — golden set, 50 rows, 10 categories (mock provider)

| Baseline | Behavior | Pattern | Recall@k | MRR | Source hit | Verified cites | Unexpected fail |
|---|---:|---:|---:|---:|---:|---:|---:|
| baseline_1_naive | 0.840 | 0.657 | 0.886 | 0.857 | 0.886 | 1.000 | 0.140 |
| baseline_2_dense | 0.840 | 0.657 | 0.886 | 0.857 | 0.886 | 1.000 | 0.140 |
| baseline_3_lexical | 0.580 | 0.400 | 0.486 | 0.486 | 0.486 | 1.000 | 0.420 |
| baseline_4_hybrid | 0.880 | 0.686 | 0.943 | 0.900 | 0.943 | 1.000 | 0.100 |
| baseline_5_hybrid_reranked | 0.880 | 0.686 | 0.943 | 0.900 | 0.943 | 1.000 | 0.100 |
| baseline_6_agentic | 0.960 | 0.686 | 0.943 | 0.900 | 0.943 | 1.000 | 0.040 |

Source: `evals/reports/comparison.md` — regenerate with
`make eval-compare` (DB stack required) or read the committed report.

## Headline deltas (derived, arithmetic on the table above)

- Lexical-only → hybrid: Recall@k **0.486 → 0.943** (+45.7pp); MRR 0.486 → 0.900.
- Hybrid vs hybrid+reranked on this set: **identical** — the committed CI
  environment runs the reranker in deterministic test-passthrough mode, so
  the golden set does not separate them. Say that; do not claim a rerank
  lift that the artifacts do not show.
- Agentic: behavior compliance **0.960** (best of all baselines) and the
  lowest unexpected-failure rate (**0.040**), at Recall@k 0.943.
- Recall@k for the agentic baseline was **understated at 0.857** before
  2026-12-22: the eval derived it from *citations* (a top-subset of what
  the agent retrieved) instead of the agent's retrieved-chunk list. The
  runner now counts retrieval truth (`AgentResult.retrieved_chunk_ids`);
  agentic Recall@k is 0.943 — matching hybrid, with no recall penalty for
  the agent loop. The prior "hybrid recalls better than agentic" claim
  was a measurement artifact, not a retrieval finding.

## Smoke run (10 rows, mock provider, committed report)

`evals/reports/eval-20261023-104203.json`: behavior 1.0, pattern 1.0,
recall@k 1.0, MRR 1.0, verified-citation rate 1.0, unauthorized
citations 0, p95 latency 5 ms, avg cost $2.667e-05, safe-withhold 0.4.

## Code facts (read from source, stable)

- Agent caps: `max_steps=8`, `max_tool_calls=10`, `global_timeout_s=30`,
  `max_replans=1` — `src/agents/state.py`.
- Orchestrator: 289 lines + a 96-line `AgentState` dataclass
  (`src/agents/orchestrator.py`, `src/agents/state.py`).
- 10 regex injection patterns (`KNOWN_INJECTION_PATTERNS`,
  `src/security/prompt_injection.py`), each unit-tested.
- 5 RBAC roles; RBAC enforced pre-retrieval via `rag.access_matches`
  (`src/security/rbac.py`, alembic 0002).
- 6 baselines, 50-row golden dataset, 10 categories, 7 expected behaviors
  (`evals/run.py`, `evals/datasets/golden.jsonl`).
- CI quality gates: behavior ≥ 0.90, pattern ≥ 0.60, recall@k ≥ 0.80,
  unexpected failures ≤ 0.05, unauthorized citations == 0
  (`.github/workflows/ci.yml`).
- 9 versioned prompts in `prompts/v1/`.

## Blocked / not measured — say these out loud in interviews

- **LLM-judge metrics** (faithfulness, answer correctness, hallucination
  rate as judged scores): implemented, blocked without a real provider.
  The deterministic proxy that IS measured: pattern faithfulness (0.686
  agentic; an extractive-grounding proxy, not a judge score).
- **Real-LLM latency and cost**: p95 5 ms and $2.67e-05 are MOCK-provider
  smoke numbers. Real-pipeline economics are a design estimate from
  `PRICE_TABLE` (`src/llm/provider.py`), not a measurement.
- **Live bge-m3 / bge-reranker numbers**: deterministic test doubles in
  every committed run (`docs/reviews/test_matrix.md` §14).
- **Multi-tenancy**: single-tenant today. `tenant_id` does not exist in
  the schema; the honest answer is the design sketch in
  `question-bank.md`, labeled as design.
