# Final Convergence Report: BGS UCB Scoring Governance

Date: 2026-05-19
Target class: `plan_governance`

## Status

```text
status: accepted
claude_rounds: 1
final_verdict: ACCEPT
```

## Governance Failure Addressed

The previous MCTS/chapter-completion governance defined high-value nodes too loosely. A future
agent could spend a long run drilling the same familiar, tractable chapter family while ignoring
safe high-uncertainty frontier nodes. This change makes high-value branch selection auditable.

## Files Changed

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

## Scoring Governance Added

- Canonical ordinal `0-3` score fields:
  `thesis_value`, `chapter_completion_impact`, `dependency_unlock`, `mod_candidate_unlock`,
  `uncertainty_reduction`, `evidence_availability`, `expected_cost`, `overclaim_risk`, and
  `local_completion_risk`.
- Capped epistemic exploration bonus from underexplored-node, world-count, stale-node, novelty,
  and expected-pruning-power subscores.
- UCB-like visit-count bonus using `parent_visits` and `node_visits`.
- Required `raw_value`, `ucb_bonus`, `selection_score`, visit counts, and one-sentence
  justification for every numeric score.
- Hard guards for unavailable evidence, high overclaim risk, and high local-completion risk.

## Anti-Drilling Governance Added

- No chapter/problem family may exceed 40 percent of controller ticks without a concentration
  certificate.
- At least 25 percent of serious-run ticks must target safe underexplored nodes with plausible
  chapter value unless all such nodes are unsafe.
- Every five controller ticks, the frontier must be recomputed and at least one exploration pick
  made unless no safe high-uncertainty candidate remains.
- Nodes that repeatedly fail to improve chapter readiness, `.mod` badge evidence, hypothesis
  pruning, or tool-design requirements must split, prune, or park precisely.

## Serious-Run Budget Law

The governing plans now state that a serious overnight BGS run should normally use about 100
controller ticks. Budget exhaustion is not frontier exhaustion. If safe high-value nodes remain,
the stop certificate must say `budget_exhausted_frontier_open` and list the next frontier.

## Claude Review

Claude Code was run as:

```bash
claude -p --model claude-opus-4-7 --effort max '<plan_governance review prompt>'
```

Claude accepted the changes in round 1 and found no file-level blockers.

## Remaining Risks

- The scorecard is still document-level governance. It should become a machine-readable
  orchestrator/MCP schema so missing score justifications, concentration violations, skipped
  exploration picks, and weak stop certificates can be rejected automatically.
- Numeric scores remain ordinal judgments. The one-sentence justification requirement is essential
  to prevent fake precision.

## Recommended Next Execution Prompt

Use the 100-controller-tick overnight prompt in the user-facing response after this convergence
report. The prompt should continue from
`docs/FullRealLifeCaseStudy/09_review_loops/overnight_chapter_mcts_2026_05_18/stop_certificate.md`,
use the canonical scoring law, enforce anti-drilling, and assemble the strongest honest Phase 10
artifact at budget exhaustion.
