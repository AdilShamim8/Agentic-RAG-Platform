# Question bank — the hard questions, answered from artifacts

> Every answer names a file you can open mid-interview. Practice rule: if
> you cannot open the artifact in 30 seconds, do not say the number.

## The three questions that decide senior interviews

### Q: What is the weakest part of this project?

**A:** The committed evaluation numbers all come from the deterministic
mock provider — the LLM-judge layer is implemented but blocked without a
real API key, so judged faithfulness/hallucination scores have no
committed values (`docs/reviews/llm_judge_methodology.md`). I chose to
label that honestly everywhere rather than quote numbers I could not
regenerate. Second: it is single-tenant — no `tenant_id` anywhere in the
schema; the multi-tenant path is a design sketch, not a claim. Third:
`make up` depends on Docker; in restricted environments the matrix
documents exactly what is blocked (`docs/reviews/test_matrix.md` §14).

### Q: Show me where your numbers come from.

**A:** `evals/reports/comparison.md` (six baselines, golden 50, mock
provider) — regenerate with `make eval-compare`; the smoke report
`evals/reports/eval-20261023-104203.json` for p95 5 ms / avg cost
$2.67e-05; `scripts/check_career_claims.py` machine-checks that every
number in this kit equals the artifacts (CI-wired).

### Q: What would you do differently?

**A:** Two things. (1) The eval runner degraded silently when the DB was
unreachable — a run without services produced "60% unexpected failures"
instead of a loud environment error; I made the regression suite probe
connectivity and skip with a reason instead. (2) The career kit drifted
from the artifacts (20 broken doc links, numbers with no source) — that
audit is now a script and a CI gate rather than a one-time cleanup.

## Retrieval & evaluation

- **Why RRF over score fusion?** Dense cosine and lexical ts_rank_cd
  scores are incomparable scales; RRF uses only ranks
  (`src/retrieval/hybrid.py`, k=60, unit tests in
  `tests/unit/test_rrf_fuse.py`).
- **Why does hybrid tie hybrid+reranked in your table?** The committed
  CI environment runs the reranker as a deterministic passthrough double,
  so the golden set cannot separate them. A real-model rerank study is
  the blocked follow-up — say the mechanism (cross-attention vs
  bi-encoding) and the blocked status.
- **What is pattern faithfulness?** An extractive-grounding proxy (every
  '+'-separated expected term present in the answer), labeled as a proxy
  everywhere — never presented as a judge score (agentic: 0.686).
- **How do you prevent gates passing on missing data?** The CI gate fails
  when a metric is `None` — missing data cannot pass
  (`.github/workflows/ci.yml`, eval-smoke quality gate).

## Agent design

- **Why a custom state machine over LangGraph?** `ADR-004`: bounded
  explicit transitions, an `AgentState` dataclass, hard caps
  (8 steps / 10 tool calls / 30 s / 1 replan), sha256 argument-hash loop
  detection — a 289-line orchestrator we fully own
  (`src/agents/orchestrator.py`).
- **How does loop detection work?** Canonical JSON of tool args, sha256,
  16-char digest; a loop is the same (tool, args) in the last 2 calls
  (`src/agents/state.py`).
- **What is the failure taxonomy?** 17 failure states with user-safe
  messages (`src/core/failures.py`) — safe refusals are NOT failures in
  eval scoring (`evals/run.py` `_behavior_compliant`).

## Security

- **Pre- vs post-retrieval RBAC?** Post-retrieval leaks existence and
  starves top-k; here `rag.access_matches` runs in the WHERE clause
  (`alembic/versions/0002_access_matches_function.py`, ADR-008), and
  unauthorized citations are CI-gated to exactly 0.
- **Injection defense layers?** 10 regex patterns short-circuit before
  any LLM call (`src/security/prompt_injection.py`), XML
  `<retrieved_document>` isolation in the generator prompt
  (`src/agents/generator.py`), output sanitizer, JSON-schema tool bounds
  (`src/agents/tools/registry.py`).

## Design sketch (label it as design!)

- **"Make it multi-tenant."** Today: single-tenant, department-level
  access policies. Design: mandatory `tenant_id` on document/chunk +
  composite indexes, add `d.tenant_id = :tenant_id` to the same WHERE
  clause that already carries `access_matches`, namespace every Redis
  key `tenant:{id}:...`. The honest line: "none of that is implemented
  here; here is the migration order I would use."
