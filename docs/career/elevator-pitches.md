# Elevator pitches — 30 seconds, 90 seconds, 3 minutes

## 30 seconds
"I built a production-grade agentic RAG platform: hybrid retrieval with
reciprocal rank fusion on Postgres and pgvector, a deterministic agent
state machine with hard caps, RBAC and freshness enforced in the SQL
WHERE clause before ranking, and a CI quality gate over a 50-row golden
set across six baselines. Zero unauthorized citations is a gate, not a
claim."

## 90 seconds
Add: the architecture paragraph (single store, RRF, cross-encoder
rerank, 10-state machine), the measured chain (lexical 0.486 → hybrid
0.943 Recall@k, behavior 0.960 agentic — mock provider, labeled), and
the honesty system (the claims checker that fails CI on drift; judge
layer blocked and said so).

## 3 minutes
The deep-dive.md 2-minute version, then one incident story (Story 1:
the RBAC query that never ran), then the weakest part, unprompted.
