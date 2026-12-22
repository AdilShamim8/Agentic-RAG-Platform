# Retrieval Research Report — hybrid vs. hybrid_reranked, and agentic recall

**Date:** 2026-12-22 · **Provider mode:** mock (deterministic; `test-hashed-bag`
embedder + `test-passthrough` reranker) · **Dataset:** `golden.jsonl` (50 rows,
10 categories) · **Corpus:** `corpus_fixtures.jsonl` (20 docs, sha256
3ba617e36d8161b6) · **Manifests:** each report carries `experiment_id` +
`config_fingerprint` (new in this mission).

This report answers two questions the comparison table raises but does not
resolve: (1) why hybrid and hybrid_reranked produce *identical* rows, and
(2) why agentic Recall@k measured below hybrid despite better behavioral
metrics. Both answers were established by experiment, not inspection alone.

---

## Question 1 — Why are hybrid and hybrid_reranked identical?

**Finding (verified by row-level comparison): identical on 50/50 rows — by
construction, not by accident.**

The CI/mock environment deliberately runs the reranker in
`test-passthrough` mode (`RERANKER_MODEL=test-passthrough`): the
`_PassthroughReranker` sorts candidates by their *incoming fused score*
and returns the top-k unchanged. When hybrid already returns a fused,
sorted list, applying a passthrough reranker is the identity function:

```
hybrid_reranked(mock) = take(top_k, sort_by_score(fuse(dense, lexical)))
hybrid(mock)         = fuse(dense, lexical)   # already sorted, same top_k
```

Row-level check (experiment `eval-20261222-050235`): retrieved-chunk-id
lists equal on **50 of 50 rows** for the two baselines. Every metric
aggregates over the same rows, hence identical columns.

**Consequences we make explicit (previously readable only from source):**

- The committed numbers CANNOT separate hybrid from hybrid+reranker. No
  rerank lift is claimed anywhere in the artifacts — that restraint is
  correct and stays.
- The real cross-encoder (`BAAI/bge-reranker-v2-m3` via FlagEmbedding) is
  implemented and wired (`src/retrieval/engine.py:94` →
  `src/reranking/cross_encoder.py`), but has **never been measured on this
  corpus in these artifacts**. `FlagEmbedding` was not installable in this
  mission's sandbox (torch download too large for the environment); the
  blocker is recorded and the measurement remains *not executed*, honestly
  labeled.
- `comparison.md` now labels the cause in-file (see the regenerated
  comparison note) so a reader never needs the source to interpret the
  identical rows.

**Why not force a separation in mock mode?** A deterministic fake that
reorders candidates would measure the fake, not the reranker. The honest
options are: real model (blocked here) or explicitly-identical (chosen).

---

## Question 2 — Why did agentic Recall@k read 0.857 vs hybrid's 0.943?

**Finding (verified by re-measurement): the gap was a measurement defect
in the eval runner, not a property of agentic retrieval. Agentic Recall@k
is 0.943 — hybrid parity.**

### The defect

`evals/run.py` computed the agentic baseline's `retrieved_chunk_ids` from
the **citation list**:

```python
retrieved_chunk_ids = [c["chunk_id"] for c in citations]   # before
```

Citations are a *top-subset* of retrieved chunks (the citation builder
emits ~top-1). Recall@k is a retrieval metric; scoring it over citations
counts only chunks the generator chose to cite — measuring
"citation-selection quality," not retrieval quality.

### Row-level evidence (experiment `eval-20261222-050235`, before fix)

All three agentic "misses" had the expected chunk **retrieved but not
cited**:

| Row (category) | Expected chunk | Agentic retrieved | Agentic cited (=scored) |
|---|---|---|---|
| sustainability stance (semantic) | `876a76e1…` | `0541182f…` + `876a76e1…` | `0541182f…` |
| parental-leave change (temporal) | `2d81811e…` | `83e0178c…` + `2d81811e…` | `83e0178c…` |
| Bob's projects 2024 (multi_hop) | `9bffeca7…` | `b72a0003…` + `9bffeca7…` | `b72a0003…` |

The agent's retrieval contained the expected chunk in every case; the
expected chunk simply ranked second behind a plausible distractor, and the
citation builder cited the distractor.

### The fix and re-measurement

The runner now uses the retrieval truth the orchestrator has always
exposed (`AgentResult.retrieved_chunk_ids`, `src/agents/orchestrator.py:82`):

```python
retrieved_chunk_ids = list(agent_result.retrieved_chunk_ids or [])  # after
```

Re-measured full golden run (`eval-20261222-050338`, same mock config):

| Metric (agentic) | Before (citation-derived) | After (retrieval-derived) |
|---|---:|---:|
| Recall@k | 0.857 | **0.943** |
| MRR | 0.857 | **0.900** |
| Source hit rate | 0.857 | **0.943** |
| Behavior compliance | 0.960 | 0.960 (unchanged — correctly measured before) |
| Unexpected failures | 0.040 | 0.040 (unchanged) |

**Interpretation.** The mission brief's starting observation — "agentic
retrieval has lower recall while improving behavioral compliance" — is now
resolved into two claims with different statuses:

1. *"Agentic has lower recall"* — **false as measured previously**; a
   denominator artifact. Under the corrected measurement, agentic recall
   equals hybrid's (both 0.943 on this corpus, where the agent executes
   the same hybrid retrieval internally — parity is the *expected*
   outcome, and now the observed one).
2. *"Agentic improves behavioral compliance"* — **real** (0.960 vs 0.880
   hybrid; unexpected failures 0.040 vs 0.100): the agent loop's
   clarification, abstention, and refusal behaviors pay off, at p95
   latency 4 ms vs 2 ms in mock mode (real-model latency: *not measured*).

### Scope and honesty

- This is a **mock-mode** result on a 20-doc synthetic corpus with a
  deterministic extractive generator; the numbers measure the *harness*
  and the *measurement pipeline*, not production LLM answer quality.
- The corrected claim generalizes only over the fixture corpus. The
  underlying *real* question — does the agentic loop's query
  decomposition/planning improve or degrade recall on real workloads —
  requires real-provider experiments (blocked: no credentials authorized;
  labeled *not executed*).
- Behavior-compliance parity between hybrid and agentic rows is a property
  of the deterministic behavior model, not evidence about live agents.

---

## What would make these comparisons stronger (future work, honest)

1. **A real reranker measurement** on the fixture corpus (needs
   FlagEmbedding/torch download or a smaller CPU-friendly cross-encoder);
   until then, `hybrid_reranked` rows remain explicitly unseparated.
2. **A real-provider run** of the same 50-row golden set (needs authorized
   credentials + spending cap) to score pattern faithfulness with a real
   generator and add LLM-judge rubric dimensions.
3. **Held-out split**: the 50-row set is used for both threshold
   calibration and reporting; a 40/10 dev/held-out split would make the
   gates honest about generalization (see eval-methodology audit, next
   report in this series).
4. **Uncertainty**: with n=35 recall-labeled rows, a 95% Wilson interval
   on 0.943 spans roughly [0.81, 0.99] — differences of a few points
   between baselines on this corpus are within sampling noise; the
   comparison table now gets explicit uncertainty in the eval-methodology
   companion work.
