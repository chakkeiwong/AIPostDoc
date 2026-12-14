# D75 Phase Result: Remaining Blocker Resolution After D74

Date: 2026-06-23

## Verdict

```text
D75_PHASE_CLOSE_REMAINING_BLOCKERS_CLASSIFIED_NOT_OVERALL_BGS_COMPLETION
D75_ACTIVE_LAMB_CBL_REMAINS_BOUNDARY_HESSIAN_BLOCKER
D75_FIXED_LOW_LAMB_CBL_FOUR_ACTIVE_SENSITIVITY_FINITE_PD_AND_MH40_MECHANICS_PASS
D75_NO_UNIQUE_FULL_54_PARAMETER_BGS_TRUTH_CLAIM
```

D75 did not produce a unique final fully active BGS model. It did produce a
material improvement over D74: a new package-local sensitivity family with
active `phi_y`, `LEV`, `pac`, and `theta`, while fixing `lamb_cbl` at the
paper-posterior proxy `0.149`. That sensitivity has a finite/PD 45-row
mode/covariance and a bounded MH40 mechanics pass.

## What Changed Since D74

D74 retained two matched finite-family candidates:

| family | active dimensions | fixed key dimensions |
| --- | --- | --- |
| D74-D63 | `phi_y`, `LEV` | `lamb_cbl=2`, `pac=1`, `theta=0.95` |
| D74-D64 | `pac`, `theta` | `phi_y`, `LEV`, `lamb_cbl=2` |

D75 adds a third sensitivity family:

| family | active dimensions | fixed key dimension | status |
| --- | --- | --- | --- |
| D75-D | `phi_y`, `LEV`, `pac`, `theta` | `lamb_cbl=0.149` | finite/PD mode and MH40 mechanics pass |

This is not active `lamb_cbl` estimation. It is a fixed-low/posterior-mean
`lamb_cbl` sensitivity motivated by the paper posterior extract and by repeated
active-`lamb_cbl` boundary failures.

## Runtime Evidence

| variant | purpose | result |
| --- | --- | --- |
| `d75a_calibrated_h_lcbl_active` | D74 calibrated-H active `lamb_cbl` retest | failed: `lamb_cbl=1.002e-6`, `hh=1849/1936`, nonfinite full `lamb_cbl` row/column |
| `d75b_d63_lcbl_fixed0149` | D63 active `phi_y`/`LEV`, fixed `lamb_cbl=0.149` | finite/PD: 43 parameters, `hh=1849/1849`, Cholesky pass, `fval=1242.809374609032` |
| `d75c_d64_lcbl_fixed0149` | D64 active `pac`/`theta`, fixed `lamb_cbl=0.149` | finite/PD: 43 parameters, `hh=1849/1849`, Cholesky pass, `fval=1073.5261730536001` |
| `d75d_joint` | active `phi_y`/`LEV`/`pac`/`theta`, fixed `lamb_cbl=0.149` | finite/PD: 45 parameters, `hh=2025/2025`, Cholesky pass, `fval=1052.2718610901754` |
| `d75d_mh40` | bounded mechanics from `d75d_joint` mode | pass mechanics: `x2=1800/1800` finite, `logpo2=40/40` finite |

The original long-name D75-D `.mod` was rejected by Dynare's filename-length
guard. The short-name copy `d75d_joint.mod` is a packaging repair of the same
model content and produced the finite/PD result.

## Current Best D75 Code Artifacts

| role | path |
| --- | --- |
| D75 four-active sensitivity `.mod` | `local_inputs/d75d_joint.mod` |
| D75 four-active sensitivity mode | `local_inputs/d75d_joint/Output/d75d_joint_mode.mat` |
| D75 mode copy for mechanics | `local_inputs/d75d_joint_mode.mat` |
| D75 MH40 mechanics `.mod` | `local_inputs/d75d_mh40.mod` |
| D75 MH40 chain | `local_inputs/d75d_mh40/metropolis/d75d_mh40_mh1_blck1.mat` |
| D75 active-`lamb_cbl` failed diagnostic `.mod` | `local_inputs/d75a_calibrated_h_lcbl_active.mod` |

## Key Parameter Values In The D75-D Mode

| parameter | mode value |
| --- | ---: |
| `phi_y` | `0.006968178173500131` |
| `LEV` | `3.0837477684048733` |
| `pac` | `0.017846651571437697` |
| `theta` | `0.8151628959949924` |
| fixed `lamb_cbl` | `0.149` |

## Remaining Blockers

| blocker | D75 status | next legitimate action |
| --- | --- | --- |
| active `lamb_cbl` | still blocked: calibrated-H retest collapsed to lower support and localized full Hessian row/column to `lamb_cbl` | treat active `lamb_cbl` as boundary/identification blocker unless a new source/code parameterization or measurement equation is derived |
| full 54-row surface | narrowed but not closed: D75-D is 45 active parameters, not the full pydsge 54-row surface | map the remaining nine fixed/deferred rows and decide which can be source-fixed, sensitivity-fixed, or require a new node |
| posterior convergence | not established: MH40 is mechanics only | requires separate posterior/convergence protocol, likely starting from D75-D if accepted |
| shock/counterfactual replication | still unauthorized and unsupported by posterior evidence | remains blocked until posterior/alignment gates pass and target figures are defined |
| unique final BGS truth | not supported | present D63/D64/D75-D as candidate/sensitivity families, not truth |

## Final-Code Gate Status

| gate item | D75 status |
| --- | --- |
| runnable package-local Dynare code | PASS_WITH_LIMITS for `d75d_joint.mod` and `d75d_mh40.mod` |
| finite/PD mode/covariance | PASS_WITH_LIMITS for fixed-low `lamb_cbl` D75-D sensitivity |
| bounded mechanics diagnostic | PASS_WITH_LIMITS: MH40 finite chain/log posterior |
| parameter/observable/data mapping | PARTIAL: inherited from D74, but D75-D 45-row active set needs a refreshed pydsge/Dynare mapping |
| exact remaining nonclaims | PASS |

## Nonclaims

```text
No active lamb_cbl estimation is repaired.
No full 54-parameter BGS posterior surface is established.
No posterior validity or convergence is claimed.
No shock extraction or counterfactual readiness is established.
No pydsge-Dynare equivalence is established for D75-D.
No unique final BGS truth or QE/CBL headline replication is claimed.
D75 is a phase close only, not overall project completion.
```

