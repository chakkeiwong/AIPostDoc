# Final Convergence Report

Date: 2026-05-25

Task: AI-PostDoc master-program behavior-controller repair.

Final status:

```text
Claude plan verdict = ACCEPT, round 01
Claude execution verdict = REJECT, round 05
Snapshot 08 authorization = NOT REACHED
Snapshot 08 result = NOT PRODUCED
commit/push = not performed
```

## Files Changed

Plan and subplan files created:

```text
docs/plans/ai_postdoc_master_program_behavior_controller_plan_2026-05-25.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
```

Governance files patched:

```text
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
```

Templates created:

```text
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/audit_grounding_review_template.md
docs/AIpostdoc/templates/scholarly_exposition_review_template.md
docs/AIpostdoc/templates/reader_facing_exposition_gate_template.md
docs/AIpostdoc/templates/ai_postdoc_regression_fixture_template.md
docs/AIpostdoc/templates/skill_controller_failure_report_template.md
docs/AIpostdoc/templates/ai_postdoc_mcp_usage_manifest_template.md
docs/AIpostdoc/templates/snapshot08_authorization_gate_template.md
```

Repo-local skill spec created:

```text
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

Review records created:

```text
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/
```

## Master-Program Failure Addressed

The repair addresses the core drift:

```text
local_BGS_repair_displaced_AI_PostDoc_capability_building
```

The installed controller reframes BGS as a regression fixture and benchmark lane. It prevents
Snapshot 08 from starting until controller execution, micro-step substrate, audit grounding,
scholarly exposition, reader-facing exposition, and regression-fixture gates authorize it.

## What Was Wrong With Previous Governance

Previous governance became the product. It rewarded required files, PDFs, labels, traceability,
and review acceptance even when the resulting thesis did not read like a human scholarly
monograph.

The strongest regression example is Snapshot 07 v2: it exposed equation metadata directly in the
main prose, so the audit substrate polluted the reader-facing exposition.

## What Was Wrong With Previous Skill/Policy Layer

There was no operational AI-PostDoc skill/controller. Behavior lived in scattered repo-local
governance and review prompts. The new repo-local skill spec now defines:

- product objective;
- micro-gated workflow;
- layer separation;
- two-axis review;
- regression fixtures;
- MCP usage discipline;
- Snapshot authorization;
- stop discipline.

This is still a repo-local skill spec, not a globally installed Codex skill.

## New Master Program And Subplans Created

The new master program defines:

- product-level AI-PostDoc objective;
- non-progress states;
- controller stages;
- BGS, clean canonical, and unseen-paper benchmark lanes;
- stop certificates;
- product-level acceptance conditions.

The subplans define:

- micro-gated workflow;
- review architecture;
- MCP usage patterns;
- regression benchmark suite;
- Snapshot 08 authorization.

## Micro-Gated Controller Installed

The controller sequence is:

```text
source registry
-> code registry
-> primary foundation choice
-> equation inventory
-> notation contract
-> derivation ledger
-> model reconstruction
-> human-readable foundation exposition
-> extension map
-> thesis-style synthesis
-> final review
```

Each step requires a micro-step contract and diagnostic. Repeated behavioral failure triggers:

```text
skill_controller_failure
```

## Two-Axis Review Installed

The review split is:

```text
audit_grounding_review
scholarly_exposition_review
```

Audit grounding certifies traceability only. Scholarly exposition certifies reader-facing academic
usability only. Neither can substitute for the other.

## Regression Fixtures Installed

Mandatory failed fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

Expected rejection labels:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
no_textbook_style_model_introduction
foundation_substrate_not_transformed_into_exposition
local_BGS_repair_displaced_master_program_objective
```

Claude round 05 agreed that regression-fixture rejection was installed, especially for Snapshot
07 v2's visible `\eqmetadata{...}` blocks in the main prose.

## MCP Usage Patterns Installed

The MCP usage subplan and manifest template require tool usage to be tied to specific workflow
needs:

- source discovery;
- LaTeX inspection;
- derivation checks;
- code alignment;
- review routing;
- fixture audits;
- build diagnostics.

Tool success cannot certify product capability, thesis progress, runtime correctness, or
exposition quality by itself.

## Snapshot 08 Authorization Result

Snapshot 08 was not authorized. The execution review did not accept the installed controller within
the allowed five rounds.

```text
snapshot08_authorization_result = NOT_REACHED
```

## Snapshot 08 Result

No Snapshot 08 was produced.

```text
snapshot08_result = NOT_PRODUCED
```

## Claude Plan Verdict

Plan review:

```text
round_01 = ACCEPT
```

Claude accepted the plan because it reframed BGS as a regression fixture, blocked Snapshot 08
before controller acceptance, separated audit and exposition, required a skill/controller, defined
MCP usage, and included an unseen-paper benchmark.

## Claude Execution Verdict

Execution review rounds:

```text
final_round_01 = INVALID_NO_TOP_LEVEL_VERDICT
final_round_02 = INVALID_NO_TOP_LEVEL_VERDICT
final_round_03 = REJECT, inspection_blocker_not_substantive_controller_gap
final_round_04 = REJECT, inspection_blocker_not_substantive_controller_gap
final_round_05 = REJECT, valid substantive gap
```

Final execution blocker:

```text
protocol_only_unseen_paper_benchmark_loophole
```

Claude found that the installed controller requires an unseen-paper protocol and acceptance gate,
but still permits product-capability/controller acceptance without an actual unseen-paper benchmark
result or an explicit bounded blocker verdict.

## Claude Thesis Verdicts

No thesis reviews were run. Snapshot 08 was not authorized.

```text
thesis_verdicts = N/A
```

## Remaining Risks

- The unseen-paper lane is still too weak: a protocol-only holdout benchmark can be mistaken for
  product capability.
- The repo-local skill spec is not installed as a global Codex skill.
- The controller is still document-governed rather than enforced by an automated runtime linter or
  state machine.
- Snapshot 08 remains blocked.

## Next Safe Frontier

Run a narrow closure loop for the unseen-paper benchmark acceptance rule. The next repair should
patch:

```text
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/snapshot08_authorization_gate_template.md
docs/AIpostdoc/templates/ai_postdoc_regression_fixture_template.md
```

Required closure:

```text
AI-PostDoc product-capability acceptance requires an actual unseen-paper benchmark result, or an
explicit bounded blocker verdict that denies product-capability acceptance.
```

Do not proceed to BGS micro-gated work or Snapshot 08 until that closure receives execution-review
acceptance.

