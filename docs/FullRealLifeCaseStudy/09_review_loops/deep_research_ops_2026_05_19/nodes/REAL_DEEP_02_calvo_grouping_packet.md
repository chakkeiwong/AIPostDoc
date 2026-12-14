# REAL-DEEP-02 Packet: Calvo Price/Wage Grouping And Resource-Alias Boundary

Date: 2026-05-19
Primary node: `REAL-DEEP-01`
Child nodes: `CH-REAL-CALVO-PRICE-01`, `CH-REAL-CALVO-WAGE-01`,
`CH-REAL-RESOURCE-ALIAS-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation separates two kinds of real-side evidence:

1. certified local algebra for the C.67/C.68 price and wage Phillips-curve groupings;
2. blocked source-alias proof for the resource constraint because equality assumptions are not yet
   applied as substitutions by the proof backend.

The result is a stronger real-side chapter packet without overclaiming primitive Calvo derivations.

## Source Witnesses

- YAML C.67 price Phillips curve:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:41`.
- YAML C.68 wage Phillips curve:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:43`.
- YAML C.66 resource constraint:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:37`.
- Trial-2 real-side chapter package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/chapter_package_candidate.md`.
- Previous real-side packet in this run:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_01_investment_calvo_packet.md`.

## Proposition 1: C.67 Price Phillips-Curve Grouping Is Certified

### Statement

Let `B = betabar*gamma`. The C.67/YAML price Phillips curve grouping:

```text
Pi = (1/(1+B*i_p))*(B*Pi_lead + i_p*Pi_lag + kappa*mc)
```

is algebraically equivalent to the coefficient-expanded form:

```text
Pi =
  B/(1+B*i_p)*Pi_lead
  + i_p/(1+B*i_p)*Pi_lag
  + kappa/(1+B*i_p)*mc.
```

### MathDevMCP Evidence

MathDevMCP checked:

```text
(1/(1+B*i_p))*(B*Pi_lead + i_p*Pi_lag + kappa*mc)
= B/(1+B*i_p)*Pi_lead
  + i_p/(1+B*i_p)*Pi_lag
  + kappa/(1+B*i_p)*mc
```

under `1+B*i_p != 0`.

Backend: `sympy`.
Status: `equivalent`.
Reason: simplified lhs-rhs to zero.

### Status

`proved_local_grouping`. This does not prove the Calvo price-setting primitive or the BGS `kappa`
formula.

## Proposition 2: C.68 Wage Phillips-Curve Grouping Is Certified

### Statement

Let `B = betabar*gamma`. The C.68/YAML wage equation grouping:

```text
w =
  1/(1+B) w_lag
  + B/(1+B) w_lead
  + i_w/(1+B) Pi_lag
  - (1+B*i_w)/(1+B) Pi
  + B/(1+B) Pi_lead
  + kappa_w(wh-w)
```

is equivalent to the compact numerator form:

```text
w =
  [w_lag + B*w_lead + i_w*Pi_lag - (1+B*i_w)*Pi + B*Pi_lead]/(1+B)
  + kappa_w(wh-w).
```

### MathDevMCP Evidence

MathDevMCP checked the equality under `1+B != 0`.

Backend: `sympy`.
Status: `equivalent`.
Reason: simplified lhs-rhs to zero.

### Status

`proved_local_grouping`. This does not prove the wage Calvo primitive, the household wage-setting
problem, or the BGS `kappa_w` formula.

## Resource-Alias Boundary

The resource constraint comparison remains a different class of proof:

```text
YAML: y = C_Y*c + I_Y*i + g + rkky*cap
candidate source-share form:
y = Cshare*c + Ishare*i + Gshare*g_raw + MPK*K_Y*u.
```

This operation attempted to certify the mapping under assumptions:

```text
C_Y = Cshare,
I_Y = Ishare,
g = Gshare*g_raw,
rkky = MPK*K_Y,
cap = u.
```

MathDevMCP did not apply these equality assumptions as substitutions and returned an unverified
residual containing exactly the unapplied alias terms. This is recorded as a tool limitation under
`TOOL-ASSUMPTION-REWRITE-GAP-02`, not as a mathematical refutation of the resource mapping.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `REAL-C67-LOCAL-GROUPING` | admitted as certified local algebra. |
| `REAL-C68-LOCAL-GROUPING` | admitted as certified local algebra. |
| `REAL-C67-PRICE-CALVO-PRIMITIVE` | still blocked pending price-setting derivation or citation packet. |
| `REAL-C68-WAGE-CALVO-PRIMITIVE` | still blocked pending wage-setting derivation or citation packet. |
| `REAL-RESOURCE-STEADY-SHARE-ALIAS` | plausible but blocked by substitution/steady-share proof debt. |

## Chapter Readiness Delta

Real-side readiness improves from:

```text
structured_coefficient_frontier_with_capital_identity_certified_and_calvo_debt_explicit
```

to:

```text
structured_real_side_frontier_with_C67_C68_grouping_certified_and_primitive_calvo_debt_preserved
```

This gives the chapter two additional admitted algebraic subclaims while preserving the stricter
thesis requirement: coefficient grouping is not the same as derivation from Calvo primitives.
