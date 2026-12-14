# BGS D81 Report: Blockers 2-6 Before `lambda_CBL` Model Choice

Date: 2026-06-23

## Executive Verdict

D81 supports the user's decision rule: test both `lambda_CBL=0` and
`lambda_CBL=0.149` later, then decide using posterior estimation and economic
analysis.

D81 itself does not make that choice. It clears or narrows the infrastructure
blockers that would otherwise make the comparison unfair:

```text
verdict: D81_PRE_MODEL_CHOICE_BLOCKERS_NARROWED_WITH_EXACT_REMAINING_WORK
next: D82_TWO_CANDIDATE_LAMBDA_CBL_POSTERIOR_AND_ECONOMIC_COMPARISON
```

The important practical conclusion is that D82 should not be a one-candidate
posterior run for the current D75-D `lambda_CBL=0.149` model. It should be a
matched two-candidate comparison between the paper's zero-effect limit
`lambda_CBL=0` and the low posterior anchor `lambda_CBL=0.149`.

## Current Candidate State

The current runnable restricted candidate remains D75-D/D76/D77:

| field | state |
| --- | --- |
| active key dimensions | `phi_y`, `LEV`, `pac`, `theta` |
| fixed liquidity dimension | `lambda_CBL=0.149` |
| estimated dimension | 45 |
| Dynare mode/covariance | finite/PD from D75-D |
| pydsge mapping | 45-row restricted surface from D76 |
| objective accounting | near bridge, not exact equivalence |
| posterior evidence | D77 MH200 mechanics only |

D81's role is to make sure the remaining infrastructure is clean before
introducing the competing `lambda_CBL=0` candidate.

## Blocker 2: Eight Non-`lamb_cbl` Fixed Rows

D81 audited the eight fixed/deferred rows that remain after excluding
`lamb_cbl` itself:

| row | value | D81 classification |
| --- | ---: | --- |
| `mean_spread` | 0.5739 | defensible calibration requiring final report explanation |
| `mean_term_spread` | 0.1975 | necessary restriction with high sensitivity |
| `rho_g` | 0.8 | deferred row, low current priority |
| `rho_gz` | 0.01 | defensible source-fixed row |
| `rho_i` | 0.5 | necessary restriction with boundary history |
| `rho_w` | 0.7 | necessary restriction with boundary history |
| `rho_z` | 0.7 | necessary restriction with boundary history |
| `zeta_w` | 0.7 | necessary restriction with source repair evidence |

Interpretation: these rows are not a hidden choice between the two
`lambda_CBL` candidates. They are part of the restricted runnable surface. The
D82 comparison should keep them symmetric unless there is a documented
source/code reason to alter one.

## Blocker 3: Posterior Diagnostics

D81 inspected the existing D77 MH200 chain only as a diagnostic-plumbing smoke
test.

| item | value |
| --- | ---: |
| chain shape | `200 x 45` |
| finite parameter entries | `9000 / 9000` |
| finite log posterior entries | `200 / 200` |
| log posterior min | -1060.6886989805773 |
| log posterior median | -1057.0112325632388 |
| log posterior max | -1052.3290585195928 |
| acceptance proxy | 0.83 |

This says the chain file can be read and is finite. It does not establish
convergence, mixing, posterior validity, or economic usability. D82 must use a
real multi-chain diagnostic protocol for both candidates.

## Blocker 4: Objective Residual

D81 preserves the D76 pydsge-Dynare residual certificate:

| component | value |
| --- | ---: |
| pydsge `lprob` | -1050.2603826704933 |
| pydsge `llike` | -1011.0308118070187 |
| pydsge `lprior` | -39.22957086347467 |
| Dynare matched-H/`lik_init=1` objective | -1052.2719 |
| posterior/objective residual | 2.0115173295066597 |
| likelihood residual | 0.24187429993378373 |

Interpretation: the likelihood residual is small enough to support the
D73/D74-style bridge. The remaining posterior residual is about two units and
should be treated as a prior-normalization/objective-convention difference, not
as exact implementation equivalence.

## Blocker 5: D80 Profile Replay `-11`

D80's seven-point fixed-`lambda_CBL` profile printed finite values but exited
with return code `-11` and wrote no `results.mat`.

D81 reran a cleaner one-point replay at `lambda_CBL=0.149` from the D76-style
layout:

| item | value |
| --- | --- |
| parser return code | 0 |
| Dynare return code | `-11` |
| `results.mat` | missing |

Conclusion: the profile replay is quarantined as sensitivity-log-only evidence.
It should not be used as a runnable-artifact gate. The accepted runnable code
gate remains D75/D76/D77.

## Blocker 6: Shock And Counterfactual Readiness

D81 defines the readiness gate but does not authorize or run shock/
counterfactual work.

| gate | requirement |
| --- | --- |
| posterior validity | multi-chain posterior diagnostics pass for each candidate |
| candidate symmetry | same data, observables, fixed-row policy, budget, and diagnostics |
| target definition | exact BGS figures/tables or economic moments named before extraction |
| shock definition | shocks and ZLB/OBC treatment declared before runtime |
| comparison metric | IRF signs, peak timing, intervals, or decompositions predeclared |
| nonclaim boundary | no QE/CBL headline unless target-specific gates pass |

## D82 Handoff

D82 should test:

```text
Candidate A: lambda_CBL=0
Candidate B: lambda_CBL=0.149
```

The comparison should include:

1. package-local construction of both variants;
2. identical data, observables, measurement covariance, fixed-row policy, and
   diagnostics unless an asymmetry is justified before runtime;
3. Dynare parser/no-MCMC/mode/covariance checks for both;
4. posterior estimation diagnostics for both if authorized;
5. economic analysis only after posterior diagnostics pass;
6. a senior-PI-readable verdict separating model-design choice, numerical
   feasibility, posterior evidence, and economic implications.

## Nonclaims

```text
No choice between lambda_CBL=0 and lambda_CBL=0.149.
No posterior convergence or posterior validity.
No shock extraction or counterfactual readiness.
No exact pydsge-Dynare equivalence.
No full 54-row BGS model.
No final unique BGS truth or QE/CBL headline replication.
```
