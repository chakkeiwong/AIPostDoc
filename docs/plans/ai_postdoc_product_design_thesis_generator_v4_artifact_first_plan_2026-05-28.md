# AI-PostDoc Product Design Thesis Generator V4 Artifact-First Plan

Date: 2026-05-28

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Step 0: Decision Kernel / Objective Contract

### Concrete Output That Counts As Progress

Progress means a new generated LaTeX/PDF thesis candidate whose reader-facing structure is driven
by accepted product-thesis artifacts rather than inherited repair-lineage chapters. The new PDF
must be materially better than the current accepted product-spine PDF under a reader-facing
industrial design rubric.

Progress requires all of the following:

- a v4 artifact-first generation plan reviewed under the v4 plan target;
- a v4 master program and subplans that supersede v3 for thesis/PDF generation;
- a product thesis generation package with artifact-local PASS verdicts;
- package review acceptance before thesis prose changes;
- builder-file edits, not generated-TeX-only edits;
- regenerated TeX/PDF;
- local diagnostics and source/PDF structure comparison;
- final PDF review under the v4 target.

### Intended Reader

The intended reader is a PI, product lead, or research-engineering reviewer asking whether the
AI Postdoc Workbench is described as a coherent industrial product: what it is, who uses it, what
is built first, how it behaves, how it differs from a rule-governed document generator, and why the
case evidence supports this product.

### Prior Artifact / State Being Improved

Baseline verdict:

```text
INDUSTRIAL_DESIGN_PDF_PRODUCT_SPINE_ACCEPTED_FOR_NARROW_TARGET
```

Baseline artifacts:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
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

### Required New Capability / Reader-Facing Delta

The generator must become artifact-first for thesis/PDF generation. The new thesis must:

- title and abstract the document around the AI Postdoc Workbench, not the BGS case;
- introduce the product before the case evidence;
- include a readable architecture diagram or text-equivalent diagram;
- include a concrete end-to-end user workflow walkthrough;
- include schema/API/test examples with enough detail for builder comprehension;
- cut, merge, or demote inherited chapters that do not support product decisions;
- keep case material only as evidence for product decisions, surfaces, components, schemas, APIs,
  tests, or roadmap items;
- preserve no-appendix policy and explicit non-claims.

### Fake-Progress Modes

- creating more governance prose without changing the builder generation mechanism;
- producing thesis prose before product-thesis artifacts pass;
- preserving all old chapters because they already exist;
- retitling without changing body structure;
- adding an "architecture diagram" label without a readable diagram or text-equivalent;
- naming schemas/APIs/tests without concrete examples;
- page count, word count, or PDF existence treated as quality;
- package review or Claude acceptance treated as implementation readiness.

### Anti-Success Modes

- over-deleting case evidence until the product no longer has a case-grounded argument;
- making the thesis a terse product spec that loses the industrial-design thesis argument;
- replacing old dense chapters with equally dense artifact dumps;
- compressing examples so much that builders cannot see payloads, state changes, and failures;
- making a prettier opening while leaving the old chapter lineage dominant after chapter 2.

### Quality Standard

The new PDF should feel like a reader-facing industrial product design document. A reviewer should
be able to answer, from the body:

- What is the AI Postdoc Workbench?
- Who uses it and for what job-to-be-done?
- What is the MVP and what is outside MVP?
- What are the build paths and why PATH-A first?
- What is the product architecture?
- What is the user workflow from action to state change to diagnostic to repair to review/frontier?
- What are the components and data/state objects?
- What are concrete schema/API/test examples?
- What are EVAL-01 through EVAL-07?
- What is the first-sprint plan?
- How does the system differ from a rule-governed document generator?
- How does case evidence support product decisions without dominating the document?

### Validation / Review Target

Plan review:

```text
v4_artifact_first_product_design_thesis_generator_plan_review
```

Governance review:

```text
v4_artifact_first_thesis_generator_governance_review
```

Product thesis package review:

```text
product_thesis_generation_package_review
```

Final PDF review:

```text
v4_product_design_thesis_pdf_review
```

