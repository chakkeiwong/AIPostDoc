# Final Convergence Report: BGS Substantive Work Budget Revision

Date: 2026-05-19
Status: ACCEPTED by Claude Code final file-level review
Final target class: `substantive_work_budget_governance`

## Failure Addressed

This revision addresses the UCB150 atomized tick / packet-row substitution failure. The UCB150 run
improved over UCB100 by requiring artifact-producing tick rows, but it still allowed a compact node
packet to be sliced into many rows and counted as many budget units. That made a short,
schema-conformant packet batch look like a serious overnight postdoc run.

The root governance error was treating `tick_row` as the serious-run budget unit. The revised law
makes `research_operation` the budget unit and treats tick rows as subordinate evidence.

## Files Changed

Governance plans:

- `docs/plans/dynaremcp_bgs_substantive_work_budget_revision_plan_2026-05-19.md`
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

Learning notes:

- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/forensic_model_tree_search_notes_2026-05-15.md`

Review records:

- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/round_01_claude_plan_review.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/round_01_codex_plan_response.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/round_01_plan_close.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/round_02_claude_plan_review.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/round_02_codex_plan_response.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/round_02_plan_close.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/final_round_01_claude_review.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/final_round_01_codex_response.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/final_round_01_close.md`
- `docs/plans/reviews/bgs_substantive_work_budget_revision_2026_05_19/final_convergence_report.md`

## Governance Changes

Canonical law:

- Added `Canonical Research-Operation Budget Law`.
- Defined `research_operation_manifest` as the serious-run budget ledger.
- Made `tick_row` subordinate evidence.
- Added operation schema and allowed operation types.
- Forbid packet-row substitution.
- Made elapsed wall-clock time subordinate evidence only.
- Required deterministic demotion to `atomized_packet_batch`, `substance_shortfall`, or
  `budget_not_honestly_spent` when operation evidence is thin, atomized, or not honestly spent.
- Required `research_depth_and_duration` or `postdoc_substance` review for serious-run completion.

Master program:

- Added UCB150 as a named regression test.
- Rejected `6 node packets * 25 packet rows = 150 ticks` as serious-run proof unless rows map to
  distinct sustained operations.
- Replaced legacy tick-budget wording with operation-budget governance.

Phase 9:

- Requires operation manifests, operation-to-tick mapping, invalid/atomized operation counts, and
  packet-row-substitution checks.
- Records depth/substance review separately from honest-label review.

Phase 10a:

- Serious runs now declare operation budgets.
- Compact packet tables count as one operation by default.
- Thin/atomized operation evidence triggers demotion rather than frontier-open success.

Phase 10 and monograph plan:

- Final synthesis must inspect operation manifests before using a run as chapter evidence.
- No thesis-useful chapter/package claim is allowed without reviewed operations and
  chapter-package readiness criteria.
- Tick rows, packet rows, elapsed time, clean manifests, and honest labels are insufficient by
  themselves.

Consistency audit:

- Rejects fake UCB100 accounting and UCB150 packet-row substitution.
- Requires tool-design harvesting for a future operation-manifest validator and regression
  fixture.

## Claude Review History

Plan review:

- Round 01: REJECT. Claude required wall-clock non-substitution, deterministic demotion, a stronger
  Phase 10 chapter gate, necessary-but-insufficient ledger language, and honest-label
  insufficiency.
- Round 02: ACCEPT after plan patch.

Final file-level review:

- Round 01: ACCEPT. Claude found no remaining hard-veto issues in the modified governing files.

## Remaining Risks

- This is still document-level governance until an orchestrator or MCP validates operation
  manifests mechanically.
- Wall-clock evidence remains useful but dangerous; future runs must not stretch time without
  operations.
- A future agent can still create weak operation stubs unless Claude or a validator audits actual
  source/proof/diagnostic/chapter work.

## Recommended Next Execution Prompt

Run the next BGS AI-postdoc execution under the accepted research-operation budget law. The prompt
should declare an operation budget rather than only a tick budget, require a
`research_operation_manifest`, keep tick rows subordinate, require `research_depth_and_duration` or
`postdoc_substance` Claude review, and forbid `budget_exhausted_frontier_open` unless operation
evidence honestly supports the declared budget.

## Stop

Stop before commit/push. No source code, pydsge, monograph regeneration, cloning, package
installation, or BGS research execution was performed in this governance revision.
