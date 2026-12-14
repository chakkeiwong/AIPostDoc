# BGS Restricted Candidate Report: D75-D Endpoint

Date: 2026-06-23

## Executive Verdict

D75-D is the current leading restricted matched BGS candidate.

It is not the final fully active BGS model. The honest endpoint is:

```text
leading restricted matched candidate: D75-D
active key dimensions: phi_y, LEV, pac, theta
fixed key blocker: lamb_cbl = 0.149
estimated dimension: 45
status:
  finite/PD Dynare mode
  restricted pydsge mapping
  near-matched objective accounting
  bounded MH200 mechanics pass
```

D75-D supersedes the D74 two-family endpoint as the leading candidate because
it jointly activates the four dimensions that D74 could only handle in two
separate predecessor families:

| family | active key dimensions | role now |
| --- | --- | --- |
| D63/D74 | `phi_y`, `LEV` | control/predecessor |
| D64/D74 | `pac`, `theta` | control/predecessor |
| D75-D/D76/D77 | `phi_y`, `LEV`, `pac`, `theta` | leading restricted matched candidate |

The main unresolved scientific blocker is still active estimation of
`lamb_cbl`. Repeated active-`lamb_cbl` attempts collapse to the lower support
or produce a nonfinite Hessian row/column. D75-D therefore treats `lamb_cbl`
as fixed at `0.149`, a low paper-posterior proxy, and reports the result as a
restricted candidate rather than full BGS truth.

## Current Best Code Artifacts

