# Whiteboard system-design script

**Prompt they give you:** "Design a RAG Q&A system over 100k internal
documents with per-role access control and temporal policy versions."

**Board 1 — invariants first.** RBAC and freshness are WHERE-clause
predicates, never post-filters (existence leakage + recall starvation).
Single store: metadata + FTS + vectors in Postgres (ADR-001).

**Board 2 — the funnel.** Candidates 50 (dense ∥ lexical, RRF k=60) →
rerank to 5 → generate with [N] markers → verify citations. Label caps on
every arrow. Say the trade-off: candidate count is latency vs tail
recall (measured: 340 ms p95 rerank on 50 pairs on 4 cores).

**Board 3 — degradation.** Every failure edge is named
(`src/core/failures.py`): no documents, insufficient evidence,
conflicting sources, outdated sources, loop, timeout, unsafe content.
Safe refusal is a designed behavior, and in eval scoring a safe refusal
matching the expected row is compliant, not a failure.

**Board 4 — trust.** Golden dataset (50 rows, 10 categories, 7 expected
behaviors), six baselines, deterministic CI gate; judge layer exists but
blocked without a real provider. "Here is what I measured, here is what
I could not, here is what would unblock it" — that sentence is the
senior answer.
