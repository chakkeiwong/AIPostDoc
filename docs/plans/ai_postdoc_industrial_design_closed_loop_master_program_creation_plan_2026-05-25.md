# AI-PostDoc Industrial Design Closed-Loop Master Program Creation Plan

Date: 2026-05-25

Active lane: AI-PostDoc industrial design thesis writing/governance only.

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Decision Kernel: closed_loop_industrial_design_master_program_and_thesis_rewrite

### Objective-Output Contract

Concrete output that counts as progress:

- a reviewed v2 closed-loop industrial design master program under `docs/plans`;
- all v2 subplans under `docs/plans`;
- a Product Concept Package for the active thesis artifact that passes builder-actionability review before thesis prose is rewritten;
- a regenerated thesis candidate whose body is organized around the accepted product concept and whose appendix is removed or externalized;
- review artifacts that test behavior change, not row presence.

Intended reader:

- the PI deciding whether the industrial design thesis now proposes a buildable AI-PostDoc product;
- a small research-engineering team deciding what to build first;
- future agents that must execute product-design loops rather than produce compliant prose.

Prior artifact/state being improved:

```text
docs/AIpostdoc/plans/ai_postdoc_industrial_design_master_program_2026-05-20.md
docs/plans/ai_postdoc_industrial_design_buildable_product_proposal_continuation_plan_2026-05-25.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/buildable_ai_postdoc_product_proposal_substrate.md
docs/AIpostdoc/reviews/anti_fake_product_design_control_2026_05_25/product_proposal_thesis_repair_completion_report.md
```

Current failure labels:

```text
master_program_has_correct_requirements_but_weak_generation_mechanism
diagnostic_quality_not_bound_to_execution_loop
row_presence_substituted_for_product_design
governance_named_as_product
case_defect_inventory_not_transformed_into_product_response
appendix_retention_policy_failed_human_reader_test
review_target_too_weak_for_thesis_level_product_proposal
```

Required new capability:

The program must make diagnostics part of execution control. No thesis prose may be written from a
case-study defect until that defect has passed:

```text
case defect -> user pain -> product capability -> product surface/workflow -> component
-> data object -> API/MCP boundary -> MVP ticket -> evaluation test -> thesis paragraph
```

Each link must use:

```text
contract -> execute one small unit -> diagnostic -> repair same unit -> rerun diagnostic
-> integrate only if no veto remains
```

Fake-progress modes:

- creating more files without changing execution behavior;
- writing a new master program that still permits row-presence acceptance;
- using governance labels as the product concept;
- creating product-proposal rows without product surfaces, workflows, tickets, or tests;
- retaining an appendix because it is more readable than the old appendix;
- treating Claude/API review acceptance as Phase 7, thesis, implementation, or production acceptance.

Anti-success modes:

- the v2 program can pass while the current weak thesis would still be generated;
- a review can accept because required nouns appear;
- diagnostics remain advisory after execution instead of blocking advancement;
- the thesis rewrite begins before a Product Concept Package passes hostile builder-actionability review;
- case-study defects are listed but not answered by concrete product behavior.

Quality standard:

The v2 program succeeds only if it would have blocked the current weak thesis before prose
generation, and only if its execution produces a product concept package that a small engineering
team can use to identify the first implementation slice, component boundaries, data/API objects,
tests, and out-of-scope work.

Validation/review target:

```text
closed_loop_master_program_creation_plan_review
closed_loop_master_program_and_subplans_review
product_concept_package_builder_actionability_review
thesis_level_industrial_project_proposal_review
```

Stop condition:

Do not stop after planning if review passes and safe execution remains. Valid stops are review
block with preserved repair frontier, permission/safety blocker, explicit user pause, objective
conflict, or completion of the requested v2 program, product concept package, thesis rewrite,
local diagnostics, and review artifacts.

Selected action:

Create and review a v2 creation plan; execute it to create the v2 master program and subplans;
review and repair the v2 program if needed; execute the reviewed program by creating a Product
Concept Package, reviewing it, repairing if needed, then rewriting the thesis builder and
regenerating the TeX/PDF.

Why this is the right lane:

The current failure is not BGS scientific correctness or foundation control. It is an industrial
design execution failure: the program had the right product-design nouns but did not force a
closed-loop product response before prose. This plan repairs that behavior in the AI-PostDoc
industrial-design lane only.

## Skeptical Plan Audit

