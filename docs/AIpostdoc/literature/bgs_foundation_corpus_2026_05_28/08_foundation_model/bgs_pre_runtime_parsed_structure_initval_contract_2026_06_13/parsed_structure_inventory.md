# Parsed Structure Inventory

Date: 2026-06-13

Input parse artifact:

```text
../bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run/model/json/modfile.json
```

## Parsed Counts

| item | count |
| --- | ---: |
| endogenous variables | 75 |
| exogenous variables | 11 |
| deterministic exogenous variables | 0 |
| parameters | 124 |
| parsed model equations | 75 |
| parameter/assignment statements | 124 |
| model-local variables | 0 |

## Parsed Equation Families

| range | family | notes |
| --- | --- | --- |
| 1-4 | marginal cost, utilization, production components | duplicate left-hand-side variables appear by design as multiple equations, not assignments |
| 5-19 | sticky-price/sticky-wage household, firm, capital, resource, Phillips blocks | forward-looking terms in `i`, `c_r`, `Pi`, `w`, and returns |
| 20-34 | financial intermediary, government bond, QE market-clearing blocks | carries L64/L68 branch choices and CBL guard |
| 35-51 | flexible-price counterpart and output gap | source-led flex block for gap construction |
| 52-59 | excess-return and measurement helpers | measurement helpers only, not empirical data |
| 60-67 | shock processes | ARMA-style markup shocks include lagged exogenous innovations |
| 68-75 | QE/CBL/OBC/ZLB policy and measurement placeholders | guard-heavy block; not OBC/ZLB runtime validation |

## Lead/Lag Structure

The parsed model contains:

| shift type | examples | interpretation |
| --- | --- | --- |
| one-period lags | `k(-1)`, `i(-1)`, `c_r(-1)`, `q(-1)`, `rd(-1)`, `n(-1)`, `rn(-1)` | mechanical state/cadence evidence only |
| two-period lags | `eps_qe_b_GDP(-2)`, `eps_qe_k_GDP(-2)` | QE feedback block needs a runtime gate that handles second lags |
| one-period leads | `i(+1)`, `c_r(+1)`, `Pi(+1)`, `w(+1)`, `rk(+1)`, `rb(+1)`, `omeg(+1)` | dynamic/expectational structure; no determinacy claim |
| lagged exogenous shocks | `e_p(-1)`, `e_w(-1)` | parser accepts lagged exogenous terms; runtime gate must record this explicitly |

## Guard-Sensitive Parsed Rows

| row family | parsed rows | carry-forward status |
| --- | --- | --- |
| L64 branch | rows 25-29 | L64-A active planning branch only; L64-B and L64-C retained |
| L68 branch | row 30 | L68-A active planning branch only; L68-B retained |
| EQ8 branch | rows 19 and 49 | EQ8-A active planning branch only; EQ8-B retained |
| CBL guard | rows 24, 29, 70, 71 plus measurement comments in source `.mod` | CBL scaling not solved |
| OBC/ZLB guard | rows 72-75 | placeholder-only, not OBC/ZLB method validation |
| QE measurement guard | rows 68-75 plus measurement comments in source `.mod` | observable/data contract still missing |

## Structure Verdict

```text
PARSED_STRUCTURE_INVENTORY_COMPLETE_WITH_GUARDS
```

This inventory is sufficient to draft a first-runtime evidence contract. It is not evidence of
residual validity, steady-state validity, determinacy, simulation validity, or BGS correctness.
