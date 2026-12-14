# AI-PostDoc Anti-Fake-Product-Design Control Plan

Date: 2026-05-25

Active lane: AI-PostDoc industrial design thesis governance/writing only.

Out of scope:

- BGS foundation control execution;
- corrected-model claims;
- implementation readiness;
- production readiness;
- unrelated foundation-governance lanes.

The file below may be used only as a governance pattern:

```text
docs/AIpostdoc/plans/anti_fake_work_foundation_control_plan_2026-05-24.md
```

## Objective-Output Contract

Objective:

```text
anti_fake_product_design_control_and_buildable_product_proposal_gate
```

Concrete output that counts as progress:

- a machine-valid Decision Kernel plan;
- a project-level agent rule that makes the Buildable Product Proposal Gate mandatory for
  industrial-design thesis progress;
- reusable live templates for the Buildable Product Proposal Gate, Appendix Reader-Utility Gate,
  and anti-fake-product-design review;
- a governance review prompt asking whether the control would have blocked the current failure;
- a governed industrial-design continuation plan that starts from a product proposal substrate;
- a continuation-plan review prompt asking whether the plan fixes
  `product_spine_repair_without_buildable_product_proposal`.

Intended reader:

- the PI deciding whether future agents will stop before fake product-design work;
- future Codex/Claude agents resuming the AI-PostDoc industrial design thesis lane.

Prior artifact/state being improved:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/product_spine_scaling_completion_report_blocked_2026-05-25.md
```

The baseline failure is:

```text
product_spine_repair_without_buildable_product_proposal
```

Required new capability:

Future agents must automatically refuse to certify or continue polished industrial-design prose
unless the live artifact contains a buildable AI-PostDoc product proposal substrate and appendix
reader-utility decision.

Fake-progress modes:

- page count, word count, artifact count, appendix size, or review count treated as product
  progress;
- foundation anti-fake-work controls treated as directly sufficient;
- more thesis prose before a product proposal substrate exists;
- governance prose that does not change agent behavior;
- review prompts without enforceable negative controls;
- local tests or Claude acceptance promoted to thesis/product acceptance;
- continuation planning driven by quantitative floors instead of product architecture.

Anti-success modes:

- polished product philosophy with no build path;
- non-claims substituted for architecture;
- appendix ledger used as page filler;
- review acceptance substituted for a product proposal;
- artifact disposition substituted for user workflow;
- rule-governed document generator mislabeled as an AI Postdoc.

Quality standard:

The live approval surface must contain filled product-substrate rows, appendix reader-utility rows,
and negative-control rejection rows. It must also change the next continuation frontier from page
expansion to buildable product proposal substrate.

Validation/review targets:

```text
anti_fake_product_design_control_review
governed_industrial_design_continuation_plan_review
```

Stop condition:

Stop only after the governance plan, templates, review prompt/result or pending-review note,
governed continuation plan, continuation review prompt/result or pending-review note, diagnostics,
current verdict, next executable frontier, and explicit non-claims are preserved.

Selected action:

```text
governance_then_governed_continuation
```

Why this is the right lane:

The failure is industrial product-design governance, not BGS science and not foundation authorship.
The outside foundation-control plan supplies a useful pattern: pre-prose substrate, live approval
rows, and negative controls. The active repair must translate that pattern into buildable product
architecture and appendix reader utility.

## Skeptical Plan Audit

| Risk | Audit verdict | Mitigation |
| --- | --- | --- |
| Wrong lane | Pass with constraint | BGS/foundation-control execution is prohibited; foundation plan is pattern only. |
| Fake progress via page/word/artifact/review count | Pass with constraint | Counts are explanatory only and cannot certify product progress. |
| Accidental BGS/foundation-control work | Pass | No BGS files are active targets; the active comparator is the industrial-design draft. |
| Treating anti-fake-work foundation control as sufficient | Pass with constraint | The plan states it is non-sufficient and creates product-specific gates. |
| More thesis prose before substrate | Pass | Thesis rewrite is blocked until product proposal substrate and review exist. |
| Governance prose without behavior change | Pass with constraint | Patch `AGENTS.md` and create live templates, not only a memo. |
| Review prompts without enforceable negative controls | Pass | Review prompts must reject if live rows or PD-NC rows are missing. |
| Local tests or Claude acceptance treated as product acceptance | Pass | Reviews can accept governance or plan readiness only, not thesis/product acceptance. |
| Missing full-document application target | Pass | The continuation plan must specify how the full thesis and appendix are rewritten after substrate acceptance. |
| Stale assumption that blocker is quantitative floors | Pass | The primary blocker is now the missing buildable product proposal. |

Skeptical audit status:

```text
passed_for_governance_repair_execution
```

## Evidence Contract

Question:

What agent behavior must change so future agents automatically refuse polished industrial-design
prose unless a buildable AI-PostDoc product proposal substrate exists?

Baseline/comparator:

- current scaled product-spine draft;
- PI critique that it lacks a concrete AI-PostDoc build proposal and has an unreadable/page-filler
  appendix;
- scaling report whose quantitative-floor label is now a secondary diagnosis.

Primary pass/fail criterion:

Governance now blocks polished industrial-design prose unless the live artifact contains a
Buildable Product Proposal Gate and Appendix Reader-Utility Gate.

Veto diagnostics:

- no live product proposal substrate rows;
- no negative-control rejection rows;
- appendix reader-utility not enforced;
- review target can still accept prose-only product philosophy;
- governance does not change the next industrial design continuation;
- continuation plan starts with page expansion or appendix growth.

Explanatory diagnostics only:

- number of files created;
- page count;
- word count;
- review count;
- checklist row count.

Non-claims even if governance passes:

- no Phase 7 acceptance;
- no thesis progress certification;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.

Artifacts preserving the result:

```text
docs/plans/ai_postdoc_anti_fake_product_design_control_decision_plan_2026-05-25.json
docs/plans/ai_postdoc_anti_fake_product_design_control_plan_2026-05-25.md
AGENTS.md
docs/AIpostdoc/templates/buildable_product_proposal_gate_template.md
docs/AIpostdoc/templates/appendix_reader_utility_gate_template.md
docs/AIpostdoc/templates/anti_fake_product_design_review_template.md
docs/AIpostdoc/reviews/anti_fake_product_design_control_2026_05_25/governance_review_prompt.md
docs/plans/ai_postdoc_industrial_design_buildable_product_proposal_continuation_plan_2026-05-25.md
docs/AIpostdoc/reviews/anti_fake_product_design_control_2026_05_25/industrial_design_continuation_plan_review_prompt.md
```

## Execution Plan

1. Create the Decision Kernel JSON and validate it.
2. Add the industrial-design anti-fake-product-design rule to `AGENTS.md`.
3. Create live templates for:
   - Buildable Product Proposal Gate;
   - Appendix Reader-Utility Gate;
   - anti-fake-product-design review.
4. Create a governance review prompt asking whether the control would have blocked the current
   failure.
5. Run review if available, or save the prompt and continue with review marked pending.
6. Apply the governance to a new industrial-design continuation plan.
7. Create a continuation-plan review prompt asking whether the plan fixes
   `product_spine_repair_without_buildable_product_proposal` and avoids appendix filler.
8. Run review if available, or save the prompt and preserve pending review status.
9. Run local diagnostics.
10. Preserve current verdict, next executable frontier, and non-claims.
