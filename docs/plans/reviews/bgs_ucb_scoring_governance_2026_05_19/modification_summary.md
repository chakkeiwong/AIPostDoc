# BGS UCB Scoring Governance Modification Summary

Date: 2026-05-19
Target class: `plan_governance`

## Purpose

This governance-only change records and enforces the design decision that high-value branches in
the BGS AI-postdoc MCTS controller must include epistemic frontier value, not only exploitation
value. The goal is to prevent long runs from drilling repeatedly into the same familiar area while
underexploring uncertain branches that may change the research tree.

## Files Modified

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_4_corrected_annotated_model_spec_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_5_dynare_prototype_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`
- `docs/AIpostdoc/learning_notes/forensic_model_tree_search_notes_2026-05-15.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`

## Governance Added

The canonical thesis governance now defines:

- ordinal `0-3` score fields for exploitation, evidence, cost, and risk;
- capped epistemic exploration bonus;
- UCB-like visit-count bonus;
- one-sentence justification requirement for every score field;
- hard caps for unavailable evidence, high overclaim risk, and high local-completion risk;
- anti-drilling law:
  - no chapter/problem family above 40 percent of controller ticks without a concentration
    certificate;
  - at least 25 percent of serious-run ticks for safe underexplored nodes with plausible chapter
    value;
  - frontier recomputation and an exploration pick every five ticks unless unsafe;
  - repeated non-improving nodes must split, prune, or park precisely;
- serious-run guidance: about 100 controller ticks for a serious overnight BGS run;
- stop-certificate distinction: `budget_exhausted_frontier_open` is not safe frontier exhaustion.

## Review Questions For Claude

Claude should inspect the actual files and answer:

1. Do the governing files now define high-value branch selection with both exploitation and
   epistemic exploration value?
2. Are score fields concrete enough to guide future execution and audit?
3. Do the master/subplans inherit the canonical scoring law rather than creating conflicting local
   formulas?
4. Do Phase 9 and Phase 10 require recording/auditing enough score and anti-drilling evidence?
5. Does the change preserve target-class and file-role boundaries?
6. Are learning notes protected from recursive full-controller requirements while still recording
   the lesson?
7. Is a 100-controller-tick serious overnight run now governed as budget exhaustion rather than
   frontier exhaustion?

## Acceptance Standard

Accept if the modified plan set prevents the known failure mode:

```text
locally valuable but over-concentrated search that ignores safe high-uncertainty frontier nodes.
```

Reject only for role-scoped plan-governance defects, such as missing canonical scoring law,
conflicting formulas, no anti-drilling audit path, no serious-run stop distinction, or unsupported
execution claims. Do not reject merely because learning notes adopt governance by reference instead
of carrying full controller law.
