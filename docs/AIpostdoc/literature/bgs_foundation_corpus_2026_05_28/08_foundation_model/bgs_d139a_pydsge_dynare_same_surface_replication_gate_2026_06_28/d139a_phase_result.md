# D139A Phase Result: Pydsge-Dynare Same-Surface Replication Gate

Date: 2026-06-28

## Verdict

```text
D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS
```

D139A passes the first required goal before any published-result challenge:
the B16 raw/mode surface can be represented consistently in pydsge and Dynare
using a package-local Dynare replay derived from the D76 bridge.

This is not a claim that the published BGS result is wrong. It is not a
published-paper replication, shock/counterfactual replication, active-CBL
repair, full-54/full Section 5 truth, or unique BGS truth claim.

## What Was Matched

| surface item | D139A result |
| --- | --- |
| B16 pydsge YAML | package-local copy from D115-B5/B16 |
| B16 data | package-local copy, 186-row pydsge-loaded window |
| pydsge prior dimension | 45 |
| Dynare estimated dimension | 45 prior-definition rows |
| observables | 11 matched observables |
| D76 mode vs B16 mode | identical 45-vector, max absolute difference `0.0` |
| Dynare `.mod` route | package-local patch from D76 matched-H replay |
| B16 deltas applied to Dynare | two capital-shock convention terms plus `rho_z=0.9676`, `rho_g=0.993`, `rho_gz=0.5` |

## Objective Accounting

Primary passed row: `d139a_m`, the B16 raw/mode surface.

| component | value |
| --- | ---: |
| pydsge raw `lprob` | -992.0206707582074 |
| pydsge `llike` | -952.7910998947327 |
| pydsge `lprior` | -39.22957086347467 |
| Dynare objective | -993.8438 |
| Dynare prior | -40.9992138930474 |
| Dynare implied likelihood | -952.8445861069526 |
| pydsge raw minus Dynare objective | 1.8231292417925715 |
| likelihood residual | 0.05348621221992289 |
| prior-normalization residual | 1.7696430295727268 |

Classification:

```text
D139A_SAME_SURFACE_OBJECTIVE_ACCOUNTING_NEAR_D76_BRIDGE_SCALE
```

This reproduces the D76 accounting pattern: the likelihood is essentially
bridged, while the remaining about-two-log-unit objective difference is the
known prior-normalization/accounting gap.

## Important Limits

The B16 posterior backend-best transformed point was also converted to a raw
vector and tested as `d139a_b`, but that stronger point did not produce a
usable Dynare initial objective in this bounded replay. That does not invalidate
the D139A pass, because the first goal is same-surface replication at the
Dynare-compatible B16 raw/mode surface. It remains a stronger-surface gap for
future work if a Dynare replay of the HDF backend-best point is needed.

## Artifacts

| artifact | path |
| --- | --- |
| result JSON | `run/d139a_same_surface_replication_gate_result.json` |
| mapping table | `run/same_surface_mapping_table.tsv` |
| mode compatibility table | `run/mode_compatibility_table.tsv` |
| pydsge accounting | `run/pydsge_component_accounting.tsv` |
| Dynare replay summary | `run/dynare_replay_summary.tsv` |
| objective accounting | `run/objective_accounting.tsv` |
| mode replay `.mod` | `local_inputs/d139a_m.mod` |
| backend-best replay `.mod` | `local_inputs/d139a_b.mod` |
| backend-best raw mode | `local_inputs/d139a_b16_backend_best_raw_mode.mat` |

## Nonclaims

```text
No published-result challenge.
No claim that the published BGS paper is wrong.
No active lamb_cbl repair.
No full-54 or full Section 5 truth.
No posterior moments or economic interpretation.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
```

## Next Frontier

```text
D139B_PUBLISHED_RESULT_CHALLENGE_GATE_ONLY_AFTER_CLAIM_TARGET_SELECTION
```

D139B may now run as the second sequential goal, but it must still use the
high bar in the D139B plan: name the exact published claim, rule out local
implementation/data/prior/sampler/measurement/normalization alternatives, and
avoid any accusation if the current evidence only supports
`published_claim_unverified_under_current_reconstruction`.