| Risk | Verdict | Control |
| --- | --- | --- |
| Wrong lane | Pass | Scope is AI-PostDoc industrial design only; BGS/foundation work is excluded. |
| Fake progress via page/word/file/review count | Pass | These are explanatory only. Primary success is closed-loop product execution and builder-actionable concept. |
| Governance labels substituted for product concept | Vetoed | Product surfaces, workflows, component behavior, data objects, APIs, tickets, and tests are required before thesis prose. |
| Product proposal rows substituted for design | Vetoed | Row presence is insufficient; each case defect must traverse the full defect-to-test chain. |
| Diagnostics remain after execution without repair | Vetoed | Each subplan requires repair of the same unit before advancement. |
| Thesis prose before concept acceptance | Vetoed | Product Concept Package review must pass before editing the thesis builder. |
| Appendix retained for completeness | Vetoed | Appendix default is deletion or external archive note. |
| Review target too weak | Vetoed | Reviews must ask whether behavior would block the current failure and whether a builder can act. |
| Review acceptance over-promoted | Pass | All reviews are target-scoped with explicit non-claims. |
| Accidental edits to unrelated dirty files | Watch | Edit only named docs/plans files, active artifact builder/outputs, and review artifacts. |

Audit verdict: proceed. The plan has explicit stop conditions, target-scoped reviews, and a
generation mechanism that binds diagnostics to execution.

## Evidence Contract

Question:

Can the AI-PostDoc industrial design master program be rewritten so execution-time diagnostics
control generation and force a buildable product concept before thesis prose?

Baseline/comparator:

- baseline: current failed product-proposal thesis rewrite and PI critique;
- comparator: v2 closed-loop master program plus subplans that force
  defect-to-product-response loops and would have blocked the current weak thesis before prose
  generation.

Primary pass/fail criterion:

The v2 program makes product-design diagnostics blocking at each execution step and requires an
accepted Product Concept Package before the thesis builder may be rewritten.

Veto diagnostics:

- no closed-loop step diagnostic;
- no defect-to-product-response chain;
- no product surfaces/workflows;
- no builder-actionable MVP tickets;
- appendix retained as readable utility instead of removed or externalized;
- review can accept row presence instead of product quality;
- thesis rewrite begins before product concept package acceptance.

Explanatory diagnostics only:

- number of files created;
- page count;
- word count;
- review count.

Non-claims:

- no Phase 7 acceptance;
- no thesis progress certification unless the final artifact delta is inspected and named;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.

Preserving artifacts:

```text
docs/plans/ai_postdoc_industrial_design_closed_loop_master_program_creation_plan_2026-05-25.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/
```

## Execution Plan

### Part A: Review This Creation Plan

Create a review prompt under:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/closed_loop_master_program_creation_plan_review_prompt.md
```

The review must ask whether this plan genuinely changes execution behavior rather than adding a
governance shell. If review blocks, patch this plan and rerun or preserve a repair frontier.

### Part B: Create V2 Master Program And Subplans

Create:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
```

Create subplans:

```text
docs/plans/ai_postdoc_industrial_design_v2_phase_01_defect_to_user_pain_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_02_user_pain_to_product_capability_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_03_product_capability_to_surface_workflow_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_04_surface_to_architecture_data_api_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_05_architecture_to_mvp_ticket_test_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_06_product_concept_package_review_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_07_thesis_rewrite_after_product_acceptance_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_08_full_thesis_level_product_review_2026-05-25.md
```

Patch the old master program with a supersession note pointing to v2.

The v2 master program must require a Product Concept Package with product identity, target user,
job-to-be-done, workflow, product surfaces, defect-to-product-response matrix, build paths, MVP,
out-of-MVP scope, implementation tickets, evaluation against a rule-governed document generator,
appendix deletion/external archive policy, and non-claims.

Create a v2 master/subplans review prompt and result under the review directory. If review blocks,
patch and rerun or preserve the frontier.

### Part C: Execute Reviewed V2 Program

Only after v2 review passes, create:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_concept_package.md
```

Run hostile builder-actionability review. If it blocks, repair the product concept package before
any thesis rewrite.

After product concept package acceptance, edit:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Regenerate the TeX/PDF, run compile and scans, then create a full thesis-level industrial project
proposal review prompt and result.

## Required Final Report Fields

- plan path;
- plan review prompt/result paths;
- v2 master program path;
- subplan paths;
- master-program review prompt/result paths;
- product concept package path;
- product concept review prompt/result paths;
- files edited;
- regenerated TeX/PDF paths;
- full thesis review prompt/result paths;
- local checks run;
- current verdict;
- next executable frontier;
- explicit non-claims.
