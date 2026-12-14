# D76 Phase Result: D75-D Parameter Mapping And Objective Accounting

Date: 2026-06-23

## Verdict

```text
D76_D75D_RESTRICTED_PYDSGE_MAPPING_AND_OBJECTIVE_ACCOUNTING_PASS_WITH_NONCLAIMS
D76_D75D_45_ROW_RESTRICTED_PYDSGE_SURFACE_OPERATIONAL
D76_D75D_OBJECTIVE_ACCOUNTING_NEAR_D73_D74_BRIDGE
D76_NO_OVERALL_BGS_COMPLETION_CLAIM
```

D76 materially improves the post-D75 state. The D75-D sensitivity is no longer
only a Dynare-side candidate: it maps cleanly to a package-local 45-prior
pydsge surface, has a complete projected D75-D Dynare-mode vector, returns
finite pydsge log-kernel components, and passes a matched-H/`lik_init=1`
Dynare no-MCMC replay.

## What D76 Tested

| question | result |
| --- | --- |
| Does source pydsge have 54 prior rows? | yes |
| Does D75-D estimate 45 rows? | yes |
| Are the 9 removed rows exactly the D75-D fixed/deferred rows? | yes |
| Does restricted pydsge instantiate at 45 rows? | yes |
| Does projected D75-D mode cover every restricted pydsge prior? | yes |
| Are pydsge components finite at the projected mode? | yes |
| Does the matched-H Dynare no-MCMC replay run? | yes |
| Does the objective bridge resemble D73/D74? | yes |

## Row Mapping

D76 removed exactly these 9 rows from the 54-row pydsge prior:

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

The remaining 45 rows are active in both the restricted pydsge surface and the
D75-D Dynare estimated-parameter surface. The row-level evidence is preserved
in `run/d76_parameter_surface_mapping.tsv` and
`run/d76_restriction_mapping.tsv`.

## Pydsge Evidence

| item | value |
| --- | ---: |
| pydsge priors | 45 |
| observables | 11 |
| loaded data | 187 x 11 |
| projected-mode completeness | true |
| finite prior draws | 4 / 4 |
| `lprior` | -39.22957086347467 |
| `llike` | -1011.0308118070187 |
| `lprob` | -1050.2603826704933 |

The local YAML is
`local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml`.

## Dynare Replay Evidence

| item | value |
| --- | ---: |
| parser return code | 0 |
| Dynare return code | 0 |
| matched-H objective | -1052.2719 |
| `M_.H` shape | 11 x 11 |
| `M_.H` diagonal sum | 0.2443562535522191 |
| estimated structural shocks (`nvx`) | 11 |
| estimated measurement errors (`nvn`) | 0 |
| estimated parameters (`np`) | 34 |
| total estimated dimension | 45 |

The replay artifact is `local_inputs/d76_d75d_matchedH_replay.mod`.

## Objective Accounting

| component | value |
| --- | ---: |
| pydsge `lprob` | -1050.2603826704933 |
| Dynare matched-H objective | -1052.2719 |
| pydsge minus Dynare objective | 2.0115173295066597 |
| pydsge `llike` | -1011.0308118070187 |
| Dynare implied likelihood | -1011.2726861069525 |
| likelihood residual | 0.24187429993378373 |
| pydsge minus Dynare prior | 1.7696430295727268 |

Classification:

```text
D75D_OBJECTIVE_ACCOUNTING_NEAR_D73_D74_BRIDGE
```

This is consistent with the D73/D74 interpretation: the likelihood is bridged
to sub-log-unit residual, while about two posterior units remain as
prior-normalization/objective-accounting difference. This is not a posterior
convergence or implementation-equivalence claim.

## Current Best Candidate State

D75-D is now the leading matched restricted candidate family:

```text
active: phi_y, LEV, pac, theta, plus the inherited active standard and shock rows
fixed/deferred: lamb_cbl=0.149, zeta_w=0.7, rho_i=0.5, rho_w=0.7,
rho_z=0.7, rho_g=0.8, rho_gz=0.01, mean_spread=0.5739,
mean_term_spread=0.1975
estimated dimension: 45
```

D63 and D64 remain useful predecessor/control families, but D75-D dominates
them for the current endpoint because it jointly activates `phi_y`, `LEV`,
`pac`, and `theta` while preserving finite/PD Dynare evidence, bounded MH40
mechanics, restricted pydsge setup, and near-D73/D74 objective accounting.

## Nonclaims

```text
No active lamb_cbl estimation is repaired.
No full 54-parameter BGS model is established.
No posterior validity or convergence is established.
No shock extraction or counterfactual readiness is established.
No unique final BGS truth is claimed.
D76 is a continuation phase, not overall project completion.
```
