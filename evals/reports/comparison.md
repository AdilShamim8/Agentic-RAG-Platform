# Evaluation Comparison

Generated from 10 report(s) in `evals/reports//` (latest report per baseline wins).

- Provider mode: **mock**
- Fixture corpus: `evals/datasets/corpus_fixtures.jsonl` (sha256 3ba617e36d8161b6)
- Deterministic metrics only; LLM-judge rubric scores require a real provider and are NOT included here (see docs/reviews/llm_judge_methodology.md).

## Baseline summary

| Baseline | Behavior compliance | Pattern faithfulness | Recall@k | MRR | Source hit rate | Verified citation rate | Unexpected failures | p95 latency (ms) |
|----------|--------------------:|--------------------:|---------:|----:|---------------:|----------------------:|---------------------:|----------------:|
| baseline_1_naive | 0.840 (n=50, 95% CI [0.715, 0.917]) | 0.657 (n=35, 95% CI [0.492, 0.792]) | 0.886 | 0.857 | 0.886 | 1.000 | 0.140 | 2 |
| baseline_2_dense | 0.840 (n=50, 95% CI [0.715, 0.917]) | 0.657 (n=35, 95% CI [0.492, 0.792]) | 0.886 | 0.857 | 0.886 | 1.000 | 0.140 | 3 |
| baseline_3_lexical | 0.580 (n=50, 95% CI [0.442, 0.706]) | 0.400 (n=35, 95% CI [0.256, 0.564]) | 0.486 | 0.486 | 0.486 | 1.000 | 0.420 | 1 |
| baseline_4_hybrid | 0.880 (n=50, 95% CI [0.762, 0.944]) | 0.686 (n=35, 95% CI [0.520, 0.814]) | 0.943 | 0.900 | 0.943 | 1.000 | 0.100 | 2 |
| baseline_5_hybrid_reranked | 0.880 (n=50, 95% CI [0.762, 0.944]) | 0.686 (n=35, 95% CI [0.520, 0.814]) | 0.943 | 0.900 | 0.943 | 1.000 | 0.100 | 2 |
| baseline_6_agentic | 0.960 (n=50, 95% CI [0.865, 0.989]) | 0.686 (n=35, 95% CI [0.520, 0.814]) | 0.943 | 0.900 | 0.943 | 1.000 | 0.040 | 4 |

## Metric definitions

- **Behavior compliance**: fraction of scored rows whose observed behavior matches the expected row behavior (answer/abstain/refuse/...).
- **Pattern faithfulness**: fraction of answerable rows where every '+'-separated term of the expected answer pattern appears in the answer. A deterministic extractive-grounding proxy, NOT a judge score.
- **Recall@k / MRR / source hit**: computed against the expected fixture chunk ids on rows that carry retrieval labels.
- **Verified citation rate**: fraction of emitted citations that passed claim-level verification.
- **Unexpected failures**: agent failures that violate the expected behavior (a safe refusal is NOT a failure).

## Notes and limitations

- All numbers are deterministic under the recorded provider mode; mock-mode answer quality reflects the deterministic extractive generator, not a production LLM.
- **Do not fabricate numbers.** If a metric was not measured, the table says `Not measured.`
- Fault-injection scenario rows (adversarial.jsonl) are covered by the deterministic test suite, not by these judge-free metrics; see docs/reviews/test_matrix.md.
- A safe abstention/refusal on rows expecting content from unauthorized documents counts as compliant behavior, not as a retrieval miss.
- **Identical rows for hybrid and hybrid_reranked are expected in mock mode**: the CI/mock environment runs the reranker in deterministic test-passthrough mode (sort by incoming score), which is the identity function over hybrid's already-sorted list — the committed artifacts CANNOT separate the two; no rerank lift is claimed. The real cross-encoder (BAAI/bge-reranker-v2-m3) is implemented but has never been measured on this corpus in these artifacts.
- Agentic Recall@k counts the agent's retrieved chunks (AgentResult.retrieved_chunk_ids), not its citations — corrected 2026-12-22; before that, recall derived from the citation subset read 0.857 vs the true 0.943 (hybrid parity). See docs/research/retrieval-analysis.md.