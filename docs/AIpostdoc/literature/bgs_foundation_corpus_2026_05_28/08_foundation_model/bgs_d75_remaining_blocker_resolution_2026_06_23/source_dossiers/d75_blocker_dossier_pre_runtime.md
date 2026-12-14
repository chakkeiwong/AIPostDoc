# D75 Blocker Dossier Before Runtime

Date: 2026-06-23

## D74 Endpoint

D74 produced two runnable matched finite-family Dynare candidates:

| family | artifact |
| --- | --- |
| D63 active `phi_y`/`LEV` | `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d63_matched_finite_family.mod` |
| D64 active `pac`/`theta` | `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d64_matched_finite_family.mod` |

Both use calibrated observable measurement covariance matching the pydsge QE
`filter.R`, preserve a 43-row estimated dimension, and run bounded no-MCMC
Dynare objective checks.

## Remaining Blockers Entering D75

| blocker | prior evidence | D75 action |
| --- | --- | --- |
| active `lamb_cbl` | D64 low-support active probe collapsed to near zero with full nonfinite Hessian row/column; D65 paper/source audit supports zero-effect boundary interpretation | one calibrated-H retest is legitimate because D73/D74 changed measurement covariance after D64 |
| full 54-row surface | D58 staged restorations failed across `phi_y`, `LEV`, `rho_g`, `theta`, `lamb_cbl`, and `pac` | dossier only unless active-`lamb_cbl` or coupling evidence changes |
| posterior convergence | D74 used no-MCMC objective checks only | authorization-boundary blocker |
| shock/counterfactual replication | not authorized and unsupported by posterior evidence | authorization-boundary blocker |
| unique final BGS truth | source ambiguity and multiple finite families remain | nonclaim unless final gates pass |

## Skeptical Runtime Justification

The D75 active-`lamb_cbl` retest is not a blind rerun of D64. The new premise is
that D73/D74 changed the observable measurement covariance contract, including
CBL-family observables. If this still fails, D75 should strengthen the
`lamb_cbl` blocker rather than keep searching locally.