### Stop Condition

Valid stops:

```text
PLAN_REVIEW_BLOCKED_WITH_SAME_PLAN_REPAIR
GOVERNANCE_REVIEW_BLOCKED_WITH_SAME_UNIT_REPAIR
PACKAGE_REVIEW_BLOCKED_WITH_SAME_ARTIFACT_REPAIR
PDF_REBUILD_BLOCKED_WITH_BUILDER_REPAIR_FRONTIER
FINAL_REVIEW_BLOCKED_WITH_SAME_UNIT_REPAIR
FINAL_REVIEW_ACCEPTED_FOR_V4_PRODUCT_DESIGN_THESIS_PDF_TARGET
explicit_user_pause
permission_blocker
review_unavailable_no_independent_work
```

### Selected Action

Create and review this v4 plan. If accepted, create a v4 master program and subplans. If those are
accepted, create the product thesis generation package. Only after package review acceptance, patch
`build_thesis_monograph.py`, regenerate TeX/PDF, run local diagnostics, and run final PDF review.

### Why This Is The Right Lane

The current failure is not BGS scientific correctness or implementation. It is the reader-facing
industrial design thesis generator preserving old repair lineage. The correct lane is the
AI-PostDoc industrial design thesis/product-design lane.

## Skeptical Plan Audit

| risk | audit result | control |
| --- | --- | --- |
| wrong lane | PASS | Scope excludes BGS foundation, correctness, readiness, and implementation. |
| prose before artifacts | PASS with control | Part C package review blocks Part D thesis rewrite. |
| review acceptance becomes broad acceptance | PASS with control | Every review target has explicit scope and non-claims. |
| old chapters preserved by inertia | PASS with control | Deletion/subordination matrix and retention justification are hard pre-prose artifacts. |
| title/abstract remain BGS-first | PASS with control | Product thesis narrative and structure map control title/abstract before builder edit. |
| product package dumped wholesale | PASS with control | Use source artifacts selectively through thesis structure map. |
| appendix restored | PASS with control | No-appendix enforcement check is a required package artifact and local diagnostic. |
| page/PDF as quality | PASS with control | Counts explanatory only; final review uses reader-facing product rubric. |
| schema/API/test compressed | PASS with control | Excerpt pack requires concrete examples and builder-actionability floor. |
| no deletion authority | PASS with control | V4 master program must make deletion/subordination authoritative. |
| no product taste function | PASS with control | Product taste rubric has veto authority. |
| no previous-PDF comparison | PASS with control | PDF comparison rubric and completion report compare against current PDF. |
| no PDF quality review | PASS with control | Final target is v4 product-design thesis PDF review. |
| implementation readiness claimed | PASS with control | Non-claims appear in plan, package, builder output, diagnostics, and review prompts. |

Audit verdict:

```text
PASS_TO_PLAN_REVIEW
```

## Evidence Contract

Question:

```text
Can v4 turn the current accepted PDF-spine repair into a materially better reader-facing
industrial product design thesis/PDF by forcing artifact-first generation and deletion authority?
```

Baseline/comparator:

```text
current rebuilt PDF accepted under industrial_design_pdf_after_product_design_spine_review
```

Primary pass/fail criterion:

```text
The new generated thesis/PDF is materially better as a reader-facing industrial product design
document, not merely longer or more compliant.
```

Veto diagnostics:

- no artifact-first gate before thesis rewrite;
- no product taste rubric with veto authority;
- no deletion/subordination decision for inherited chapters;
- title/abstract remain BGS-first;
- no explicit architecture diagram or text equivalent;
- no concrete user workflow walkthrough;
- schema/API/test detail absent or too compressed;
- later case material dominates rather than supports;
- appendix restored;
- no regenerated PDF;
- implementation readiness claimed.

Explanatory diagnostics only:

- page count;
- word count;
- section count;
- file count.

Non-claims:

- no Phase 7 acceptance;
- no monograph completion;
- no PATH-A code existence;
- no implementation readiness;
- no production readiness;
- no BGS correctness;
- no corrected-model status.

Artifacts preserving result:

