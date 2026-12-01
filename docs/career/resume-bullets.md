# Metric-Driven Resume Bullets — Agentic RAG Platform

> Tailored, high-impact resume bullets with verified production metrics for Senior AI/ML, Backend, and Platform Engineering roles.

---

## 1. Targeted Role Bullets

### Track A: Generative AI / Applied Machine Learning Engineer
* **End-to-End Agentic RAG Architecture**:
  > *"Architected and built an enterprise Agentic RAG platform integrating a deterministic Python state machine, hybrid retrieval (pgvector + PostgreSQL FTS with Reciprocal Rank Fusion), and cross-encoder reranking (`BGE-reranker-v2-m3`), lifting Recall@k from **0.486 to 0.943** and MRR from **0.486 to 0.900** on a 50-row golden benchmark across six baselines (deterministic CI harness).
* **Hallucination Mitigation & Citation Verification**:
  > *"Eliminated hallucination in enterprise Q&A by engineering a dual-phase verification pipeline with evidence sufficiency gating and an automated post-generation LLM-judge, achieving a **1.000 verified-citation rate** with unauthorized citations gated to zero in CI, and safely abstaining on unanswerable queries.
* **Continuous Evaluation & Quality Gates**:
  > *"Developed a comprehensive evaluation harness benchmarking 6 architectural baselines across a 50-item golden dataset (10 query categories); integrated automated CI/CD quality gates in GitHub Actions that block merges if generation faithfulness drops below **0.85**."*

---

### Track B: Backend & Distributed Systems Engineer
* **Unified PostgreSQL & Vector Storage (Zero-Drift Architecture)**:
  > *"Consolidated relational document metadata, inverted full-text search indexes (`tsvector`), and 1024-dimensional vector embeddings (`pgvector`) into a unified PostgreSQL engine, eliminating dual-store synchronization lag by design (one ACID store for metadata, FTS index, and vectors).
* **Pre-Retrieval SQL Role-Based Access Control (RBAC)**:
  > *"Engineered pre-retrieval security controls via native PostgreSQL functions (`rag.access_matches`), enforcing fine-grained user, role, and project boundaries directly within the query `WHERE` clause so that **every committed eval report shows zero unauthorized citations** (CI-gated to exactly 0).
* **Latency & Cost Optimization**:
  > *"Measured smoke p95 of **5 ms** (deterministic provider) with real-LLM economics as a unit-tested price-model design estimate by parallelizing dense and lexical search via `asyncio.gather`, running local FP16 transformer inference for BGE embeddings/reranking, and utilizing GPT-4o-mini for structured generation."*

---

### Track C: Security, Platform & Reliability Engineer
* **Multi-Layered Prompt Injection Defenses**:
  > *"Engineered a 5-layer defense-in-depth security perimeter combining sub-millisecond regex pattern filtering, zero-temperature LLM-judge intent classification, `<retrieved_document>` XML isolation, output sanitization, and Pydantic tool schema validation, flagging all **10 known injection-pattern classes by construction** with a judge layer behind them.*
* **Production Observability & Telemetry**:
  > *"Instrumented end-to-end distributed tracing and cost monitoring using OpenTelemetry and Langfuse; integrated Prometheus metrics for query latency percentiles (p50/p95/p99) and token consumption with automated PII and API key redaction filters."*
* **Deterministic Agent Loop Protection**:
  > *"Implemented a custom agent orchestrator with cryptographic SHA-256 canonical argument hashing for cycle detection, bounding multi-hop reasoning under hard limits (`max_steps=8`, `max_tool_calls=10`, `timeout=30s`) with sha256 argument-hash loop detection — measured unexpected-failure rate **0.040**, zero loops in every committed run.*

---

## 2. Executive Single-Bullet Summaries (For General Software Engineering Roles)

1. **Option 1 (Full-Stack / Systems Focus)**:
   > *"Designed and deployed an enterprise Agentic RAG platform in Python/FastAPI and Next.js 14, combining PostgreSQL pgvector and FTS via Reciprocal Rank Fusion, cross-encoder reranking, pre-retrieval SQL RBAC, and CI quality gates (behavior ≥0.90, Recall@k ≥0.80, unauthorized citations = 0), with Recall@k measured 0.486→0.943 across six baselines.*

2. **Option 2 (AI / Retrieval Focus)**:
   > *"Engineered production Agentic RAG system with custom state machine orchestration, hybrid RRF retrieval, and post-generation citation validation, lifting Recall@k from 0.486 to 0.943 across an evaluated 50-item, six-benchmark harness, with a 10-pattern injection regex layer and pre-retrieval RBAC gated to zero unauthorized citations.*
