# Derivation Obligation Ledger

Date: 2026-07-13

Status: `TABLE2_AND_COMPOSITE_STATIC_OBLIGATIONS_CLOSED_RUNTIME_OBLIGATIONS_OPEN`

| derivation_obligation_id | Source equation IDs | Obligation | Artifact or check | Status | Boundary |
| --- | --- | --- | --- | --- | --- |
| `BP-DO-001` | `BP-EQ-2.14`, `BP-EQ-2.20` | state signed Calvo and Rotemberg slopes under EHL | independent Python `calvo_slope` and `rotemberg_slope` | closed | first order only |
| `BP-DO-002` | `BP-EQ-2.21` | derive wage-share branches with and without fixed costs | `adjustment_cost_share`; ratio test | closed | follows paper eq. (2.21) branch |
| `BP-DO-003` | `BP-EQ-2.22`, `BP-EQ-2.23` | solve slope equality for EHL `phi_w` | `implied_rotemberg_parameter`; identity test | closed | analytical mapping only |
| `BP-DO-004` | `BP-EQ-3.5`, `BP-EQ-3.7` | remove EHL insurance factor for SGU | EHL/SGU ratio and SGU invariance tests | closed | analytical mapping only |
| `BP-DO-005` | Table 2 | reproduce every printed cell under declared branches | 28-row CSV and focused test | closed | two-decimal printed precision |
| `BP-DO-006` | Table 2 note/prose | classify `alpha=0.3` versus `1/3` | explicit two-branch diagnostic | closed with inconsistency | no author-intent verdict |
| `BP-DO-007` | `GALI6-EQ-18`, `GALI6-EQ-20`, `GALI6-EQ-36` | derive cross-weight wage-gap cancellation | definition audit and coefficient test | closed | linear Gali system |
| `BP-DO-008` | `BP-CORR-EQ-5.6` | compute same-slope wage-gap coefficient | result equals `lambda_p-lambda_w` | closed | does not prove source error |
| `BP-DO-009` | both composite definitions | map gross target expressions to current/pre-fix code | active-code string parser and source hashes | closed | static alignment only |
| `BP-DO-010` | welfare code `lambda_w` | derive hard-coded wage slope from declared calibration | absolute difference `4.54e-16` | closed | source calibration assumed |
| `BP-DO-011` | supplement Appendix D | audit conditional/unconditional welfare initial conditions and transformations | future runtime/result note | open | blocks welfare-validity claim |
| `BP-DO-012` | Table 4 | reproduce both target definitions across four wage blocks and two policy regimes | future 16-case runtime | open Tier C | retrieved-code execution required |
| `BP-DO-013` | price/wage targets | prove non-composite outputs invariant to target-definition variant | future invariant controls | open Tier C | attribution veto |
| `BP-DO-014` | published article eq. (5.6) | directly inspect original article equation | valid article PDF or stable full-text record | blocked by public access route | corrigendum report retained; no paywall workaround |

The open runtime obligations do not weaken the accepted Table 2 result. They
block Table 4 reproduction, welfare validity, and a final verdict on the
composite-definition conflict.

