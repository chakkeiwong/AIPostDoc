# REAL-DEEP-16 Packet: Investment-Shock Coefficient Boundary

Date: 2026-05-19
Operation id: `OP-079`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-INVESTMENT-SHOCK-COEFFICIENT-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation sharpens the remaining blocker in the capital accumulation law: the investment-shock
coefficient. Earlier packets certified `k_1` identities and the q-loading in the investment Euler.
This packet derives a simplified expression for the YAML shock coefficient after substituting the
source definition of `k_1`.

It does not prove the shock coefficient from the nonlinear investment-adjustment-cost primitive.
It narrows the algebraic form that the primitive derivation must explain.

## Source Witnesses

- Paper C.59:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2268-2272`.
- YAML capital accumulation and `k_1`:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:45,174`.
- Capital share identity refinement:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_12_capital_share_identity_refinement.md`.

## Algebraic Boundary

YAML shock coefficient:

```text
(1 + bg) * k_1 * gamma^2 * S
```

with:

```text
k_1 = 1 - (1-delta)/gamma.
```

MathDevMCP certified the substituted simplification:

```text
(1+bg)*(1-(1-delta)/g)*g*g*S
= (1+bg)*(g-1+delta)*g*S.
```

Backend: `sympy`.
Status: `equivalent`.

## Interpretation

The primitive derivation must explain why the investment shock enters with:

```text
(1 + betabar*gamma) * (gamma - 1 + delta) * gamma * phiss.
```

after using the trend-normalized replacement share. That is a sharper target than the earlier
unexpanded coefficient.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| capital-shock coefficient has no algebraic target | `rejected` |
| substituted shock coefficient form | `proved_algebraically` |
| nonlinear adjustment-cost shock derivation | `blocked` |
| investment FOC fully derived | `blocked` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
investment_shock_coefficient_simplified_target_proved_primitive_derivation_blocked
```

The chapter can now state the exact coefficient target that remains to be derived from primitives.
