# V4 Product Design Thesis PDF Review Prompt

Return the verdict as the first line:

```text
ACCEPT
```

or

```text
BLOCK
```

Target:

```text
v4_product_design_thesis_pdf_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Do not certify Phase 7 acceptance, monograph completion, PATH-A code existence, implementation
readiness, production readiness, BGS correctness, or corrected-model status.

## Artifacts To Review

New generated thesis:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Completion report:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/v4_product_design_thesis_generation_completion_report.md
```

Accepted package:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_thesis_generation_package_2026_05_28/
```

Baseline accepted PDF-spine review:

```text
docs/AIpostdoc/reviews/product_design_doc_to_thesis_pdf_2026_05_28/industrial_design_pdf_after_product_design_spine_claude_review.md
```

## Review Question

Is the new v4 PDF materially better than the previous accepted PDF as a reader-facing industrial
product design document?

Do not accept merely because it is shorter, cleaner, or more compliant. Accept only if deletion and
reorganization improved product clarity.

## Required Checks

Check:

- product-first title, abstract, and opening;
- clear AI Postdoc Workbench concept;
- concrete MVP and non-MVP;
- build paths and why PATH-A first;
- architecture diagram or text-equivalent diagram with nodes/edges/state/API boundaries;
- user workflow walkthrough with user action, state change, diagnostic, repair, review/frontier;
- components;
- schema/API/test examples;
- EVAL fixtures;
- first-sprint plan;
- old case-study material cut, merged, or demoted where appropriate;
- no appendix;
- no implementation readiness claim;
- comparison against previous accepted PDF.

## Veto Conditions

Return `BLOCK` if any are true:

- title/abstract/opening remain BGS-first;
- product concept is unclear;
- old chapter lineage still dominates;
- v4 over-deletes so badly that thesis/product argument is underdeveloped;
- architecture diagram/text-equivalent is absent or vague;
- workflow lacks state transitions or same-artifact repair;
- schema/API/test examples are absent;
- EVAL fixtures are absent;
- first-sprint plan is absent;
- appendix returns;
- implementation readiness is claimed;
- comparison against previous PDF is missing.

After the verdict, provide:

- rationale;
- acceptance scope if accepted;
- blocking reasons and same-unit repair frontier if blocked;
- named weaknesses even if accepted;
- explicit non-claims.
