# Changelog

## [Unreleased] — research-backed hardening mission (2026-12-22)

Branch `feat/research-backed-rag-hardening` (10 commits). Baseline: main @ 13b1ff0a.

### Fixed

- **Agentic Recall@k was measured from citations, not retrieval** — 0.857 was
  a measurement artifact; true value 0.943 (hybrid parity). Row-level
  evidence: all 3 "missed" chunks were retrieved but uncited (rank 2).
- **Stale-index exposure on re-ingest**: changed content for an existing
  title created a second document while the old chunks stayed fully
  searchable. Same-title re-ingest now supersedes (version bump, chunk
  replacement, version record, audit). Enforced by lifecycle + dedup tests.
- **Test-env poisoning**: three config tests leaked a throwaway
  DATABASE_URL into the whole pytest process.
- **make validate-release failed on fresh clones**: scripts missing the
  executable bit; `infra/` documented in README but absent — both fixed.

### Added

- **Run manifests**: every eval report embeds experiment_id, provider_mode,
  embedding/reranker/LLM identities, dataset+corpus digests, prompts
  fingerprint, git state, and a config fingerprint.
- **Uncertainty**: Wilson 95% intervals + denominators on every headline
  rate, in the summary and comparison table.
- The **mission gap matrix** and the **retrieval research report**
  (docs/audits/MISSION_GAP_MATRIX.md, docs/research/retrieval-analysis.md),
  including the hybrid==hybrid_reranked explanation (test-passthrough
  identity) written into every regenerated comparison.md.

### Numbers (mock mode, golden set)

Agentic behavior 0.960 (unchanged; real edge), Recall@k 0.857 → **0.943**,
MRR → 0.900, unexpected failures 0.040. Suite 393 → **404**. `make lint`
green (ruff+black+mypy 64 files). doc-links / career-claims / validate-release
all green.

### Blocked (honest)

Real cross-encoder reranker measurement (FlagEmbedding/torch not
installable in the sandbox); real-provider LLM-judge runs (no authorized
credentials). Both labeled *not executed* in the artifacts.


All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- MCP-compatible tool layer (spec section 46)
- Additional source connectors (Notion, GitHub, Slack)
- HNSW index migration for > 1M chunk corpora
- Streaming agent state to frontend (real-time plan visualization)

## [1.0.0] - YYYY-MM-DD

### Added
- **Hybrid retrieval** combining dense (pgvector) + lexical (Postgres FTS) with Reciprocal Rank Fusion.
- **Cross-encoder reranking** via `BAAI/bge-reranker-v2-m3`.
- **Agentic orchestration** with custom state machine: intent classification, planning, multi-step retrieval, tool use, evidence validation, citation validation.
- **Tool system**: `search_documents`, `search_by_date`, `search_by_project`, `search_by_department`, `get_document_versions`, `memory_search`, `memory_write`.
- **Memory system**: short-term (conversation) + long-term (persistent) with extraction, conflict resolution, expiry, and audit trail.
- **Document freshness**: version metadata, effective date logic, conflict detection, temporal retrieval.
- **Citation engine**: inline marker parsing, mapping to retrieved chunks, validation against evidence.
- **RBAC** enforced at SQL layer (pre-retrieval filtering) with roles, permissions, and access-policy JSON per chunk.
- **Prompt injection defenses**: input classifier, retrieved-content isolation, output sanitizer, tool argument validation.
- **Evaluation framework**: golden dataset, retrieval metrics (Recall@K, MRR, nDCG), generation metrics (faithfulness, citation correctness, hallucination rate), system metrics (p50/p95/p99, cost).
- **Six baselines**: naive, dense, lexical, hybrid, hybrid+rerank, agentic.
- **Observability**: OpenTelemetry tracing (Langfuse), Prometheus metrics, structured JSON logs with PII redaction, cost tracking.
- **Failure handling**: 16 explicit failure states with user-friendly messages, retry policies, loop detection, timeouts.
- **Frontend**: Next.js 14 with chat UI, clickable citations, evidence inspector, memory controls, admin dashboard.
- **API**: `/auth`, `/documents`, `/search`, `/query`, `/conversations`, `/memory`, `/evaluations`, `/health`, `/admin`.
- **Database**: PostgreSQL 16 + pgvector 0.7, Alembic migrations, 17 tables.
- **CI/CD**: GitHub Actions with lint, type-check, unit, integration, security, eval-smoke, build.
- **Deployment**: Docker Compose for dev/staging, Kubernetes manifests for prod (optional), blue/green deployment.
- **Documentation**: 13 architecture diagrams (Mermaid), 8 ADRs, 14 learning docs, final report, interview guide.
- **Security**: threat model, security architecture, prompt injection analysis, adversarial test report.

### Security
- Pre-retrieval RBAC filtering prevents unauthorized chunk access.
- Memory retrieval filtered by `user_id` always; cross-user leakage tests pass.
- Prompt injection blocked on all 10 attack patterns in the adversarial set.
- Secrets never logged; structlog redaction filter verified.

### Known limitations
- Single-tenant deployment (multi-tenancy is a future milestone).
- No streaming of agent state to the frontend (only final answer streams).
- Reranker is CPU-bound; p95 latency on a 100-chunk candidate set is ~340 ms on a 4-core machine.
- Long-term memory extraction adds ~200 ms to each query (acceptable but visible).
- The `notion`, `gmail`, `jira` connectors are interface stubs only.

### Measured results
- See `evals/reports/comparison.md` for the full baseline comparison.
- See `docs/operations/performance.md` for latency benchmarks.
- See `docs/security/adversarial-report.md` for the security test results.

## [0.1.0] - YYYY-MM-DD
- Initial project skeleton.


---

## [Unreleased] — 2026-11-30 interview-selection + hardening series

### Fixed
- Career kit re-anchored: every quoted number now equals a committed
  artifact (six-baseline table, mock provider, labeled); unbacked
  numbers retired (84.2%, 62.4%, $0.0007, 2.8s, tenant_id claims).
- 20 broken markdown links across 5 docs (renamed ADRs, moved modules,
  a report that never existed).
- Multi-tenancy answer told the truth: single-tenant today; design path
  labeled as design.
- CI-gate thresholds quoted correctly in the guide (behavior/pattern/
  recall/unexpected/unauthorized, fail-closed on missing metrics).

### Added
- Interview-selection kit: measured-numbers, evidence map, question
  bank, STAR stories, behavioral map, deep-dive + whiteboard scripts,
  interviewer-role variants, honest-limits, failure stories,
  code-reading tour, live-demo script, elevator pitches.
- `scripts/check_doc_links.py` + `scripts/check_career_claims.py`,
  both unit-tested.
- Edge-case unit-test series across retrieval/agents/security/memory/
  evaluation/ingestion/core modules.

---

## [Unreleased] — 2026-11-30 production hardening (ops series)

### Added
- Community/ops: CODEOWNERS, dependabot (proposals only), PR checklist,
  issue templates (bug/feature/security) with the no-blank config.
- docs/references/: env-vars (generated from source), make-targets,
  failure-states, api-endpoints, prompts-catalog, baselines — all
  guard-tested against the tree.
- CI: the lint job now runs the doc-links and career-claims gates.
- Make: `doc-links` + `career-check` targets; validate_release.sh runs
  both before any release ZIP.

### Fixed
- pyproject identity (author/URLs) and the quickstart clone URL.
- 20 broken markdown links across 5 docs (renamed ADRs, moved modules,
  a report that never existed).
