# Claude Final Review Prompt Round 01

We are in `/home/chakwong/python/DynareMCP`.

Review target class: `full_master_subplan_stop_reasonableness_governance`.

Review the actual modified files:

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_stop_reasonableness_drift_guard_revision_plan_2026-05-19.md`

Also inspect the learning notes:

- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/forensic_model_tree_search_notes_2026-05-15.md`

Task:

Audit whether the modified master program and subplans implement the accepted
stop-reasonableness and master-goal drift guard.

Claude has hard veto power inside this target class. Reject if the modified plan set still allows:

- stopping while a safe concrete next operation exists;
- treating honest under-spend as valid closeout;
- treating `budget_not_honestly_spent` as final success when safe frontier remains;
- Phase 10 synthesis without `controller_stop_validity_and_master_drift`;
- local artifact optimization without split/switch/prune/continue response;
- summary-only "next best move" handoff;
- Claude artifact-quality acceptance to substitute for controller-stop acceptance;
- recursive full-controller requirements on learning notes or review records;
- summary-level rather than file-level review.

Required review shape:

1. Return exactly one of `ACCEPT` or `REJECT`.
2. Give a file-by-file compliance table with one row per modified governing file.
3. Columns must cover:
   - stop-reasonableness guard present/inherited;
   - `stopping_is_invalid_until_proven_valid`;
   - `invalid_premature_under_spend`;
   - `controller_stop_validity_and_master_drift`;
   - concrete allowed actions `continue_current_node`, `split_node`,
     `switch_to_higher_value_node`, `valid_stop`;
   - master-drift delta checks;
   - summary-only next-move handoff rejected;
   - artifact-quality acceptance not stop validity;
   - role-scoped protection;
   - verdict;
   - citation lines.
4. If rejected, provide exact required patches with file and line citations.
