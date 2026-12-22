# Mission Gap Matrix — 2026-12-22

**Repo:** `AdilShamim8/Agentic-RAG-Platform` · **Baseline:** `main` @
`13b1ff0ad30f7d927f0399118523a7512be568d2` (300 commits) · **Branch:**
`feat/research-backed-rag-hardening` · **Environment:** CPython 3.12.16,
user-space PostgreSQL 17.12 + pgvector 0.8.0 (port 5433), mock provider
(`OPENAI_API_KEY=sk-test`), `EMBEDDING_MODEL=test-hashed-bag`,
`RERANKER_MODEL=test-passthrough`.

**Baseline verification (before any change):** full suite **393 passed**
(unit+integration) + 16 security + 6 regression, after standing up the DB
stack (migrations + seed + fixtures). The mission brief's five starting
observations were all reproduced exactly (hybrid Recall@k 0.943, agentic
0.857, agentic behavior 0.96 vs hybrid 0.88, hybrid == hybrid_reranked,
mock-only comparison) — then two of them were *resolved* rather than
accepted (see G3/G4).

## Gap matrix

| ID | Finding (verified) | Evidence | Severity | Status |
|---|---|---|---|---|
| G1 | Eval reports had no experiment identity: no model/dataset/prompt provenance; two runs with different embedding configs were indistinguishable | `evals/run.py` pre-mission wrote only timestamped name + 2 hashes; mission Phase 1 explicitly demands run manifests | high | **FIXED** — `src/evaluation/manifest.py`; every report now embeds experiment_id, provider_mode, embedding/reranker/LLM models, dataset+corpus digests, prompts fingerprint, git state, config_fingerprint (5 tests) |
| G2 | Three config tests leaked a throwaway `DATABASE_URL` into the whole pytest process, poisoning later tests in the same run (an environment bug masquerading as a product regression: golden-regression read behavior=0.4) | `tests/unit/test_agent_caps_config.py:15` et al. `os.environ.update(ENV)` with no restore; bisected live | high | **FIXED** — monkeypatch in 3 files |
| G3 | Agentic Recall@k measured from *citations*, not retrieval: 0.857 was a measurement artifact; true value 0.943 (hybrid parity). Mission premise "agentic recall lower" = measurement error | `evals/run.py:284` pre-fix; row-level evidence: 3 "misses" had expected chunk retrieved-but-rank-2 | **critical (science)** | **FIXED** — runner uses `AgentResult.retrieved_chunk_ids`; docs re-synced; career gate 0 violations |
| G4 | hybrid vs hybrid_reranked identical rows left unexplained in the artifact | 50/50 identical retrieved lists; cause = test-passthrough identity function | medium | **FIXED (documentation)** — compare.py writes the cause + real-reranker-never-measured note INTO every regenerated comparison.md; full analysis in docs/research/retrieval-analysis.md |
| G5 | Rates reported without denominators or uncertainty | comparison.md pre-mission | medium (mission Phase 3) | **FIXED** — Wilson 95% intervals + n in summary and table (4 tests; Wilson cross-checked vs quadratic-roots derivation, 1e-9) |
| G6 | Re-ingest of changed content created a second document; old chunks stayed searchable in both indexes (stale-index exposure, mission Phase 4) | found by new lifecycle test; `ingest_bytes` had no same-title update path | **high (product)** | **FIXED** — supersede: version bump + chunk replacement + version record + audit; lifecycle + dedup tests (suite 404) |
| G7 | Real cross-encoder reranker never measured on fixture corpus | `FlagEmbedding`/torch not installable in this sandbox (download too large) | medium | **BLOCKED** — documented in retrieval-analysis.md; honestly labeled *not executed* |
| G8 | Real-provider (LLM-judge) evaluation | no credentials authorized; mission forbids paid charges without authorization | high (mission Phase 1) | **BLOCKED by design** — mock kept as reliable CI mode; separation enforced (manifest provider_mode; comparison labels mock); rubric docs referenced |
| G9 | 5 open dependabot PRs (#17-#21) unreviewed | apps/web dev deps | medium | **REVIEWED, not merged** — see below |

## Dependabot PR review (individual, per mission Phase 8)

Reviewed against compatibility risk, none merged (no authorization to
merge into main; branch policy respected):

- **#21 postcss 8.5.34 → 8.5.35** — patch bump, safe. Low risk. Approve-able.
- **#20 typescript 7.0.2 → 7.1.2** — minor bump within the same major;
  type-only surface. Low risk, validate `npm run build` after merge.
- **#18 @radix-ui/react-toast 1.2.2 → 1.3.6** — minor bump, component
  library; verify the toast rendering in the UI after merge.
- **#17 eslint 8.57.0 → 10.17.0** — **major jump (v8 → v10)**: config-format
  and plugin-compatibility risk (`eslint-config-next` peer range must
  accept v10). NOT a blind merge; requires a lint-config migration pass.
- **#19 tailwindcss 3.4.10 → 4.3.5** — **major jump (v3 → v4)**: breaking
  changes in config (`tailwind.config.js` → CSS-first), PostCSS plugin
  setup, and class detection; interacts with #21. Requires a dedicated
  migration branch + visual validation. NOT a blind merge.

All five remain open pending the maintainer's decision; this mission's
branch does not touch `apps/web` dependencies.

## Baseline commands verified this mission

`make test` equivalents (pytest full: 393→404), `make eval-smoke` (10/10
behavior after the env contract was honored), `make eval` (all 6
baselines, twice — before/after the recall fix), `make eval-compare`,
`make career-check` (0 violations), `make doc-links` (0 broken).
`make lint`/`make bench`/`make validate-release`: rolled in the final
phase (see final report).
