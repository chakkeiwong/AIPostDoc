# D429 Phase 10 Subplan: Hostile Review And Final Audit

Status: `COMPLETE_BLOCKER_CERTIFIED_FINAL_AUDIT`

## Phase Objective

Run hostile final review and decide whether the D429 endpoint is a final pass
or a blocker-certified package.

## Entry Conditions

- Phase 09 final report PDF and text extract exist.
- All prior phase results are available.

## Required Artifacts

- hostile Codex review.
- Claude read-only final review or unavailability/fallback record.
- final audit matrix.
- final pass/blocker verdict.
- final handoff.

## Required Checks/Reviews

- NC/no-overclaim scan.
- source/code/result consistency audit.
- final PDF readback.
- Claude review of final verdict bundle, max five repair rounds.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the final package be submitted as final BGS replication, or only as blocker-certified reconstruction? |
| Baseline/comparator | Phase 09 final report and Phases 00--08 results. |
| Primary criterion | Either all final gates pass, or every remaining lane has a true blocker certificate and no unsupported claim remains. |
| Veto diagnostics | Unresolved safe frontier hidden; final goal marked complete because budget/time ended; Claude/Codex disagreement not repaired. |
| Explanatory diagnostics | Review findings, phrase scans, build metadata. |
| Not concluded | Anything explicitly listed as nonclaim. |

## Forbidden Claims/Actions

- No final-BGS pass if any required final gate fails.
- No treating Claude agreement as scientific proof.
- No publication/submission action without PI direction.

## Exact Next-Phase Handoff Conditions

There is no next phase. Write final status and human decision if needed.

## Stop Conditions

Stop if review does not converge after five rounds or if a human decision is
required to choose between final target classes.

## End-Of-Subplan Requirements

Run required checks, write final audit, preserve review trail, and produce final
visible handoff.
