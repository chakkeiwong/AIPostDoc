# D63 Final-Or-Blocked BGS Report

Date: 2026-06-22

## Executive Verdict

```text
FINAL_CODE_CANDIDATE_WITH_BOUNDED_MECHANICS_PASS
FINAL_REPORT_BLOCKED_ON_ACTIVE_LAMB_CBL_ACTIVE_PAC_ACTIVE_THETA_AND_EQUIVALENCE
NOT_FINAL_BGS_TRUTH
```

The D61-D63 debugging chain has produced a runnable package-local Dynare
candidate with a real finite/PD mode and bounded short-MH mechanics evidence.
It has not produced a final fully estimated BGS model or a posterior-valid
replication.

## Current Best Code Candidate

| role | path |
| --- | --- |
| D63 mechanics `.mod` | `local_inputs/d63_candidate_mh40.mod` |
| D63 mode file | `local_inputs/d63_candidate_mode.mat` |
| D63 data copy | `local_inputs/BGS_est_data_d63.csv` |
| D63 chain artifact | `local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat` |
| D62 source candidate | `../bgs_d62_wage_pac_source_first_repair_2026_06_22/local_inputs/d62i_phiy_lev_lcblsrc_zwsrc.mod` |

## What The Candidate Does

The candidate estimates active `phi_y` and active `LEV` on a
source-calibrated surface. It fixes the remaining unstable dimensions at
source-supported values:

```text
lamb_cbl = 2
pac = 1
theta = 0.95
zeta_w = 0.7
rho_i = 0.5
rho_w = 0.7
rho_z = 0.7
```

D62 showed the candidate mode/covariance is finite and positive definite.
D63 showed Dynare can run a bounded 40-draw random-walk MH mechanics
confirmation from that mode:

```text
x2:      40 x 43, 1720/1720 finite
logpo2:  40 x 1, 40/40 finite
```

## What Was Repaired

| issue | status |
| --- | --- |
| inherited near-zero `phi_y` freeze | repaired in D61/D62; active `phi_y` passes |
| active `LEV` failure through `zeta_w` | repaired in D62 by source wage support |
| integrated active `phi_y` + active `LEV` | repaired in D62; bounded mechanics confirmed in D63 |
| no runnable final-family mechanics artifact | repaired with D63 40-draw mechanics artifact |

## Remaining Blockers

| blocker | current evidence | next legitimate action |
| --- | --- | --- |
| active `lamb_cbl` | D62 active-CBL variants fail at lower bound with full `lamb_cbl` Hessian row | either keep source-fixed `lamb_cbl=2` as candidate restriction, or derive a new transformed/admissible CBL support before runtime |
| active `pac` | D62 active-PAC stress test fails at lower bound with full `pac` Hessian row | keep source-fixed `pac=1` unless a PAC identification/support derivation is accepted |
| active `theta` | D60/D61 found banker-admissibility risk for active theta | derive admissible support/parameterization before active-theta runtime |
| pydsge-Dynare equivalence | D63 is Dynare-side only | refresh matching harness if equivalence is needed; otherwise report non-certificate |
| posterior validity/convergence | only 40-draw mechanics run exists | requires separate posterior/convergence protocol and authorization |
| shock extraction/counterfactuals | not authorized and not supported by current posterior evidence | remain blocked |

## Final-Gate Status

| final-code/doc gate | status |
| --- | --- |
| runnable package-local Dynare code | PASS_WITH_LIMITS: `d63_candidate_mh40.mod` runs |
| finite/PD mode/covariance | PASS_WITH_LIMITS: D62 candidate mode/covariance finite/PD |
| bounded mechanics diagnostic | PASS_WITH_LIMITS: D63 finite 40-draw mechanics |
| parameter/observable/data mapping | PARTIAL: candidate active/fixed dimensions and data copy are documented; full pydsge-Dynare mapping remains non-certified |
| senior-PI-readable report | PASS_WITH_LIMITS: this report states candidate, evidence, blockers, and nonclaims |
| final BGS truth/posterior/counterfactual claim | FAIL_EXPECTED: not established |

## Bottom Line For Senior PI

We now have a usable package-local Dynare candidate family for documentation
and further debugging:

```text
D63 source-calibrated partial BGS candidate
active: phi_y, LEV
fixed: lamb_cbl, pac, theta, zeta_w, rho_i, rho_w, rho_z
evidence: finite/PD mode + bounded finite MH mechanics
```

This is the right candidate to document as the current best debugged model
family, with explicit restrictions. It is not yet a fully estimated BGS model.

