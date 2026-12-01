## What

<!-- one or two sentences: what changed and why -->

## Evidence

- [ ] `make lint` green (ruff + black + mypy)
- [ ] `pytest tests/unit -q` green locally
- [ ] CI green (unit + integration + security + regression + eval-smoke gate)

## Contracts kept

- [ ] No new runtime dependency without an ADR
- [ ] Deterministic offline test doubles preserved (test-hashed-bag / test-passthrough)
- [ ] Docs updated if behavior/numbers changed — `python scripts/check_doc_links.py` green
- [ ] Career-kit numbers unchanged OR re-anchored in the same PR
      (`python scripts/check_career_claims.py` green)

## Follow-ups

<!-- incident-worthy? docs to update? ADR needed? -->
