# Interviewer-role variants — same truth, different depth

## Engineering hiring manager
Lead with outcomes and ownership: the six-baseline evaluation harness,
the CI quality gate with fail-closed thresholds, the incident series
(auth rotation, RBAC fix). Numbers: behavior 0.960 / Recall@k 0.943 /
zero unauthorized citations — mock provider, machine-checked.

## Peer engineer (the code reader)
Offer the code-reading tour (`code-reading-tour.md`). Expect questions
on RRF math (ranks only, k=60), the event-loop fixture, tool-arg
validation semantics (bool is not an integer), and why the failure
taxonomy refuses to improvise.

## Bar-raiser
Lead with the weakest part, unprompted: every committed number is
mock-provider; the judge layer is implemented but blocked; single-tenant.
Then the guardrail story: a checker that fails CI when docs drift from
artifacts. Seniority is the honesty plus the machine that enforces it.

## Security-focused interviewer
Walk the WHERE clause: access_matches pre-retrieval (alembic 0002),
freshness as-of semantics, the 10-pattern regex short-circuit that never
calls the LLM, HttpOnly refresh rotation with revocation (aa496c0), and
tool-call schema bounds. Zero unauthorized citations is a CI invariant,
not a claim.
