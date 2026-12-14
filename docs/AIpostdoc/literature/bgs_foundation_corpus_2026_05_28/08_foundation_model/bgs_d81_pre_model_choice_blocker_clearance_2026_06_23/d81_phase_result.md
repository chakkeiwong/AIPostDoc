# D81 Phase Result: Pre-Model-Choice Blocker Clearance

Date: 2026-06-23

## Verdict

```text
D81_PRE_MODEL_CHOICE_BLOCKERS_NARROWED_WITH_EXACT_REMAINING_WORK
D81_NO_LAMBDA_CBL_MODEL_CHOICE
D81_PROFILE_REPLAY_MINUS_11_QUARANTINED
D81_POSTERIOR_AND_ECONOMIC_ANALYSIS_DEFERRED_TO_D82
```

D81 did not decide between `lambda_CBL=0` and `lambda_CBL=0.149`. That decision
should be made only after a symmetric two-candidate posterior and economic
analysis.

## What D81 Resolved Or Narrowed

| question | result |
| --- | --- |
| Are the eight non-`lamb_cbl` fixed/deferred rows arbitrary? | No. Each row now has source/code/runtime provenance and a risk classification. |
| Does D81 establish posterior convergence? | No. It only confirms that the existing D77 MH200 chain can be parsed and is finite. |
| Is the D76 pydsge-Dynare objective gap still understood? | Yes, within the previous D73/D74 bridge: likelihood residual is sub-log-unit; posterior residual is about two units. |
| Can the D80 profile variants be treated as runnable gates? | No. D81 reproduces the `-11`/no-`results.mat` problem even for a clean one-point replay. |
| Are shock/counterfactuals ready? | No. D81 defines the future gate; it does not authorize or run shock/counterfactual analysis. |

## Evidence

Eight fixed/deferred rows audited in
`run/d81_eight_fixed_row_audit.tsv`:

| row | D81 classification |
| --- | --- |
| `mean_spread` | defensible calibration requiring final report explanation |
| `mean_term_spread` | necessary restriction with high sensitivity |
| `rho_g` | deferred row, low current priority |
| `rho_gz` | defensible source-fixed row |
| `rho_i` | necessary restriction with boundary history |
| `rho_w` | necessary restriction with boundary history |
| `rho_z` | necessary restriction with boundary history |
| `zeta_w` | necessary restriction with source repair evidence |

Objective residual certificate in
`run/d81_objective_residual_certificate.tsv`:

| item | value |
| --- | ---: |
| pydsge `lprob` | -1050.2603826704933 |
| pydsge `llike` | -1011.0308118070187 |
| pydsge `lprior` | -39.22957086347467 |
| Dynare matched-H/`lik_init=1` objective | -1052.2719 |
| posterior/objective residual | 2.0115173295066597 |
| likelihood residual | 0.24187429993378373 |

Posterior plumbing smoke in `run/d81_posterior_chain_smoke.tsv`:

| item | value |
| --- | ---: |
| chain | existing D77 MH200 |
| shape | `200 x 45` |
| finite `x2` entries | `9000 / 9000` |
| finite `logpo2` entries | `200 / 200` |
| acceptance proxy | 0.83 |
| split log-posterior mean, second minus first | -2.7398624097056654 |

This is evidence that posterior diagnostic plumbing can read the existing file.
It is not evidence of convergence.

Profile replay status:

| source | result |
| --- | --- |
| D80 seven-point profile | seven finite printed points, zero `results.mat`, return code `-11` |
| D81 clean one-point replay at `lambda_CBL=0.149` | parser return code 0, Dynare return code `-11`, no `results.mat` |

The profile evidence should therefore be treated as sensitivity-log-only. The
accepted runnable gate remains D75/D76/D77.

## Decision

D81 narrows blockers 2-6 enough to make the next frontier precise:

```text
D82_TWO_CANDIDATE_LAMBDA_CBL_POSTERIOR_AND_ECONOMIC_COMPARISON
```

D82 should build matched package-local candidates for `lambda_CBL=0` and
`lambda_CBL=0.149`, run the same posterior diagnostics on both if authorized,
and only then conduct economic analysis.

## Nonclaims

```text
No choice between lambda_CBL=0 and lambda_CBL=0.149.
No posterior convergence or posterior validity.
No shock/counterfactual readiness.
No full 54-row BGS model.
No unique final BGS truth or QE/CBL headline replication.
D81 is a phase close, not overall project completion.
```
