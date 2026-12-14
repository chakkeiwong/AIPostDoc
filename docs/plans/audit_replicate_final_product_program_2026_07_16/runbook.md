# Audit-Replicate Final Product Visible Execution Runbook

Date: 2026-07-16  
Status: `COMPLETE_EXECUTION_RUNBOOK`

## Role Contract

Codex is supervisor and executor. Claude may review bounded material artifacts
read-only; Claude is not execution or authorization authority. Execution stays
visible in the current goal and uses no detached supervisor, nested Codex,
background phase runner, or copied-workspace implementation.

## Program

- Master program:
  `docs/plans/audit_replicate_final_product_program_2026_07_16.md`
- Gap ledger:
  `docs/AIpostdoc/audit_replicate_controller/mission_gap_backlog.json`
- Execution ledger:
  `docs/plans/audit_replicate_final_product_program_2026_07_16/execution_ledger.md`
- Stop handoff:
  `docs/plans/audit_replicate_final_product_program_2026_07_16/stop_handoff.md`

## Program State Machine

Execute P0 through P7 in order. Each phase uses:

1. `PRECHECK`: read the subplan, verify prior result and worktree scope, record
   the skeptical audit in the ledger.
2. `EXECUTE_MINIMAL`: run the smallest check or implementation that answers the
   phase question.
3. `ASSESS`: compare actual artifacts against the primary criterion and vetoes.
4. `REPAIR`: patch a focused defect and rerun focused checks while the question,
   comparator, and promotion criterion remain fixed.
5. `REVIEW`: use independent read-only review only for material architecture,
   mathematical, scientific-verdict, or final-claim decisions.
6. `RESULT`: write the required consolidated result with decision table, run
   manifest, uncertainty, and post-run red team.
7. `ADVANCE`: confirm the next phase entry conditions or write the stop handoff.

## Quiet Command Rule

Commands expected to produce large output must write full logs under
`/tmp/audit_replicate_final_product/`. Preserve only bounded summaries in the
execution ledger. Logs are diagnostics, not promotion evidence.

## Phase Gates

| Phase | Entry | Pass gate | Repairable failures | True stops |
| --- | --- | --- | --- | --- |
| P0 | live mission backlog and accepted prior refactor | baseline classifications and architecture map answer all nine controller gaps | stale counts, missing tests, ambiguous ownership | overlapping other-lane mutation |
| P1 | P0 pass | default tests green and Milestone 14 claims match tracked replayability | test fixture/order defect, documentation overclaim | required raw artifact unavailable and claim cannot be narrowed honestly |
| P2 | P1 pass | typed recipe plus real adapters produce nonempty provenance-bound stage artifacts in focused tests | schema, path, validation, candidate-ranking defects | scientific contract requires unreviewed arbitrary execution |
| P3 | P2 pass | paper/corpus/output CLI and resume reconstruct adapters without manual registry/state mutation | CLI, manifest persistence, idempotency defects | destructive or unbounded execution becomes necessary |
| P4 | P3 pass | HP source/recipe/candidate/runtime contract is source-grounded and not a completed-package replay | missing source anchors, wrong comparator, insufficient veto | source is insufficient after bounded search or pilot is not genuinely fresh |
| P5 | P4 pass | fresh HP run reaches close, passes mathematical/numerical vetoes, survives injected restart, and writes reader/code package | implementation, recipe, report, restart defects | evidence contract must change after target results are seen |
| P6 | P5 pass | each Aguiar gap closes or receives a source-grounded true blocker plus best reconstruction verdict | search, provenance, derivation, local analysis defect | private/paywalled/author contact, new third-party runtime, empirical-data authority |
| P7 | P5 and P6 terminal | all controller gaps closed, package/install surface verified, mission truth updated | packaging, docs, validator, test defects | publication, commit/push, or unsupported promotion requested |

## Plain-Language Scientific Gate

Every result must state the published target, computed object, and comparison
separately. Use `correct relative to the stated target`, `wrong relative to the
stated target`, `unsupported`, `not checked`, `heuristic only`, or
`true_blocked_with_best_reconstruction` rather than evasive language. A
successful command is engineering evidence, not scientific validity.

## Review Rule

Material plan, architecture, HP scientific result, Aguiar verdict, and final
close may receive one bounded read-only review. A concrete finding triggers a
focused repair and another review. Reviewer silence or transport failure is
recorded and does not erase local evidence; safe independent work continues.

## Final Handoff

The P7 result must name:

- final product command and installed-package surface;
- all checks actually run;
- HP pilot result and report/code package;
- gap ledger statuses;
- Aguiar closed and true-blocked items;
- remaining limitations and strongest alternative explanation;
- actions not performed, including commit/push and publication.
