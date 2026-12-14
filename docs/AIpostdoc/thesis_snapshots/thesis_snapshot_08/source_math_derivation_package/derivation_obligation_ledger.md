# Snapshot 08 Derivation Obligation Ledger

Date: 2026-06-05

This ledger turns the source equation sequence into obligations. It is intentionally stricter than
the existing source Q&A table: a row can pass only when a first-year math/no-economics reader can
find the derivation or an explicit non-claim inside the chapter.

| obligation_id | source row | first-year derivation obligation | status | chapter action |
| --- | --- | --- | --- | --- |
| DOB-001 | SMCP-001 | Derive household FOCs from budget constraint and utility, including habit marginal utility convention. | answered_in_chapter | prior patch expanded household Lagrangian and habit marginal utility. |
| DOB-002 | SMCP-004 | Explain why banker value uses `(1-sigma)sigma^{i-1}` and terminal net worth. | patched_in_this_round | add survival/exit arithmetic under banker value. |
| DOB-003 | SMCP-005 | Show how the bank value can be written with marginal values `nu^k`, `nu^b`, and `eta`. | patched_in_this_round | add source-math dynamic value decomposition. |
| DOB-004 | SMCP-005 | Derive the spread FOC denominator `1+lambda_t` from the constrained objective. | answered_in_chapter | existing bank spread FOC fill-in covers this. |
| DOB-005 | SMCP-006 | Derive adjusted leverage from incentive constraint plus value decomposition. | answered_in_chapter | existing adjusted leverage fill-in covers this. |
| DOB-006 | SMCP-006 | Explain `Omega_{t+1}` as survival/exit marginal value of net worth. | patched_in_this_round | add explicit survival probability and derivative calculation. |
| DOB-007 | SMCP-007 | Derive aggregate net worth from individual balance-sheet returns, leverage ratios, surviving bankers, and entrants. | patched_in_this_round | add aggregate net-worth fill-in below eq. (18). |
| DOB-008 | SMCP-008 | Derive purchase-effect inequality by substituting market identities into bank capacity. | answered_in_chapter | existing substitution fill-in covers this. |
| DOB-009 | SMCP-010 | Derive household direct-holding FOCs from convex transaction costs. | answered_in_chapter | existing security-demand FOC fill-in covers this. |
| DOB-010 | SMCP-012 | Explain why the consol price is a discounted stream and why the constant yield equation is equivalent. | patched_in_this_round | add finite-horizon-to-consol pricing derivation. |
| DOB-011 | SMCP-015 | Derive CES demand from cost minimization/expenditure minimization. | patched_in_this_round | add CES demand derivation before Calvo FOC. |
| DOB-012 | SMCP-015 | Explain the Calvo reset-price FOC and the price-index law. | patched_in_this_round | expand existing Calvo paragraph. |
| DOB-013 | SMCP-017 | Explain why the resource constraint includes intermediation costs and how labor-market clearing combines household and firm FOCs. | answered_in_chapter | existing closure table covers first pass. |
| DOB-014 | SMCP-018 | Derive steady state/log-linearization and finite-ten-year yield approximation if the chapter later claims simulation readiness. | not_displayed_in_chapter | no simulation-readiness claim allowed from this Chapter 1 draft. |
| DOB-015 | SMCP-019 | Derive BGS-specific liquidity, lower-bound, observables, and estimation equations. | not_yet_answerable_in_chapter | Chapter 2 handoff states this as open frontier; no BGS derivation-complete claim. |

## Blocking Labels

```text
BLOCK_SELF_CONTAINED_FOR_ALL_DERIVATIONS
NOT_BLOCKED_FOR_GK2013_MECHANISM_REPAIR_ROUND
BGS_EXTENSION_DERIVATIONS_NOT_YET_ANSWERABLE_IN_CHAPTER
```
