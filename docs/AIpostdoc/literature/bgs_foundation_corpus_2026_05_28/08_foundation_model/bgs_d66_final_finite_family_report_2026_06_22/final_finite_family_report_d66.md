# D66 Final Finite-Family BGS Report

Date: 2026-06-22

## Executive Verdict

```text
FINAL_FINITE_FAMILY_CODE_PACKAGE_WITH_LIMITS
NOT_FINAL_FULLY_ESTIMATED_BGS_MODEL
ACTIVE_LAMB_CBL_BOUNDARY_IDENTIFICATION_BLOCKER_REMAINS
```

The D61-D66 debugging run has produced a usable package-local BGS code package
in the form of two finite/mechanics-passing Dynare candidate families. It has
not produced a unique fully estimated BGS model, a posterior-valid
replication, or a pydsge-Dynare equivalence certificate.

The most honest current endpoint is a final finite-family report:

1. D63 is the current runnable family for active `phi_y` and active `LEV`.
2. D64 is the current runnable family for active `pac` and active `theta`.
3. Active `lamb_cbl` remains blocked by source-backed boundary/identification
   evidence and should not be rerun blindly.

## Current Best Code Artifacts

| family | code | what it estimates | what it fixes |
| --- | --- | --- | --- |
| D63 | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod` | `phi_y`, `LEV` | `lamb_cbl=2`, `pac=1`, `theta=0.95`, `zeta_w=0.7`, `rho_i=0.5`, `rho_w=0.7`, `rho_z=0.7` |
| D64 | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod` | `pac`, `theta` | `phi_y`, `LEV`, `lamb_cbl=2`, `zeta_w=0.7`, `rho_i=0.5`, `rho_w=0.7`, `rho_z=0.7` |

Both are package-local variants. Neither edits the source YAML/data/model.

## Evidence Summary

| evidence | D63 | D64 |
| --- | --- | --- |
| parser | pass | pass |
| Dynare mechanics runtime | pass | pass |
| finite/PD mode/covariance | pass | pass |
| bounded mechanics | `x2 1720/1720`, `logpo2 40/40` finite | `x2 1720/1720`, `logpo2 40/40` finite |
| code readiness | runnable candidate family | runnable candidate family |
| posterior validity | not established | not established |
| pydsge-Dynare equivalence | not established | not established |

The mechanics evidence means Dynare can run bounded short-MH mechanics from
these candidate surfaces and write finite artifacts. It does not mean the
draws are a posterior sample or that the BGS empirical claims are replicated.

## What Was Actually Repaired

| issue | repair status |
| --- | --- |
| active `phi_y` | repaired in D61-D63 under source-supported persistence/stickiness restrictions |
| active `LEV` | repaired in D62-D63 after source wage/stickiness support |
| active `pac` | repaired in D64 when `LEV` is fixed |
| active `theta` | repaired in D64 when `phi_y` is fixed and support is kept away from banker-admissibility failure |
| active `lamb_cbl` | not repaired; classified in D65 as boundary/identification blocker |

The debugging frontier is no longer "nothing works." The frontier is a small
set of joint-identification conflicts and one hard CBL effect-scale blocker.

## Why Active `lamb_cbl` Is Still Blocked

The BGS source text and YAML make `lambda_CBL` economically meaningful: it
relaxes the bank incentive constraint through emergency liquidity injections.
But the same source text says `lambda_CBL=0` means no liquidity effect, and
Table 2 reports a posterior near zero.

D64 tested the obvious support repair by lowering the active `lamb_cbl` support
below the old artificial bound. The mode moved to about `1e-6`, and the Hessian
failed with a full nonfinite `lamb_cbl` row/column. D65 therefore classified
active `lamb_cbl` as a source-backed boundary/identification blocker.

This does not prove liquidity effects are zero. It says the local Dynare
reconstruction cannot currently estimate `lamb_cbl` as a regular interior
parameter with a finite/PD Hessian.

## Remaining Blockers

| blocker | evidence | next legitimate action |
| --- | --- | --- |
| active `lamb_cbl` | D64 low-support active mode at `~1e-6` with full nonfinite Hessian row/column | keep fixed in current report, or open a source-backed CBL measurement/boundary-parameterization node |
| joint `pac`/`LEV` | active `pac` passes only when `LEV` is fixed | decide whether final report accepts a restricted family or derives a joint support transformation |
| joint `theta`/`phi_y` | active `theta` passes only when `phi_y` is fixed | decide whether final report accepts a restricted family or derives a policy/theta joint support transformation |
| pydsge-Dynare equivalence | D63/D64 are Dynare-side candidates only | build a matching harness for one chosen family or report non-certificate |
| posterior validity/convergence | only 40-draw mechanics checks exist | requires separately authorized posterior/convergence protocol |
| shock/counterfactual replication | not supported by posterior/alignment gates | remains blocked |

## What A Senior PI Can Use Now

The D66 package is usable for:

- reading the current best candidate-code state without hunting through D58-D65;
- deciding whether to accept a restricted finite-family report;
- deciding whether the next scientific work should target CBL measurement,
  boundary-aware `lamb_cbl` parameterization, or pydsge-Dynare matching;
- preventing future agents from restarting blind optimizer branches.

It is not usable for:

- claiming the BGS paper has been replicated;
- producing final QE/CBL counterfactuals;
- ranking posterior modes;
- saying either D63 or D64 is the true BGS model.

## Recommendation

Accept D66 as the final finite-family report for the current debugging run. The
next work should be a deliberate choice among three endpoint-oriented paths:

| option | purpose | when to choose |
| --- | --- | --- |
| finite-family documentation | write the document around D63/D64 restrictions and blockers | if the immediate goal is a readable replication-status report |
| CBL measurement/boundary node | investigate whether active `lamb_cbl` can be represented with a better source-backed measurement or boundary treatment | if the immediate goal is to rescue the CBL effect-scale estimate |
| pydsge-Dynare matching | compare one chosen candidate family across implementations | if the immediate goal is code-equivalence rather than more estimation-surface repair |

## Nonclaims

```text
No final BGS truth.
No unique fully active 54-parameter model.
No posterior validity or convergence.
No pydsge-Dynare equivalence.
No shock extraction or counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
```
