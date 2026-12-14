# Phase 10a Post-Doc Research Round 7

Date: 2026-05-16
Status: mathematical derivation pass; no full-model or thesis-grade promotion.

## Why This Round Was Executed

After Rounds 5 and 6, the main blocker was no longer absence of page evidence. The main blocker was
missing coefficient-level derivation for the highest-value disputed equations. Round 7 therefore
used the rendered witnesses to derive local algebraic mappings rather than regenerating the final
LaTeX report.

## Work Completed

- Wrote `banking_coefficient_derivation_packet.md`.
- Wrote `household_growth_derivation_packet.md`.
- Derived C.71 from the rendered C.31 incentive-constraint FOC under explicit linearization and
  output-normalization assumptions.
- Derived C.76 from the old-banker law plus the balance sheet, showing how deposit substitution
  creates the spread/valuation coefficients in YAML line 66.
- Proved that the paper C.57 `h gamma` expression and YAML/C.52 `h/gamma` expression are not
  algebraically equivalent under the same variable definition unless `gamma = 1`.

## Local Promotions

| Object | Previous status | Round 7 status |
| --- | --- | --- |
| C.71 | primitive-compatible proof target | locally coefficient-derived under explicit assumptions |
| C.76 | term-class candidate | locally coefficient-derived up to timing/scale/global admission |
| C.55-C.56 | primitive-compatible | coefficient-level portfolio-cost route |
| C.57 | normalization fork | mathematically non-equivalent worlds unless `gamma = 1` or variables differ |

## Still Not Claimed

- No corrected BGS model.
- No globally admitted banking block.
- No globally admitted household block.
- No implementation-ready Dynare `.mod`.
- No TFP likelihood readiness.
- No final typo claim for C.57 without source confirmation or stronger independent review.

## Next Justified Work

1. Independent critic review of Round 7 derivations.
2. Equation-by-equation atlas update linking rendered witnesses, YAML lines, candidate `.mod`
   branches, and Round 7 derivation statuses.
3. If the critic accepts the local derivations, update the final LaTeX blocked dossier to include
   these promoted local propositions.
4. If the critic vetoes, revise the derivations or demote the promotions.
