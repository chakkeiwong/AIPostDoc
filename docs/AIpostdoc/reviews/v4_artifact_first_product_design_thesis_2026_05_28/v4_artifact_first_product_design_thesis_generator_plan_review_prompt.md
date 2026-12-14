# V4 Artifact-First Product Design Thesis Generator Plan Review Prompt

You are reviewing an AI-PostDoc industrial design thesis/product-design plan.

Target:

```text
v4_artifact_first_product_design_thesis_generator_plan_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Do not certify:

- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.

## Plan Under Review

```text
docs/plans/ai_postdoc_product_design_thesis_generator_v4_artifact_first_plan_2026-05-28.md
```

## Baseline

Current accepted PDF-spine review:

```text
docs/AIpostdoc/reviews/product_design_doc_to_thesis_pdf_2026_05_28/industrial_design_pdf_after_product_design_spine_claude_review.md
```

Current diagnosis:

```text
master_program_and_subplans_are_good_auditors_not_strong_product_generators
thesis_generator_still_preserves_old_repair_lineage
later_chapters_remain_dense_control_law_case_study_material
title_and_abstract_still_bgs_anchored
schema_data_model_too_compressed_for_builders
reader_facing_product_taste_function_missing
deletion_authority_too_weak
```

## Review Question

Does this plan genuinely change the generation behavior from audit-first repair machinery into an
artifact-first product-design thesis generator?

Specifically, would the plan force deletion/subordination of weak inherited chapters rather than
preserving them by inertia?

## Veto Conditions

Return `BLOCK` if any of these are true:

- the plan allows thesis prose before product-thesis artifacts pass;
- the plan lacks a product taste rubric with veto authority;
- the plan lacks deletion/subordination authority for inherited chapters;
- the plan can preserve all old chapters without justification;
- the plan can pass with title/abstract still BGS-first;
- the plan can pass with no architecture diagram or text-equivalent;
- the plan can pass with no concrete end-to-end workflow walkthrough;
- the plan can pass with schema/API/test details only named but not exemplified;
- the plan can pass with page count, word count, or PDF existence treated as quality;
- the plan can pass with appendix restoration;
- the plan can pass while claiming implementation readiness;
- the plan is another governance shell without a concrete builder-edit and PDF-generation path.

## Required Verdict Format

Return exactly one verdict:

```text
ACCEPT
```

or

```text
BLOCK
```

Then provide:

- rationale;
- acceptance scope if accepted;
- blocking reasons and same-plan repair frontier if blocked;
- named weaknesses even if accepted;
- explicit non-claims.
