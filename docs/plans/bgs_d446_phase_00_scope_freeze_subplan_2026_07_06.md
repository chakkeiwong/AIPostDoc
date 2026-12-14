# D446 Phase 00 Subplan: Scope Freeze And Controller Setup

## Phase Objective

Freeze the cleaned D445 gap list as the controlling D446 target, create the
D446 work directory, ledger, and closure matrix, and verify that closed lanes
are not being treated as ordinary open gaps.

## Entry Conditions

Inherited from the D446 master program. D445 PDF and cleaned remaining-gap memo
exist. No scientific runtime or report-body claim may start before this phase
passes.

## Required Artifacts

- Work directory:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d446_remaining_gap_closure_2026_07_06/`
- Canonical D446 gap matrix:
  `.../d446_remaining_gap_closure_matrix.md`
- Execution ledger:
  `docs/plans/bgs_d446_visible_execution_ledger_2026_07_06.md`
- Review bundle:
  `docs/reviews/bgs_d446_master_program_review_bundle_2026_07_06.md`

## Required Checks/Tests/Reviews

- Local check that the D445 cleanup memo lists exactly five remaining gaps.
- Local check that D446 master and runbook refer to exactly those five open
  gaps.
- Claude read-only plan review through the review gate if available; Codex
  read-only fallback if Claude is unavailable or disclosure-blocked.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is D446 targeting the cleaned five-gap problem rather than the older conservative blocker list? |
| Baseline/comparator | D445 cleanup memo and D445 final PDF/text extract. |
| Primary pass criterion | D446 matrix contains five open gaps and three removed-from-open-list items, and the master/runbook stop rules prevent false early stop and false reopening. |
| Veto diagnostics | Any ordinary open-gap treatment of exact OBC validation, Appendix I--L exact same-object replication, or restricted pydsge-Dynare matching; missing review fallback; missing stop conditions. |
| Explanatory diagnostics | Grep hits, review verdict, ledger entry. |
| Not concluded | No scientific gap closure, no final BGS claim, no runtime result. |
| Artifact | Phase 00 result and D446 matrix. |

## Forbidden Claims/Actions

- Do not claim any of the five scientific gaps closed in Phase 00.
- Do not edit source YAML/data/model files.
- Do not run posterior, Dynare, or pydsge diagnostics in Phase 00.
- Do not send whole private files to Claude; use a compact review bundle.

## Exact Next-Phase Handoff Conditions

Phase 01 may start only after:

1. D446 matrix exists;
2. visible ledger exists;
3. master/runbook/subplans pass local structural checks;
4. Claude or fallback Codex review has no blocking findings, or fixable findings
   have been patched.

## Stop Conditions

Stop only if the D445 cleanup memo is missing, if the cleaned gap list cannot be
reconciled with the master program without a senior-PI scientific decision, or
if five review/repair rounds fail to converge on the scope controls.