All paths are relative to:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/
```

| role | artifact |
| --- | --- |
| leading Dynare candidate | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` |
| D75-D mode/covariance | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint/Output/d75d_joint_mode.mat` |
| D75-D mode copy | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint_mode.mat` |
| bounded MH40 mechanics `.mod` | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_mh40.mod` |
| bounded MH40 chain | `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_mh40/metropolis/d75d_mh40_mh1_blck1.mat` |
| restricted pydsge YAML | `bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` |
| matched-H no-MCMC Dynare replay | `bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod` |
| bounded MH200 readiness `.mod` | `bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200.mod` |
| bounded MH200 chain | `bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat` |

## D75-D Mode Evidence

D75-D fixed `lamb_cbl=0.149` and jointly activated `phi_y`, `LEV`, `pac`, and
`theta`. It produced a finite positive-definite Dynare covariance:

| item | value |
| --- | ---: |
| active estimated dimension | 45 |
| Hessian finite entries | 2025 / 2025 |
| Cholesky covariance check | pass |
| mode objective `fval` | 1052.2718610901754 |

Key D75-D values:

| parameter | value |
| --- | ---: |
| `phi_y` | 0.006968178173500131 |
| `LEV` | 3.0837477684048733 |
| `pac` | 0.017846651571437697 |
| `theta` | 0.8151628959949924 |
| fixed `lamb_cbl` | 0.149 |

D75 also confirmed the negative result for active `lamb_cbl`: the calibrated-H
active retest pushed `lamb_cbl` to about `1.002e-6` and localized a nonfinite
Hessian row/column to `lamb_cbl`.

## D76 Mapping And Objective Accounting

D76 made the D75-D candidate more than a Dynare-only artifact. The source
pydsge prior surface has 54 rows. D75-D maps to a 45-row restricted pydsge
surface by removing exactly these nine fixed/deferred rows:

```text
lamb_cbl
mean_spread
mean_term_spread
rho_g
rho_gz
rho_i
rho_w
rho_z
zeta_w
```

The corresponding fixed values are:

| fixed/deferred row | value |
| --- | ---: |
| `lamb_cbl` | 0.149 |
| `mean_spread` | 0.5739 |
| `mean_term_spread` | 0.1975 |
| `rho_g` | 0.8 |
| `rho_gz` | 0.01 |
| `rho_i` | 0.5 |
| `rho_w` | 0.7 |
| `rho_z` | 0.7 |
| `zeta_w` | 0.7 |

Restricted pydsge evidence:

| item | value |
| --- | ---: |
| pydsge priors | 45 |
| observables | 11 |
| loaded data | 187 x 11 |
| projected D75-D mode complete | true |
| finite prior draws | 4 / 4 |
| `lprior` | -39.22957086347467 |
| `llike` | -1011.0308118070187 |
| `lprob` | -1050.2603826704933 |

Matched-H Dynare replay evidence:

| item | value |
| --- | ---: |
| parser return code | 0 |
| Dynare return code | 0 |
| matched-H objective | -1052.2719 |
| `M_.H` shape | 11 x 11 |
| estimated structural shocks `nvx` | 11 |
| estimated measurement errors `nvn` | 0 |
| estimated parameters `np` | 34 |
| total estimated dimension | 45 |

Objective accounting:

| component | value |
| --- | ---: |
| pydsge `lprob` | -1050.2603826704933 |
| Dynare matched-H objective | -1052.2719 |
| pydsge minus Dynare objective | 2.0115173295066597 |
| pydsge `llike` | -1011.0308118070187 |
| Dynare implied likelihood | -1011.2726861069525 |
| likelihood residual | 0.24187429993378373 |
| pydsge minus Dynare prior | 1.7696430295727268 |

This is near the D73/D74 bridge pattern: the likelihood residual is sub-log-unit,
while about two posterior units remain in prior-normalization/objective-accounting
difference. This is useful alignment evidence, not a theorem of pydsge-Dynare
identity and not posterior convergence.

## D77 Bounded Posterior-Readiness Evidence

D77 ran a bounded MH200 mechanics/readiness probe from the D75-D mode/covariance.
It did not attempt posterior convergence.

| item | value |
| --- | ---: |
| parser return code | 0 |
| Dynare return code | 0 |
| chain draws | 200 |
| parameter dimension | 45 |
| finite parameter entries | 9000 / 9000 |
| finite log posterior entries | 200 / 200 |
| log posterior min | -1060.6886989805773 |
| log posterior median | -1057.0112325632388 |
| log posterior max | -1052.3290585195928 |
| unique-row proxy | 166 / 200 |

The MH200 result says the mechanics survive a short finite run. It does not
say the posterior is valid, mixed, converged, or scientifically usable.

## Remaining Blockers

| blocker | status | consequence | next legitimate path |
| --- | --- | --- | --- |
| active `lamb_cbl` | still blocked | cannot claim fully active QE/CBL estimation | derive a new source/code parameterization, or report `lamb_cbl` as fixed/nonidentified sensitivity |
| full 54-row surface | still blocked | D75-D is 45-row restricted, not full BGS | only restore rows with source-backed rationale and bounded diagnostics |
| posterior convergence | not established | cannot use posterior moments, IRFs, shocks, or counterfactuals as final evidence | separate posterior protocol with convergence diagnostics and budget |
| shock/counterfactual replication | not authorized and not supported | no BGS figure or headline replication | define targets after posterior gate passes |
| pydsge-Dynare exact equivalence | not established | objective bridge remains near, not exact | investigate prior normalization/objective convention only if needed |
| unique final BGS truth | unsupported | report candidates and restrictions honestly | do not collapse candidate uncertainty into truth language |

## Decision Packet

The next decision should be one of the following.

### Option A: Accept Restricted D75-D Candidate Report

Use D75-D as the current final restricted candidate for documentation:

```text
claim: leading restricted matched BGS candidate
nonclaim: not full active BGS truth
use: methods appendix, finite-family endpoint, basis for future posterior work
```

This is the lowest-risk decision if the immediate objective is a clean report
and code package.

### Option B: Authorize A Real Posterior Protocol

Start from D75-D and run a real posterior plan:

```text
required: explicit chain length, number of chains, burn-in, diagnostics, seeds, runtime budget
diagnostics: finite log posterior, acceptance behavior, trace/mixing, R-hat or comparable checks, ESS where available, posterior mode/covariance sanity
boundary: no shock/counterfactual claims until posterior diagnostics pass
```

This is the correct next step if the goal is to make D75-D scientifically
usable for posterior summaries or later counterfactual work.

### Option C: Return To Source-Backed Active-`lamb_cbl` / Full-54 Repair

Treat the current restriction as unsatisfactory and attack the remaining
model-reconstruction blocker:

```text
required: source/code rationale before every new runtime branch
first target: active lamb_cbl boundary/identification mechanism
second target: the eight additional fixed/deferred rows
forbidden: blind optimizer branching without a source/code delta hypothesis
```

This is the right choice if the senior PI requires a more faithful fully active
BGS reconstruction before posterior work.

## Recommended Interpretation

My recommendation is:

```text
accept D75-D as the current leading restricted matched candidate;
preserve D63/D64 as controls and historical predecessors;
do not claim full BGS truth;
next choose either posterior protocol or source-backed active-lamb_cbl/full-54 repair based on the scientific endpoint.
```

For a final report today, Option A is defensible. For a final empirical
replication, Option A is not enough; we would need Option B, and possibly
Option C if the fixed `lamb_cbl` restriction is unacceptable.

## Nonclaims

```text
No active lamb_cbl estimation is repaired.
No full 54-parameter BGS surface is established.
No posterior validity or convergence is established.
No shock extraction or counterfactual readiness is established.
No QE/CBL headline replication is claimed.
No unique final BGS truth is claimed.
D78 is a restricted-candidate report and decision packet, not overall project completion.
```
