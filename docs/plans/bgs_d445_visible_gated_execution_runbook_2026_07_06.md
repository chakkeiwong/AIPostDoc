# D445 Visible Gated Execution Runbook

Date: 2026-07-06

## Status

`ACTIVE_VISIBLE_EXECUTION_RUNBOOK`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only.

This runbook does not launch detached agents. Execution remains visible in the
current conversation.

## Program

Master program:

- `docs/plans/bgs_d445_final_committee_closure_master_program_2026_07_06.md`

Execution ledger:

- `docs/plans/bgs_d445_visible_execution_ledger_2026_07_06.md`

Stop handoff:

- `docs/plans/bgs_d445_visible_stop_handoff_2026_07_06.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 0 | Closure Matrix And Snapshot Setup | `docs/plans/bgs_d445_phase_00_closure_matrix_subplan_2026_07_06.md` | `docs/plans/bgs_d445_phase_00_closure_matrix_result_2026_07_06.md` |
| 1 | Report Body Verdict Rewrite | `docs/plans/bgs_d445_phase_01_report_body_rewrite_subplan_2026_07_06.md` | `docs/plans/bgs_d445_phase_01_report_body_rewrite_result_2026_07_06.md` |
| 2 | PDF Build And No-Overclaim Audit | `docs/plans/bgs_d445_phase_02_pdf_audit_subplan_2026_07_06.md` | `docs/plans/bgs_d445_phase_02_pdf_audit_result_2026_07_06.md` |
| 3 | Final Review And Senior-PI Readout | `docs/plans/bgs_d445_phase_03_final_review_subplan_2026_07_06.md` | `docs/plans/bgs_d445_phase_03_final_review_result_2026_07_06.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the D444 report be upgraded into a D445 committee-readable restricted reconstruction report with all seven remaining document gaps closed under correct claim classes? |
| Baseline/comparator | D444 report and D444/D445 plan evidence. |
| Primary pass criterion | Rebuilt D445 PDF contains the closure matrix and final verdict, and no-overclaim audit passes. |
| Veto diagnostics | Forbidden overclaims, missing body delta, build failure, or unresolved contradiction in final verdict. |
| Not concluded | Full BGS replication, exact Appendix I--L replication, publication-grade posterior convergence, exact OBC validation, paper-error proof. |

## Skeptical Plan Audit

D445 passes the pre-execution audit because the report body, not artifact
count, is the promotion target. The phase checks explicitly veto proxy
promotion and final full-BGS overclaims.

## Human-Required Stop Conditions

Stop if continuing would require source model/data edits, private credentials,
new external retrieval, destructive git operations, or a scientific direction
change not authorized by the current D445 scope.
