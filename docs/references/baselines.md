# The six baselines — the evaluation ladder

`evals/run.py` (`BASELINE_NAMES`) runs the same golden set (50 rows, 10
categories) through six architectural stages; the committed measured
table lives in `evals/reports/comparison.md` (mock provider — the only
committed numbers).

| Baseline | What it adds |
|---|---|
| baseline_1_naive | fixed-token chunking, dense-only, no rerank |
| baseline_2_dense | structure-aware chunking, dense retrieval |
| baseline_3_lexical | Postgres FTS only (the lexical tail) |
| baseline_4_hybrid | dense + lexical fused with RRF (k=60) |
| baseline_5_hybrid_reranked | + cross-encoder rerank (test-passthrough in CI) |
| baseline_6_agentic | + the full agent loop (plan, tools, evidence, citations) |

Run one: `make eval-baseline-6`. Compare all: `make eval-compare`.
The honest deltas live in `docs/career/measured-numbers.md`.
