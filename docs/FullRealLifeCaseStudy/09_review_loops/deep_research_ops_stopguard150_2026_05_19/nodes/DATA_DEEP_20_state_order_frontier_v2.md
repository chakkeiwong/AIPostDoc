# DATA-DEEP-20 Packet: State-Order Frontier V2

Date: 2026-05-19
Operation id: `OP-126`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-STATE-ORDER-FRONTIER-V2-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation updates the state-order frontier after the QE/OBC badge bridge. It does not create a
production observation matrix. It narrows the next state-space requirement by separating static
observable rows, lag-helper rows, lead/expectation rows, and policy-regime dependent rows.

## Row-Class Frontier

| Observable | Row class | Current evidence | State-order blocker |
| --- | --- | --- | --- |
| `Lab` | direct current object plus constant | YAML `mean_l + l` | solved role for `l` |
| `Infl` | direct current object plus constant | YAML `mean_Pi + Pi` | solved role for `Pi` |
| `FFR` | direct policy object plus nonlinear steady constant | YAML nominal steady object plus `r` | source constant trace and solved role for `r` |
| `GDP` | lag-helper growth | `dy = y-y(-1)` | solved current/lag role for `y` or pre-solved `dy` |
| `Cons` | lag-helper growth | `dc = c-c(-1)` | solved current/lag role for `c` or pre-solved `dc` |
| `Inv` | lag-helper growth | `di = i-i(-1)` | solved current/lag role for `i` or pre-solved `di` |
| `Wage` | lag-helper growth | `dw = w-w(-1)` | solved current/lag role for `w` or pre-solved `dw` |
| `GZSpread` | lead/expectation helper | `excessreturnkb = rk(+1)-rb(+1)` | solved expected-return convention |
| `CB_Bonds_10Y` | QE policy/measurement row | `eps_qe_b_GDP` | state order plus baseline/nonzero QE world label |
| `CB_Loans` | QE policy/measurement row | `eps_qe_k_GDP` | state order plus baseline/nonzero QE world label |
| `CBL` | CBL liquidity row | `cbl` | CBL scale, state role, and source normalization |

## Promotion Boundary

| Claim | Status |
| --- | --- |
| rows with direct variables can become matrix rows without solved state manifest | `rejected` |
| row-class frontier can guide a future observation-matrix builder | `admitted` |
| GZ spread can be treated as current-state only | `rejected` |
| QE rows can be production rows independent of OBC world | `rejected` |

## Required Next Contract

A solved-state manifest must expose:

```text
state_name,
state_index,
timing_class,
helper_status,
lead_expectation_policy,
constant_policy,
obc_world_label,
claim_limit
```

## Chapter Readiness Delta

Data readiness improves to:

```text
state_order_frontier_v2_row_classes_materialized_likelihood_still_blocked
```

This gives the data chapter an executable frontier rather than a generic state-order complaint.
