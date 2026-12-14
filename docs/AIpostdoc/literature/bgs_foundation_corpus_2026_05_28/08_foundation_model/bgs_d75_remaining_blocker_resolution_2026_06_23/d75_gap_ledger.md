# BGS D75 Gap Ledger

Date: 2026-06-23

## Closed Or Narrowed

| gap | status | evidence |
| --- | --- | --- |
| post-D74 active `lamb_cbl` retest | closed as failed repair | `run/d75a_calibrated_h_lcbl_active_summary.tsv`; `lamb_cbl=1.002e-6`, `hh=1849/1936`, full `lamb_cbl` Hessian row/column |
| fixed-low `lamb_cbl` sensitivity for D63 | closed as finite/PD sensitivity | `d75b_d63_lcbl_fixed0149`: `hh=1849/1849`, Cholesky pass |
| fixed-low `lamb_cbl` sensitivity for D64 | closed as finite/PD sensitivity | `d75c_d64_lcbl_fixed0149`: `hh=1849/1849`, Cholesky pass |
| joint active `phi_y`/`LEV`/`pac`/`theta` with fixed low `lamb_cbl` | narrowed materially | `d75d_joint`: 45 parameters, `hh=2025/2025`, Cholesky pass, `fval=1052.2718610901754` |
| D75-D mechanics check | closed as mechanics pass | `d75d_mh40`: `x2=1800/1800`, `logpo2=40/40` |

## Still Blocked Or Unauthorized

| gap | D75 status |
| --- | --- |
| active `lamb_cbl` | source-backed boundary/Hessian blocker strengthened by calibrated-H retest |
| fully active 54-row BGS surface | not closed; D75-D has 45 active parameters |
| D75-D pydsge/Dynare mapping/equivalence | not refreshed; inherited D74 mapping is insufficient for the new 45-row active set |
| posterior validity/convergence | not established; MH40 is mechanics-only |
| shock extraction/counterfactual replication | not authorized |
| unique final BGS truth | not supported |

## Recommended Next Decision

The next best technical step is to treat D75-D as the new best finite-family
sensitivity candidate and run a D76 mapping/accounting package:

```text
D76_D75D_PARAMETER_MAPPING_AND_OBJECTIVE_ACCOUNTING
```

D76 should compare D75-D against D74-D63/D74-D64, document its 45 active rows
versus the pydsge 54 prior rows, and decide whether D75-D should replace,
supplement, or merely sensitivity-check the D74 finite-family endpoint.

