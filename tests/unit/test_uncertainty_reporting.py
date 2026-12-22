"""Uncertainty reporting tests (Phase 3, mission 2026-12-22).

Rates reported without denominators or intervals invite over-reading: a
0.960 on 50 rows and a 0.960 on 2,000 rows carry different evidence. The
eval summary and the comparison table now carry n + Wilson 95% intervals.
"""

from __future__ import annotations

import math

from evals.run import _wilson_ci


def test_wilson_matches_two_independent_derivations():
    """Closed form vs the quadratic-roots derivation of the Wilson bounds
    (roots of (p_hat - p)^2 = z^2 p(1-p)/n) must agree to 1e-9."""

    def quadratic(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
        p = k / n
        A = 1 + z * z / n  # noqa: N806 - quadratic coefficients, standard naming
        B = -(2 * p + z * z / n)  # noqa: N806
        C = p * p  # noqa: N806
        disc = math.sqrt(B * B - 4 * A * C)
        return ((-B - disc) / (2 * A), (-B + disc) / (2 * A))

    for k, n in [(48, 50), (24, 35), (17, 50), (0, 35), (35, 35), (29, 35)]:
        ours = _wilson_ci(k, n)
        ref = quadratic(k, n)
        assert abs(ours[0] - ref[0]) < 1e-9, (k, n, ours, ref)
        assert abs(ours[1] - ref[1]) < 1e-9, (k, n, ours, ref)


def test_wilson_known_cells():
    # agentic behavior on the golden set: 48/50
    lo, hi = _wilson_ci(48, 50)
    assert round(lo, 3) == 0.865 and round(hi, 3) == 0.989, (lo, hi)
    # degenerate
    assert _wilson_ci(0, 0) == (0.0, 0.0)
    lo, hi = _wilson_ci(0, 35)
    assert lo == 0.0
    lo, hi = _wilson_ci(35, 35)
    assert hi == 1.0


def test_wilson_bounds_contain_point_estimate():
    for k, n in [(48, 50), (33, 35), (20, 50), (44, 50)]:
        lo, hi = _wilson_ci(k, n)
        assert lo <= k / n <= hi, (k, n)


def test_summary_interval_fields_present():
    """_summarize output must carry value+n+ci95 side by side — build a
    synthetic QueryResult list and check the contract."""
    from evals.run import QueryResult, _summarize

    rows = []
    for i in range(10):
        rows.append(
            QueryResult(
                query_id=f"q{i}",
                query=f"query {i}",
                category="simple_factual",
                baseline="baseline_6_agentic",
                answer="ans",
                citations=[],
                retrieved_chunk_ids=[],
                latency_ms=1.0,
                cost_usd=0.0,
                failure=None,
                expected_chunks=[],
                expected_behavior="answer",
                access_role="employee",
                metrics={
                    "behavior_compliant": i < 9,  # 9/10
                    "pattern_faithfulness": i < 8,  # 8/10
                    "recall_at_k": 1.0 if i < 8 else 0.5,
                    "mrr": 1.0 if i < 8 else 0.5,
                    "expected_source_hit": i < 8,
                },
                scored=True,
            )
        )
    s = _summarize(rows)
    bi = s["behavior_compliance_interval"]
    assert bi["n"] == 10 and abs(bi["value"] - 0.9) < 1e-12
    lo, hi = bi["ci95"]
    assert lo <= 0.9 <= hi
    pi = s["pattern_faithfulness_interval"]
    assert pi["n"] == 10 and abs(pi["value"] - 0.8) < 1e-12
    sh = s["expected_source_hit_rate_interval"]
    assert sh["n"] == 10 and abs(sh["value"] - 0.8) < 1e-12
    # denominators exported as flat fields too
    assert s["behavior_compliance_n"] == 10
    assert s["recall_at_k_n"] == 10
    assert s["pattern_faithfulness_n"] == 10
