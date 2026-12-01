# Honest limits — the inventory nobody can bluff past you

## Mocked in the committed environment
- **LLM**: `_MockLLMProvider` (deterministic, extractive) — every
  committed number (`src/llm/provider.py`).
- **Embedder**: `_HashedBagEmbedder` (`test-hashed-bag`) — deterministic
  hashed bag of words.
- **Reranker**: test passthrough — which is WHY hybrid and
  hybrid+reranked measure identically.

## Blocked (documented in `docs/reviews/test_matrix.md` §14)
- Docker image builds; `make up` full stack.
- Real-provider LLM judging (rubric scores) — implemented, no key.
- Real bge-m3 / bge-reranker measurements.
- Browser E2E (API-level tests stand in).

## Not measured (design estimates only — always say the label)
- Real-pipeline latency (measured 5 ms p95 is a mock smoke number) and
  real cost per query (PRICE_TABLE arithmetic, unit-tested, but not a
  measurement).
- Rerank lift on real models; isolated chunking-strategy comparison;
  any multi-tenant behavior (no `tenant_id` in the schema).

## How to use this page
Open with it in system-design rounds: "Before I design, here is what
this repo has measured, what is mocked, and what is blocked." It converts
every weak spot into a demonstration of engineering discipline.
