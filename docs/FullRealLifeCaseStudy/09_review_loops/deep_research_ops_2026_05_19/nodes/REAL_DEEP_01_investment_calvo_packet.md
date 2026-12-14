# REAL-DEEP-01 Proof Packet: Investment And Calvo Coefficient Frontier

Date: 2026-05-19
Primary node: `REAL-DEEP-01`
Child nodes: `CH-REAL-INVESTMENT-FOC-01`, `CH-REAL-CALVO-PRICE-01`,
`CH-REAL-CALVO-WAGE-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This packet strengthens the real-side chapter by certifying the easy local identities and sharply
separating them from still-missing primitive coefficient derivations.

## Source Witnesses

- YAML real-side equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:20-45`.
- YAML flexible-side equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:80-107`.
- YAML calibration formulas:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:174-185`.
- Trial-2 real-side chapter package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/chapter_package_candidate.md`.

## Proposition 1: Investment Equation Grouping Is Algebraically Transparent

Let `B = betabar*gamma` and `S = phiss`. The YAML investment equation grouping is:

```text
i = (1/(1+B))*(i_lag + B*i_lead + q/(gamma^2*S)) + eps_i.
```

The coefficient form is therefore:

```text
i = i_lag/(1+B) + B*i_lead/(1+B) + q/((1+B)*gamma^2*S) + eps_i.
```

MathDevMCP could not encode the fraction identity with nonzero-denominator assumptions in this run
because of an assumption-handling backend issue. The algebra is elementary, but the proof status is
recorded as:

```text
hand_derivation_with_tool_encoding_gap
```

not backend-certified.

## Proposition 2: Normalized Capital Share Identity Is Certified

The YAML calibration sets:

```text
k_1 = 1 - (1-delta)/gamma.
```

MathDevMCP certified:

```text
1-(1-delta)/gamma = (gamma-1+delta)/gamma.
```

Status: `equivalent`; backend: `sympy`.

This supports the local normalized capital accumulation coefficient. It does not by itself prove
the investment-shock coefficient `(1+betabar*gamma)*k_1*gamma^2*phiss`.

## Proposition 3: Price And Wage Calvo Coefficients Are Still Citation/Derivation Debt

The YAML calibration uses:

```text
kappa   = ((1-zeta_p)*(1-betabar*gamma*zeta_p)/zeta_p)/((lamb_p-1)*epsilon+1)
kappa_w = (1-zeta_w)*(1-betabar*gamma*zeta_w)/((1+betabar*gamma)*zeta_w)
          *(1/((lamb_w-1)*epsilon+1))
```

The YAML dynamic equations use:

```text
Pi = [betabar*gamma*Pi(+1) + i_p*Pi(-1) + kappa*mc]/(1+betabar*gamma*i_p) + eps_p
w  = wage-indexed lead/lag inflation expression + kappa_w*(wh-w) + eps_w
```

These are recognizable Calvo/New-Keynesian coefficient forms. However, a thesis-grade chapter still
needs either:

1. a derivation from price and wage setting primitives in BGS notation; or
2. an explicit literature citation plus a mapping table showing why the BGS coefficients match the
   cited template.

Until that exists, the Calvo subclaims remain:

```text
standard_template_candidate
```

not `proved_under_primitives`.

## Hypothesis-World Consequences

| World | Update |
| --- | --- |
| `REAL-INVESTMENT-GROUPING` | hand-derived grouping strengthened; backend proof blocked by assumption encoding. |
| `REAL-CAPITAL-K1` | certified local identity. |
| `REAL-INVESTMENT-PRIMITIVE-FOC` | remains blocked pending adjustment-cost primitive derivation. |
| `REAL-CALVO-PRICE-STANDARD` | survives as standard-template candidate, not admitted proof. |
| `REAL-CALVO-WAGE-STANDARD` | survives as standard-template candidate, not admitted proof. |

## Chapter Readiness Delta

Real-side readiness improves from:

```text
structured_coefficient_frontier_with_child_proof_nodes
```

to:

```text
structured_coefficient_frontier_with_capital_identity_certified_and_calvo_debt_explicit
```

The chapter remains blocked from acceptance because investment primitive coefficients and Calvo
price/wage coefficient derivations are not complete.

