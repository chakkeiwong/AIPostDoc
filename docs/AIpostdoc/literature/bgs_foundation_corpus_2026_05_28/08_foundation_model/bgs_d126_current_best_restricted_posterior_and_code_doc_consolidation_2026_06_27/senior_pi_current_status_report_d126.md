# BGS Current Status Report: D126

Date: 2026-06-27

## Executive Readout

The BGS project is not complete, but the current restricted candidate is now in
a much better state than D114.

D114 said the next serious step was a real posterior protocol for the restricted
candidate. D125 completed that step. We now have two independent fresh
`64 x 8192` restricted fixed-low-`lamb_cbl` posterior replicates that pass the
predeclared reportable diagnostics.

The correct current claim is:

```text
We have a runnable, source-defensible restricted BGS candidate family with
reportable two-replicate posterior diagnostics, while active lamb_cbl, the full
54-row surface, and shock/counterfactual replication remain blocked.
```

## Current Best Code

| role | path | status |
| --- | --- | --- |
| leading restricted Dynare candidate | `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` | active `phi_y`, `LEV`, `pac`, `theta`; fixed `lamb_cbl=0.149` |
| restricted pydsge surface | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` | 45-dimensional restricted posterior target |
| matched-H Dynare replay | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod` | objective-accounting bridge |
| D74 matched D63 family | `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d63_matched_finite_family.mod` | runnable matched finite-family code |
| D74 matched D64 family | `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d64_matched_finite_family.mod` | runnable matched finite-family code |

The D74 report remains the best matched finite-family Dynare implementation
record. D75-D/D76/D125 are the current restricted posterior lane.

## New Posterior Evidence Since D114

| check | seed 12511 | seed 12512 |
| --- | ---: | ---: |
| active HDF steps | `8192/8192` | `8192/8192` |
| finite log probabilities | `True` | `True` |
| acceptance fraction | `0.1910` | `0.1894` |
| maximum rough tau | `201.6515` | `327.0496` |
| min `nsteps/(50*tau)` | `0.8125` | `0.5010` |
| log-probability maximum | `-1123.1068` | `-1121.8612` |

Two-replicate comparison:

| diagnostic | result |
| --- | --- |
| finite and acceptance gates | pass |
| tau-reportable floor | pass |
| tau-strong floor | fail |
| best log-probability spread | `1.2456`, pass |
| worst median-spread/pooled-sd | `0.1277` for `phiss`, pass |

This closes the D114/D119/D121 posterior-budget blocker for the restricted lane.
It does not close full BGS estimation.

## What Is Still Blocked

| issue | current status |
| --- | --- |
| active `lamb_cbl` | still blocked as a model-design/identification boundary problem; D118/D120 reject it as an ordinary main-lane posterior parameter. |
| full 54-row surface | still blocked; D125 is 45-dimensional restricted evidence. |
| posterior strength | reportable restricted diagnostics pass, but strong tau and broad convergence claims are not established. |
| exact pydsge-Dynare identity | bounded matching evidence exists, but exact identity is not proven. |
| shock/counterfactuals | not authorized and not ready. |
| QE/CBL headline replication | not established. |
| unique final BGS truth | not claimed. |

## Decision

D126 should close as a current-status consolidation, not as overall BGS
completion.

The next frontier depends on the desired final endpoint:

| endpoint | next action |
| --- | --- |
| honest restricted-candidate report | write/finalize the report using D74/D75-D/D76/D125 and preserve active-CBL/full-54 nonclaims. |
| stronger posterior validity for restricted candidate | run a separate strong/convergence posterior protocol; D125 is reportable but not strong. |
| full active BGS restoration | reopen active `lamb_cbl` using the D120 five-object CBL contract, then full-54 row restoration; no blind sampler branch. |
| shock/counterfactual replication | create a new explicit shock/counterfactual authorization gate after target family and posterior-evidence standard are chosen. |

Recommended next debugging frontier:

```text
D127_FINAL_RESTRICTED_CANDIDATE_REPORT_OR_STRONG_POSTERIOR_PROTOCOL_DECISION
```

This is the right next step because D125 has already done the posterior
protocol that D114 said was missing. The project should now decide whether the
restricted reportable posterior is enough for the final document, or whether a
stronger posterior/convergence protocol is required before any final empirical
claims.

## Nonclaims

```text
No active lamb_cbl repair.
No full 54-parameter BGS model.
No unique final BGS truth.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
No overall BGS completion claim.
```
