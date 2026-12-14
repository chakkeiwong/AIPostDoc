# REAL-DEEP-13 Packet: Effective Capital And Marginal-Cost Mapping

Date: 2026-05-19
Operation id: `OP-076`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-EFFECTIVE-CAPITAL-MC-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation deepens the real-side chapter by tying the paper's marginal-cost equation C.60 to the
YAML effective-capital convention. Earlier real-side operations proved Calvo coefficients and capital
share identities; this packet addresses the production/marginal-cost primitive layer.

It does not derive the full firm cost-minimization problem. It proves the local substitution that
connects paper `k_t` in C.60 to YAML `keff = k(-1)+cap`.

## Source Witnesses

- Paper C.60 and C.63:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2268-2280`.
- YAML real-side block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:14-21`.
- Prior Calvo primitive boundary:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_11_calvo_primitive_boundary_packet.md`.

## Local Mapping

Paper C.60:

```text
mc_t = w_t - z_t + alpha(l_t - k_t).
```

Paper C.63 and YAML effective-capital convention:

```text
keff_t = k_{t-1} + cap_t.
```

YAML line:

```text
mc = w - z + alpha*(l-keff).
```

MathDevMCP certified the algebraic expansion:

```text
w - z + alpha*(l - (k_lag + cap))
= w - z + alpha*(l - k_lag - cap).
```

This is the local object represented by the YAML `keff` convention when `keff = k_lag + cap`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| YAML marginal cost uses an arbitrary capital object | `rejected` |
| `keff = k(-1)+cap` bridges C.60 and C.63 locally | `admitted_with_source_mapping` |
| full cost-minimization derivation | `blocked_pending_primitive_derivation` |
| Calvo marginal-cost driver mapping | `strengthened` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
effective_capital_marginal_cost_mapping_admitted_cost_minimization_still_blocked
```

The real-side chapter can now state why the Calvo marginal-cost driver uses `keff`, while preserving
the deeper firm-side derivation as a child node.
