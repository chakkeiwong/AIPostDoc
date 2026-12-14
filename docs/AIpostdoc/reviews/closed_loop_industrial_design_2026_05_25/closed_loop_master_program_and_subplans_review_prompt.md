# Closed-Loop Master Program And Subplans Review Prompt

Review target:

```text
closed_loop_master_program_and_subplans_review
```

Active lane: AI-PostDoc industrial design thesis writing/governance only.

Do not evaluate BGS foundation control, corrected-model claims, implementation readiness, or
production readiness.

Review artifacts:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_01_defect_to_user_pain_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_02_user_pain_to_product_capability_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_03_product_capability_to_surface_workflow_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_04_surface_to_architecture_data_api_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_05_architecture_to_mvp_ticket_test_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_06_product_concept_package_review_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_07_thesis_rewrite_after_product_acceptance_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_08_full_thesis_level_product_review_2026-05-25.md
```

Baseline failure:

```text
master_program_has_correct_requirements_but_weak_generation_mechanism
diagnostic_quality_not_bound_to_execution_loop
row_presence_substituted_for_product_design
governance_named_as_product
case_defect_inventory_not_transformed_into_product_response
appendix_retention_policy_failed_human_reader_test
review_target_too_weak_for_thesis_level_product_proposal
```

Question:

Would this v2 master program and its subplans have blocked the current weak thesis before prose
generation, specifically by rejecting:

- row presence substituted for product design;
- governance named as product;
- appendix retained as filler or "reader utility";
- diagnostics that do not control execution;
- product proposal without concrete surfaces/workflows/tickets/tests?

Required verdict format:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: BLOCK
```

Reject if any of these veto diagnostics hold:

- Product Concept Package is not a hard pre-thesis gate;
- closed-loop diagnostics can be skipped or applied only after large artifact generation;
- the defect-to-product-response chain is missing in any phase;
- product surfaces/workflows are not mandatory;
- components/data/API boundaries can remain noun lists without behavior;
- MVP tickets/tests are optional;
- appendix can remain inside the thesis as a rehabilitated appendix;
- full thesis review can accept row presence instead of thesis-level product quality;
- acceptance can be transferred to Phase 7, monograph completion, implementation readiness, or production readiness.

If ACCEPT, state why this v2 program authorizes proceeding to Product Concept Package creation. If
BLOCK, list required repairs before any product package or thesis rewrite.

Non-claims to preserve:

- no Phase 7 acceptance;
- no thesis progress certification;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.
