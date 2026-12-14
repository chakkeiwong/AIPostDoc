# D170 Committee-Submission Status Readout

Date: 2026-06-29

## Verdict

```text
D170_COMMITTEE_SUBMISSION_STILL_BLOCKED_WITH_EXACT_GATE_LEDGER
```

D170 made real progress on the committee blockers, but it did not produce a
committee-submission final report. The correct result is a sharper blocked
state with preserved code/data evidence.

## Six Gate Ledger After D170

| gate | D170 status | what changed | next source-backed node |
| --- | --- | --- | --- |
| full-path exact OBC comparator | open, route nominated | D170-C nominates pydsge-internal full-path official-mask replay; zero accepted BGS Dynare/OccBin comparator exists despite 175 historical candidates | D171/D172 transition-by-transition pydsge full-path exactness ledger |
| official effect-size validation | blocked | still downstream of full-path exact-OBC gate | only rerun effect-size validation after whole-path exactness passes |
| final candidate model decision | open | restricted B16 remains leading current candidate, but active-liquidity/full-surface decision is not settled | candidate-decision chapter/table: restricted B16 accepted-with-nonclaims vs reopen active-CBL H2/H6/H7 |
| publication-grade posterior evidence | open | D143 diagnostic posterior evidence remains useful but not publication-grade economic interpretation | posterior publication gate ladder and, if authorized, multi-chain/economic-moment package |
| independent regeneration pipeline | blocked | D143 extraction/simulation blocker remains; D170 did not rerun that lane | continue finite-location/source-domain repair from D144-D152/D143 |
| independent synthetic/known-truth validation | narrowed but blocked | new D170-B pydsge known-truth generation/evaluation passes; Dynare ingests synthetic CSV, but likelihood parity is blocked by about `291.9455` log units | synthetic likelihood accounting residual audit before recovery tests |

## What Is New

### Synthetic Known-Truth Gate

D170-B created a real known-truth synthetic preflight:

- package-local synthetic CSV generated from restricted B16;
- known parameter vector preserved in `run/d170_synthetic_true_parameter_vector.tsv`;
- pydsge finite simulation and observation generation passed;
- pydsge likelihood at the known vector: `277.41233655991186`;
- Dynare parsed and ingested the same synthetic CSV and printed an objective;
- corrected Dynare prior accounting matches D139A: `-40.9992138930474`;
- Dynare implied likelihood: `-14.533186106952606`;
- cross-implementation synthetic likelihood residual: `291.94552266686446`.

This is not validation, but it is no longer an empty blocker. The next issue is
precise: synthetic likelihood accounting parity is blocked.

### Full-Path OBC Comparator Gate

D170-C audited the comparator routes:

- D153-D167 event-level pydsge exactness evidence is source-timing faithful;
- D157 reports `164` zero-exact-candidate flag events across finite full-path
  horizon rows;
- zero historical BGS-like Dynare/OccBin candidates are accepted as current
  comparators.

The next route is pydsge-internal full-path official-mask replay with a
transition-by-transition exactness ledger. Dynare/OccBin is a later revival
project, not the immediate route.

## Current Reading Copy

The latest human-readable monograph remains:

`docs/AIpostdoc/thesis_snapshots/bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29/bgs_human_derivation_monograph_d168.pdf`

D170 does not refresh this PDF because the scientific gates remain blocked.
Refreshing the committee PDF now would risk hiding unresolved evidence gaps in
prose.

## Preserved D170 Artifacts

| artifact | path |
| --- | --- |
| D170 plan | `docs/plans/bgs_d170_committee_submission_blocker_closure_plan_2026_06_29.md` |
| six-gate feasibility result | `run/d170_six_gate_feasibility_triage_result.json` |
| synthetic known-truth result | `run/d170_synthetic_known_truth_preflight_result.json` |
| synthetic CSV | `local_inputs/BGS_synthetic_known_truth_d170_b16_zero_shock.csv` |
| synthetic Dynare replay | `local_inputs/d170_b16_synthetic_dynare_replay.mod` |
| full-path OBC feasibility result | `run/d170_full_path_obc_feasibility_result.json` |
| full-path route decision | `run/d170_full_path_obc_route_decision.tsv` |

## Nonclaims

- No committee-submission readiness.
- No final BGS truth.
- No publication-grade synthetic-data validation.
- No publication-grade posterior/economic-moment claim.
- No independent regeneration pipeline.
- No full-path exact-OBC validation.
- No official effect-size validation.
- No published-paper-error accusation.
- No source YAML/data/model edit.
