# Behavioral questions — mapped to real incidents

Every answer cites the artifact the story comes from. If asked something
not on this list, the fallback structure is: Situation (one sentence) →
Decision → Trade-off I accepted → Where it is recorded.

- **"Tell me about a time you were wrong."** Story 1: the RBAC filter
  looked correct, was unit-tested, and had never run for unfiltered
  queries — `src/retrieval/sqlfilters.py` docstring.
- **"A decision you made with incomplete data."** Recording the reranker
  latency trade-off instead of waiting for a perfect benchmark —
  engineering journal, ingestion phase.
- **"Something you shipped that you'd fix differently now."** Auth v1's
  refresh token handling — became the rotation + revocation series
  (aa496c0).
- **"How do you handle production incidents?"** The failure taxonomy: 17
  named states, each with a user-safe message (`src/core/failures.py`) —
  the answer is a designed taxonomy, not improvisation.
- **"Disagreement with a teammate about architecture."** LangGraph vs a
  custom state machine: the trade-off is written down as ADR-004 with the
  rejected alternative and its costs — that is how you disagree on
  record.
- **"How do you earn trust in your numbers?"** This kit: a checker script
  that fails CI when the docs drift from the eval artifacts
  (`scripts/check_career_claims.py`).
