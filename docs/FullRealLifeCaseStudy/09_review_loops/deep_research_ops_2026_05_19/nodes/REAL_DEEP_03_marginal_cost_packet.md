# REAL-DEEP-03 Packet: Marginal-Cost Algebra And Cost-Minimization Boundary

Date: 2026-05-19
Primary node: `REAL-DEEP-01`
Child nodes: `CH-REAL-MARGINAL-COST-01`, `CH-REAL-COST-MINIMIZATION-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation strengthens the real-side packet around YAML C.60/C.65. It certifies a local
algebraic form of the marginal-cost equation and separates that from the still-missing
cost-minimization derivation.

## Source Witnesses

- YAML marginal cost and production block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:37-39`.
- Trial-2 real-side proof ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/proof_obligation_ledger.md`.
- Trial-2 real-side hypothesis tree:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/hypothesis_world_tree.md`.

## Local Algebra

YAML uses:

```text
mc = w - z + alpha*(l-keff).
```

This can be rewritten as:

```text
mc = w - (z + alpha*keff - alpha*l).
```

MathDevMCP certified:

```text
(w - z + alpha*(l-keff)) - (w - (z + alpha*keff - alpha*l)) = 0.
```

Backend: `sympy`.
Status: `equivalent`.

## Economic Interpretation

The certified algebra makes the real-side interpretation clearer: marginal cost rises with the real
wage and falls with technology/effective-capital productivity terms. This is consistent with the
standard Cobb-Douglas cost-minimization intuition.

However, the operation does not prove the complete cost-minimization FOC system. A full primitive
derivation would still need:

```text
firm cost minimization,
labor and effective-capital FOCs,
markup/fixed-cost normalization,
mapping of Phi_p,
steady-state marginal product formulas,
and the exact relation between mc, mpk, w, z, l, and keff.
```

## Rejected Shortcut

The claim:

```text
algebraic source alignment of mc implies full firm-side primitive derivation
```

is rejected. Local algebra supports the chapter, but it does not replace primitive cost
minimization.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `REAL-MC-YAML-LOCAL-ALGEBRA` | admitted as certified local algebra. |
| `REAL-MC-STANDARD-COST-INTUITION` | survives as dominant candidate interpretation. |
| `REAL-COST-MINIMIZATION-FULL-PRIMITIVE` | remains blocked pending FOC derivation. |
| `REAL-SOURCE-PARITY-IMPLIES-PRIMITIVES` | rejected. |

## Chapter Readiness Delta

Real-side readiness improves from:

```text
structured_real_side_frontier_with_C67_C68_grouping_certified_and_primitive_calvo_debt_preserved
```

to:

```text
structured_real_side_frontier_with_marginal_cost_algebra_admitted_and_cost_minimization_debt_explicit
```

The real-side chapter remains partial, but it now has another certified local proposition tied to
firm-side interpretation.
