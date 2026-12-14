# D446 Visible Gated Execution Runbook

Date: 2026-07-06

## Status

`DRAFT_VISIBLE_EXECUTION_RUNBOOK`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only. Claude cannot authorize human, runtime,
model-file, publication, or scientific-claim boundaries.

This runbook keeps execution visible in the current conversation. It does not
launch detached agents, background supervisors, `codex exec`, `setsid`, `nohup`,
or copied-workspace execution.

## Quiet Visible Execution Pattern

For commands that may produce large stdout/stderr, predeclare log paths, redirect
full output to logs, and print only bounded summaries. Logs and structured
artifacts must be preserved in the phase work directory. Excessive stdout/stderr
is an execution-flow defect and must be repaired by quieter command structure.

## Program

Master program:

- `docs/plans/bgs_d446_remaining_gap_closure_master_program_2026_07_06.md`

Reviewed plan artifacts:

- `docs/reviews/bgs_d446_master_program_review_bundle_2026_07_06.md`

Execution ledger:

- `docs/plans/bgs_d446_visible_execution_ledger_2026_07_06.md`

Stop handoff:

- `docs/plans/bgs_d446_visible_stop_handoff_2026_07_06.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Scope Freeze And Controller Setup | `docs/plans/bgs_d446_phase_00_scope_freeze_subplan_2026_07_06.md` | `docs/plans/bgs_d446_phase_00_scope_freeze_result_2026_07_06.md` |
| 01 | Final Surface Authority | `docs/plans/bgs_d446_phase_01_final_surface_authority_subplan_2026_07_06.md` | `docs/plans/bgs_d446_phase_01_final_surface_authority_result_2026_07_06.md` |
| 02 | Posterior Standard | `docs/plans/bgs_d446_phase_02_posterior_standard_subplan_2026_07_06.md` | `docs/plans/bgs_d446_phase_02_posterior_standard_result_2026_07_06.md` |
| 03 | Synthetic Validation And Ridge | `docs/plans/bgs_d446_phase_03_synthetic_ridge_subplan_2026_07_06.md` | `docs/plans/bgs_d446_phase_03_synthetic_ridge_result_2026_07_06.md` |
| 04 | Fresh-Student Regeneration Route | `docs/plans/bgs_d446_phase_04_fresh_student_regeneration_subplan_2026_07_06.md` | `docs/plans/bgs_d446_phase_04_fresh_student_regeneration_result_2026_07_06.md` |
| 05 | Published-Results Dossier | `docs/plans/bgs_d446_phase_05_published_results_dossier_subplan_2026_07_06.md` | `docs/plans/bgs_d446_phase_05_published_results_dossier_result_2026_07_06.md` |
| 06 | Final Report Integration And Review | `docs/plans/bgs_d446_phase_06_final_report_integration_subplan_2026_07_06.md` | `docs/plans/bgs_d446_phase_06_final_report_integration_result_2026_07_06.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the five remaining D445 gaps be closed or true-blocked without reopening scientifically closed lanes? |
| Baseline/comparator | D445 cleaned gap list, D445 report, D266-D445 evidence packets, official RES source artifacts already captured. |
| Primary pass criterion | All five remaining gaps have positive closure or true blocker artifacts and final report-body statuses. |
| Veto diagnostics | Wrong-surface evidence transfer, closed-lane reopening, artifact-only progress, missing stop conditions, unsupported overclaims, unapproved source edits or runtime. |
| Explanatory diagnostics | Phase ledgers, review verdicts, runtime logs, comparison rows, PDF/text checks. |
| Not concluded | Final full-BGS replication, paper-error proof, exact OBC validation, exact Appendix I-L same-object replication, publication-grade posterior convergence unless gates pass. |
| Artifacts | D446 plans, ledger, phase artifacts, reviews, final PDF/readout or stop handoff. |

## Default And Assumption Audit

See the master program. The controlling assumption is that the D445 cleaned gap
list is authoritative until new source-backed evidence appears.

## Visible Budget Frontier

No budget-frontier stop is active by default. A budget frontier becomes valid
only if it is explicitly recorded in the visible execution ledger before a phase
begins, with wall-clock or runtime limit, covered phase/subnode, required close
artifact, and remaining-node handoff requirements. Without that ledger entry,
budget frontier is not a valid reason to stop.

## Skeptical Plan Audit

Before every phase, Codex must check wrong baselines, proxy metrics, missing stop
conditions, unfair comparisons, hidden assumptions, stale context, environment
mismatches, and commands whose artifacts would not answer the phase question.
If a flaw is found, patch the phase plan or write a blocker before running.

## Visible State Machine

For each phase:

1. `PRECHECK`: read the subplan, confirm prerequisites, restate evidence
   contract, append ledger entry.
2. `EXECUTE_MINIMAL`: run only commands justified by the subplan and evidence
   contract.
3. `ASSESS_GATE`: compare outputs to primary criterion and veto diagnostics;
   write the phase result.
4. `PASS_REVIEW`: use Claude review gate for material phase results when
   available; use Codex fallback if Claude is unavailable or disclosure-blocked.
5. `REPAIR_LOOP`: patch fixable findings visibly, rerun focused checks, and
   stop after five review rounds for the same blocker.
6. `ADVANCE_OR_STOP`: advance only after phase gate passes; stop only for true
   blocker, human-required boundary, convergence failure, or predeclared budget
   frontier.

## Claude Review Gate

Use the project-local guide:

`/home/chakwong/python/claudecodex/docs/claude-review-gate-agent-guide.md`

Use compact bundles in `docs/reviews/`. Do not send whole files or private
workspace dumps. If Claude probe fails, record reviewer unavailability and use
fresh Codex read-only review if independent safe work remains.

## Human-Required Stop Conditions

Stop if continuing would require private credentials, package installation,
source YAML/data/model edits, destructive git operations, publishing,
changing pass/fail criteria after seeing results, or a scientific direction
choice not authorized by the master program.

## Final Visible Handoff

When execution completes or stops, write final phase reached, result artifacts,
review trail, checks actually run, unresolved blockers, nonclaims, and safest
next human decision if any.
