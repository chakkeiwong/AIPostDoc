# Hostile Claude Review Prompt: Experience-To-Controller Learning Loop Plan

You are Claude Code reviewing an AI-PostDoc master-program patch plan.

Return a top-level verdict on the first line, exactly one of:

```text
ACCEPT
REJECT
INVALID_NO_VERDICT
```

Try to reject the plan before accepting it. Accept only if the plan is concrete enough to execute
as a master-program/subplan/template/skill/regression patch and does not overclaim.

## Files To Inspect

Review these files:

```text
memory.md
docs/plans/ai_postdoc_experience_to_controller_learning_loop_decision_plan_2026-05-30.json
docs/plans/ai_postdoc_experience_to_controller_learning_loop_patch_plan_2026-05-30.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

## Review Target

```text
ai_postdoc_experience_to_controller_learning_loop_plan_review
```

This is a plan review only. It does not certify execution, product capability, BGS correctness,
thesis progress, product acceptance, implementation readiness, production readiness, proposal
acceptance, Snapshot authorization, or monograph completion.

## Required Rejection Questions

Reject unless the plan clearly answers all of these:

1. Does it actually install a reusable controller-learning loop, or does it merely produce a better
   design document?
2. Are the master program, micro-gated workflow, review architecture, regression benchmark subplan,
   Snapshot authorization subplan, skill spec, templates, and regression fixtures all named as
   patch surfaces?
3. Does it preserve `memory.md` as conversation-only governance while translating only the reusable
   principle into AI-PostDoc program governance?
4. Can future agents still treat local artifacts, BGS repairs, design PDFs, humorous retrospectives,
   or Claude acceptance as AI-PostDoc progress without a learning record?
5. Can common-sense rendered-artifact review success substitute for controller-learning extraction?
6. Can BGS-only work, industrial-design repair, Snapshot 08, or a better local document still imply
   reusable AI-PostDoc product capability?
7. Would this plan have forced lesson extraction after:
   - Checkbox Opera being clearer than the formal proposal;
   - the industrial-design PDF failure;
   - the current BGS blocked-substrate state where the controller blocked fake progress but still
     risked table ritual?
8. Does the plan include concrete gate rows, failure labels, templates, review target, regression
   fixtures, and exact execution frontier?
9. Does it avoid claims of BGS correctness, product acceptance, implementation readiness,
   production readiness, thesis progress, monograph completion, or master-program execution
   acceptance?

## Output Format

After the first-line verdict, include:

```text
Certification Scope:
Findings:
Required Patches Before Accept, if any:
Residual Risks:
Non-Claims:
```

If rejecting, make the rejection actionable and scoped to this plan. Do not ask for a new design
document or PDF. Do not review product/design prose. Review only whether this plan is sufficient to
guide a future controller patch.

