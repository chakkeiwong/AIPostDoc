# AI-PostDoc Industrial Design Master Program V4

Date: 2026-05-28

Status:

```text
supersedes v3 only for thesis/PDF generation; preserves v3 for product package generation
```

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Purpose

V3 produced an accepted product package and a narrow accepted product design document. The generated
PDF then gained a product front spine, but still preserved too much old repair-lineage structure.
V4 controls thesis/PDF generation itself.

## Core Rule

No thesis prose may be generated until the product-thesis generation package exists, passes
artifact-local diagnostics, and passes package review.

Every unit follows:

```text
unit contract -> create artifact -> diagnostic -> same-artifact repair -> rerun diagnostic
-> integrate only if no veto remains
```

Allowed diagnostic outcomes:

```text
PASS
BLOCK_WITH_SAME_ARTIFACT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

## Default Retention Rule

Inherited thesis material is deleted by default.

Retain, merge, or demote inherited chapters only if the live matrix ties the material to at least
one named:

```text
product decision
component
workflow
schema
API
test / EVAL fixture
roadmap item
non-claim boundary needed by the product design
```

If no such tie exists, the builder must cut the material from the generated PDF. File existence,
previous review acceptance, case-study completeness, page count, and "it might be useful later" are
not retention reasons.

## Product Taste Rubric Authority

The product taste rubric is an acceptance authority, not a style guide. It must veto thesis/PDF
generation if:

- the title, abstract, or opening are BGS-first rather than AI-Postdoc-Workbench-first;
- the architecture diagram or text-equivalent is missing or unreadable;
- the workflow does not show user action -> state change -> diagnostic -> same-artifact repair ->
  review/frontier;
- schema/API/test sections name objects without examples;
- retained case material dominates the product argument;
- appendix material returns as filler;
- implementation readiness is claimed.

## Required Product-Thesis Generation Package

Before builder edits, create and review:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_thesis_generation_package_2026_05_28/
```

Required artifacts:

```text
product_thesis_one_page_narrative.md
product_taste_rubric.md
chapter_deletion_subordination_matrix.md
architecture_diagram_spec.md
end_to_end_user_workflow_walkthrough.md
schema_api_test_excerpt_pack.md
thesis_structure_map.md
old_chapter_retention_justification_matrix.md
no_appendix_enforcement_check.md
pdf_comparison_rubric.md
```

Every artifact must include a unit contract, diagnostic checklist, repair log, and final PASS/BLOCK
verdict.

## Builder Gate

Only after package review acceptance may the builder be edited:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Generated TeX-only edits are invalid.

The builder must:

- retitle around the AI Postdoc Workbench;
- generate the accepted thesis structure map;
- include product architecture, workflow, schema/API/test examples, evaluation fixtures, and first
  sprint plan;
- cut, merge, or demote inherited chapters according to the accepted matrices;
- preserve no-appendix policy;
- preserve explicit non-claims.

## Phase Sequence

| phase | subplan | output |
| --- | --- | --- |
| 1 | `docs/plans/ai_postdoc_industrial_design_v4_phase_01_product_thesis_one_page_narrative_2026-05-28.md` | product thesis narrative |
| 2 | `docs/plans/ai_postdoc_industrial_design_v4_phase_02_product_taste_rubric_2026-05-28.md` | veto rubric |
| 3 | `docs/plans/ai_postdoc_industrial_design_v4_phase_03_chapter_deletion_subordination_matrix_2026-05-28.md` | deletion/subordination matrix |
| 4 | `docs/plans/ai_postdoc_industrial_design_v4_phase_04_architecture_diagram_spec_2026-05-28.md` | architecture diagram spec |
| 5 | `docs/plans/ai_postdoc_industrial_design_v4_phase_05_end_to_end_workflow_walkthrough_2026-05-28.md` | workflow walkthrough |
| 6 | `docs/plans/ai_postdoc_industrial_design_v4_phase_06_schema_api_test_excerpt_pack_2026-05-28.md` | schema/API/test examples |
| 7 | `docs/plans/ai_postdoc_industrial_design_v4_phase_07_thesis_structure_map_2026-05-28.md` | exact chapter order |
| 8 | `docs/plans/ai_postdoc_industrial_design_v4_phase_08_old_chapter_retention_justification_2026-05-28.md` | retention justification |
| 9 | `docs/plans/ai_postdoc_industrial_design_v4_phase_09_no_appendix_enforcement_2026-05-28.md` | no-appendix check |
| 10 | `docs/plans/ai_postdoc_industrial_design_v4_phase_10_pdf_comparison_and_final_review_2026-05-28.md` | comparison and review |

## Review Targets

Governance review:

```text
v4_artifact_first_thesis_generator_governance_review
```

Package review:

```text
product_thesis_generation_package_review
```

Final PDF review:

```text
v4_product_design_thesis_pdf_review
```

## Non-Claims

V4 does not claim:

- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
