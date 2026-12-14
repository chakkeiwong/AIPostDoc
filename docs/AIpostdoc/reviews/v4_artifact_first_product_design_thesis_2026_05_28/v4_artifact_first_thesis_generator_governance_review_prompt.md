# V4 Artifact-First Thesis Generator Governance Review Prompt

You are reviewing AI-PostDoc industrial design thesis/product-design governance.

Target:

```text
v4_artifact_first_thesis_generator_governance_review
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

## Governance Under Review

Master program:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v4_artifact_first_product_design_thesis_generator_2026-05-28.md
```

Subplans:

```text
docs/plans/ai_postdoc_industrial_design_v4_phase_01_product_thesis_one_page_narrative_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_02_product_taste_rubric_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_03_chapter_deletion_subordination_matrix_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_04_architecture_diagram_spec_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_05_end_to_end_workflow_walkthrough_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_06_schema_api_test_excerpt_pack_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_07_thesis_structure_map_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_08_old_chapter_retention_justification_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_09_no_appendix_enforcement_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_10_pdf_comparison_and_final_review_2026-05-28.md
```

Plan review result:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/v4_artifact_first_product_design_thesis_generator_plan_claude_review.md
```

## Review Question

Would this v4 master program and subplan set prevent the current failure modes?

Failure modes:

- good audit but weak generation;
- preserving old chapter lineage by inertia;
- case-study dominance after product-spine repair;
- title/abstract BGS anchoring;
- compressed schema/API detail;
- PDF acceptance without reader-facing product taste.

## Veto Conditions

Return `BLOCK` if any are true:

- v4 does not supersede v3 for thesis/PDF generation;
- v4 permits thesis prose before product-thesis package acceptance;
- product taste rubric is advisory rather than veto authority;
- deletion/subordination authority is missing or weak;
- default retention rule is not explicit;
- old chapters can be retained without a named product decision/component/workflow/schema/API/test/roadmap tie;
- architecture diagram text-equivalent can be vague prose;
- workflow walkthrough does not require state transitions and repair/review/frontier events;
- schema/API/test phase can pass without concrete examples;
- final PDF comparison can pass on page count or file existence;
- appendix can return;
- implementation readiness can be claimed.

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
- blocking reasons and same-unit repair frontier if blocked;
- named weaknesses even if accepted;
- explicit non-claims.
