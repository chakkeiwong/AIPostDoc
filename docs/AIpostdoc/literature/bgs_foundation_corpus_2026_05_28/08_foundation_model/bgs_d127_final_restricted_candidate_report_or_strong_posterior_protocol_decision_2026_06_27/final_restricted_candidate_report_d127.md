# Final Restricted BGS Candidate Report

Date: 2026-06-27

## Executive Verdict

This is a final restricted-candidate resolved-or-blocked report, not a claim of
unique BGS truth.

The best current BGS endpoint is:

```text
a runnable, package-local restricted BGS candidate family with reportable
two-replicate posterior diagnostics, plus an explicit blocker ledger for active
lamb_cbl, the full 54-row surface, and shock/counterfactual replication.
```

The main improvement since the previous current-best report is D125: the
restricted posterior lane no longer fails merely because the chains were too
short or runtime-feasible only on paper. It now has two completed long
replicates.

## Current Code Artifacts

| role | path | status |
| --- | --- | --- |
| leading restricted Dynare candidate | `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` | active `phi_y`, `LEV`, `pac`, `theta`; fixed `lamb_cbl=0.149` |
| restricted mode artifact | `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint_mode.mat` | D75-D mode used by later mapping |
| restricted pydsge target | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` | 45-dimensional restricted posterior surface |
| matched-H replay | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod` | pydsge-Dynare objective bridge with limits |
| D74 matched D63 family | `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d63_matched_finite_family.mod` | runnable matched finite-family Dynare code |
| D74 matched D64 family | `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d64_matched_finite_family.mod` | runnable matched finite-family Dynare code |

The reportable posterior evidence is tied to the D75-D/D76 restricted pydsge
surface, not to a fully active 54-row BGS model.

## Posterior Diagnostics

D125 ran two fresh independent thread-limited four-process restricted posterior
replicates:

| diagnostic | seed 12511 | seed 12512 |
| --- | ---: | ---: |
| active HDF steps | `8192/8192` | `8192/8192` |
| walkers | `64` | `64` |
| dimension | `45` | `45` |
| finite log probabilities | `True` | `True` |
| accepted moves | `100161` | `99287` |
| acceptance fraction | `0.1910` | `0.1894` |
| maximum rough tau | `201.6515` | `327.0496` |
| min `nsteps/(50*tau)` | `0.8125` | `0.5010` |
| log-probability maximum | `-1123.1068` | `-1121.8612` |

Two-replicate compatibility:

| diagnostic | value | status |
| --- | ---: | --- |
| best log-probability spread | `1.2456` | pass |
| worst median-spread/pooled-sd | `0.1277` for `phiss` | pass |
| tau-reportable floor | `0.50` | pass |
| tau-strong floor | `1.00` | fail |

The posterior diagnostics are therefore reportable for the restricted candidate
but not strong enough for broad convergence or posterior-moment claims.

## Why The Candidate Is Restricted

The central restriction is `lamb_cbl`. The active `lamb_cbl` lane was not
discarded casually. D118 and D120 separate it from the main posterior lane
because active `lamb_cbl` repeatedly behaves like a boundary/identification
problem, not a normal interior estimated parameter.

D120 states that any active-CBL repair must specify five objects:

```text
contemporaneous bank-incentive CBL effect
lagged old-bank CBL cashflow
CBL AR(1) state process
CBL observable/measurement equation
NU_CBL/shadow-value recursion and prior/support contract
```

No source-backed runtime branch currently resolves all five. The fixed-low
`lamb_cbl=0.149` restricted lane is therefore the usable main candidate, with
explicit nonclaims.

## Remaining Blockers

| blocker | status | consequence |
| --- | --- | --- |
| active `lamb_cbl` | blocked | no fully active QE/CBL estimation claim |
| full 54-row surface | blocked | no full BGS posterior surface claim |
| posterior strong/convergence | not established | no posterior moment/economic interpretation claim beyond diagnostic summary |
| exact pydsge-Dynare identity | bounded matching only | no exact implementation identity claim |
| shock/counterfactuals | not authorized | no BGS figure or policy counterfactual replication |
| QE/CBL headline replication | blocked | no headline replication claim |
| unique final BGS truth | blocked | report remains resolved-or-blocked and restricted |

## Final Interpretation

The project has reached a defensible restricted endpoint:

```text
Use D75-D/D76 as the leading restricted candidate, report D125's two-long-
replicate posterior diagnostics, and explicitly mark active lamb_cbl/full-54/
shock/counterfactual questions as unresolved.
```

This is useful because it converts the BGS work from an indefinite debugging
state into a clear scientific statement:

```text
The restricted model can be run and diagnosed; the unresolved part is the
paper's active CBL/full-BGS interpretation, not ordinary runtime mechanics.
```

## Nonclaims

```text
No active lamb_cbl repair.
No full 54-parameter BGS model.
No posterior strong/convergence claim.
No posterior moment or economic-effect claim beyond diagnostic reporting.
No exact pydsge-Dynare identity claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique final BGS truth.
No source YAML/data/model edit.
```
