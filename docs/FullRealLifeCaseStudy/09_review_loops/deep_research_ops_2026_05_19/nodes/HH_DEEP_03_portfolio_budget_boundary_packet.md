# HH-DEEP-03 Packet: Portfolio FOC Mapping And Budget-Derivation Boundary

Date: 2026-05-19
Primary node: `HH-DEEP-01`
Child nodes: `CH-HH-PORTFOLIO-FOC-01`, `CH-HH-BUDGET-FOC-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation sharpens the household portfolio and budget-constraint boundary. It records why
C.55-C.56 can be treated as locally mapped portfolio conditions, while the full household chapter
still cannot be admitted as a primitive derivation.

The operation also produces a concrete proof-tool diagnostic: MathDevMCP again did not apply
equality assumptions as rewrite substitutions for the portfolio residuals. That reinforces the
assumption-rewrite tool requirement without changing the economic conclusion.

## Source Witnesses

- YAML household portfolio equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:34-35`.
- Trial-2 household proof obligation ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/proof_obligation_ledger.md`.
- Trial-2 household notation dictionary:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/notation_timing_dictionary.md`.

## Local Portfolio Conditions

YAML lines 34-35 give:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd),
pac*BH*bh = (RB/R)*(rb(+1)-rd).
```

The local portfolio-cost interpretation is:

```text
Phi_K(kh) = (pac/2) KH kh^2,
Phi_B(bh) = (pac/2) BH bh^2.
```

The marginal portfolio wedges are:

```text
dPhi_K/dkh = pac*KH*kh,
dPhi_B/dbh = pac*BH*bh.
```

Thus the local first-order conditions equate marginal portfolio costs to scaled excess returns on
capital and long bonds over deposits.

## Proof-Tool Diagnostic

MathDevMCP was asked to certify:

```text
(RK/R)*(rk_lead-rd) - pac*KH*kh = 0
```

under:

```text
pac*KH*kh = (RK/R)*(rk_lead-rd).
```

It returned `unverified` with the residual:

```text
(-KH*R*kh*pac - RK*(rd - rk_lead))/R.
```

The same happened for the bond equation:

```text
(RB/R)*(rb_lead-rd) - pac*BH*bh = 0
```

under:

```text
pac*BH*bh = (RB/R)*(rb_lead-rd).
```

This is another equality-assumption rewrite failure. It is not evidence against the mapped FOC,
because the assumptions are exactly the equations to be checked.

## Boundary: Why The Full Household Chapter Remains Blocked

The portfolio FOC mapping does not reconstruct:

1. the full household budget constraint;
2. the Lagrange multiplier normalization;
3. the discounting/SDF route from the household problem;
4. the RANK/H2M split and aggregation;
5. the exact connection between portfolio costs and the compact paper household block.

Therefore the portfolio conditions are admitted only as local mapped FOC candidates.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `HH-PORTFOLIO-COST-MAPPED` | strengthened as local candidate derivation. |
| `HH-C55-C56-NO-YAML-COUNTERPART` | rejected under YAML lines 34-35. |
| `HH-FULL-BUDGET-FOC` | remains blocked pending primitive budget/multiplier derivation. |
| `HH-PROOF-BACKEND-ASSUMPTION-REWRITE` | strengthened as tool-design child. |

## Chapter Readiness Delta

Household readiness improves from:

```text
structured_chapter_frontier_with_habit_normalization_and_C52_euler_recursion_proved_locally
```

to:

```text
structured_household_frontier_with_C52_and_portfolio_local_FOC_subclaims_admitted
```

This is still not a full household chapter. It is a sharper partial package with explicit local
portfolio FOC admission and an explicit primitive-budget boundary.
