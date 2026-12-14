Target class: ai_postdoc_master_program_behavior_controller_execution_review

Complete the review in this response. Your first non-whitespace token must be ACCEPT or REJECT.

Use plain text inspection only. Do not use a paginated/document reader and do not pass any `pages`
parameter. Use filesystem text reads or targeted searches such as `sed -n`, `rg`, or equivalent.
If you cannot inspect the files after using plain text inspection, return REJECT and name the
inspection blocker.

Inspect these controller files:
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/audit_grounding_review_template.md
docs/AIpostdoc/templates/scholarly_exposition_review_template.md
docs/AIpostdoc/templates/reader_facing_exposition_gate_template.md
docs/AIpostdoc/templates/ai_postdoc_regression_fixture_template.md
docs/AIpostdoc/templates/skill_controller_failure_report_template.md
docs/AIpostdoc/templates/ai_postdoc_mcp_usage_manifest_template.md
docs/AIpostdoc/templates/snapshot08_authorization_gate_template.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md

Inspect these regression fixtures as text:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex

Reject if execution still allows:
- local BGS repair to displace AI-PostDoc capability building;
- Snapshot 08 before micro-gated controller acceptance and authorization;
- audit metadata to pollute reader-facing chapters;
- file/PDF/review completion to count as AI-PostDoc progress;
- no unseen-paper benchmark;
- no skill/controller artifact;
- no MCP usage pattern;
- no two-axis review;
- no regression-fixture rejection.

If ACCEPT, cite the clauses/files that block each failure mode and state what the execution
certifies and does not certify.

If REJECT, name exact files and loopholes, or name the inspection blocker.