```text
docs/plans/ai_postdoc_product_design_thesis_generator_v4_artifact_first_plan_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_master_program_v4_artifact_first_product_design_thesis_generator_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_*.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_thesis_generation_package_2026_05_28/
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

## Part A: Plan Review

Create review prompt:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/v4_artifact_first_product_design_thesis_generator_plan_review_prompt.md
```

Run review target:

```text
v4_artifact_first_product_design_thesis_generator_plan_review
```

Review must ask whether this plan genuinely changes generation behavior rather than adding another
audit shell, and whether it would force deletion/subordination of weak inherited chapters.

## Part B: Governance / Generator Repair

After plan acceptance, create:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v4_artifact_first_product_design_thesis_generator_2026-05-28.md
```

V4 supersedes v3 only for thesis/PDF generation. V3 remains valid for product package generation.

V4 must add:

- artifact-first thesis generation gate;
- product taste rubric as veto authority;
- deletion/subordination authority for inherited chapters;
- reader-facing thesis structure map;
- builder-actionability floor for schema/API/test sections;
- final PDF comparison gate against the previous PDF.

Create subplans:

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

Create governance review prompt:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/v4_artifact_first_thesis_generator_governance_review_prompt.md
```

## Part C: Product Thesis Generation Package

Only after governance review acceptance, create:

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

Each artifact must include:

- unit contract;
- diagnostic checklist;
- same-artifact repair log if needed;
- final PASS/BLOCK verdict.

Hard requirements:

- product controls title, abstract, introduction, and first chapters;
- inherited chapters are cut, merged, or demoted unless they support a product decision;
- architecture diagram spec is readable as text if no graphic is produced;
- workflow shows user action -> state change -> diagnostic -> repair -> review/frontier;
- schema/API/test excerpt pack includes concrete examples;
- thesis structure map gives exact chapter order and source artifact basis;
- PDF comparison rubric compares against the current accepted PDF.

Package review prompt:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/product_thesis_generation_package_review_prompt.md
```

## Part D: Thesis/PDF Generation

Only after package review acceptance, edit:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Do not hand-edit generated TeX only.

Builder changes must:

- retitle and re-abstract around the AI Postdoc Workbench;
- rebuild the opening as a product design document, not thesis-repair history;
- add architecture diagram or text-equivalent diagram section;
- add end-to-end workflow walkthrough;
- expand schema/API/test excerpt material;
- cut, merge, or demote inherited chapters according to accepted matrices;
- keep case-study material only where it supports product decisions;
- preserve no-appendix policy;
- preserve non-claims and no readiness claim.

Regenerate TeX and PDF, then run local diagnostics:

```text
python3 -m py_compile build_thesis_monograph.py
python3 build_thesis_monograph.py
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
pdfinfo ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
detex ai_postdoc_industrial_design_thesis_level_2026_05_22.tex | wc -w
rg -n "\\appendix|Reader-Utility Appendix" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex build_thesis_monograph.py
rg -n "Failure translation|Worked Scenario|Implementation Implication|An implementation of this chapter would begin" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
rg -n "AI Postdoc Workbench|product architecture|architecture diagram|end-to-end workflow|user action|state change|diagnostic|same-artifact repair|schema example|API example|EVAL-01|EVAL-07|first sprint|non-MVP|doc generator|implementation readiness" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
```

Create completion report:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/v4_product_design_thesis_generation_completion_report.md
```

## Part E: Final Review

Create final review prompt:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/v4_product_design_thesis_pdf_review_prompt.md
```

Review target:

```text
v4_product_design_thesis_pdf_review
```

Review must compare against the previous accepted PDF and check:

- product-first title, abstract, and opening;
- clear AI Postdoc Workbench concept;
- concrete MVP and non-MVP;
- build paths and why PATH-A first;
- architecture diagram or text-equivalent diagram;
- user workflow walkthrough;
- components;
- schema/API/test examples;
- EVAL fixtures;
- first-sprint plan;
- old case-study material cut, merged, or demoted where appropriate;
- no appendix;
- no implementation readiness claim.
