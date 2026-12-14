# D429 Phase 00 Subplan: Final Target Contract

Status: `LAUNCHABLE_WITH_CODEX_FALLBACK_REVIEW`

## Phase Objective

Write the target contract that separates final BGS replication, restricted
committee submission, and blocker-package closure.

## Entry Conditions

- D428 restricted committee-submission report exists.
- D429 master program exists.
- Claude review-gate availability has been probed or Codex fallback review is
  recorded.

Current review state: Claude review is unavailable for this gate after a
review-gate approval timeout and a direct worker probe timeout. The Codex
hostile fallback review is recorded in the D429 ledger.

## Required Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase00_final_target_contract.md`
- phase result in the same directory.
- refreshed Phase 01 subplan if target definitions change.

## Required Checks/Reviews

- Local consistency check against D428 report verdict and master program.
- Claude read-only review of the target contract, or Codex hostile review if
  Claude is unavailable.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What exact target is D429 trying to finish? |
| Baseline/comparator | D428 restricted report and D423/D428 blocker/nonclaim language. |
| Primary criterion | The contract lists final-code gate, final-doc gate, allowed restricted claims, final-replication claims, and blocker-package closure conditions. |
| Veto diagnostics | Contract allows final-BGS claim without final surface/code/posterior/published-result evidence; contract treats OBC nonclaim as ordinary open task without new object. |
| Explanatory diagnostics | Phrase scans and claim ladder comparison. |
| Not concluded | No code correctness, no runtime readiness, no final report pass. |

## Forbidden Claims/Actions

- No final-BGS replication claim.
- No runtime launch.
- No source YAML/data/model edits.
- No publication or paper-error accusation.

## Exact Next-Phase Handoff Conditions

Phase 01 may start only when the target contract identifies what code artifacts
must be frozen and tracked.

## Stop Conditions

Stop if the target cannot be defined without a senior-PI decision, or if review
does not converge after five rounds.

## End-Of-Subplan Requirements

Run local checks, write phase result, draft or refresh Phase 01, review Phase
01 for consistency, correctness, feasibility, artifact coverage, and boundary
safety.
