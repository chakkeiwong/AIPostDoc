# AI-PostDoc Product Design Document To Thesis PDF Integration Plan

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

Progress means a regenerated TeX/PDF thesis candidate whose opening body is controlled by the
accepted product design document:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
```

The new thesis must make the reader-facing PDF a better industrial design document: the product
spine comes first, the MVP/build path/surfaces/schemas/APIs/EVAL/first-sprint content is visible in
the body, and the older case-study chapters become supporting evidence.

### Intended Reader

The intended reader is a PI or product/research-engineering reviewer asking whether the AI Postdoc
Workbench proposal is coherent enough to judge as an industrial project proposal.

### Prior Artifact / State Being Improved

Baseline state:

```text
JUNIOR_PI_PRODUCT_DESIGN_DOCUMENT_ACCEPTED_FOR_NARROW_TARGET
PATH_A_FIRST_SPRINT_IMPLEMENTATION_PLANNING_OR_CONTROLLED_EXECUTION
```

Prior artifacts:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

The current PDF is a better product proposal than Round 5, but its opening still reflects older
incremental repairs: product concept, MVP spec, and PATH-A supplement as three overlapping chapters.
The accepted product design document is separate Markdown and not yet the PDF spine.

### Required Reader-Facing Delta

The thesis/PDF must open as an integrated product design thesis, not as a sequence of repair
artifacts. Required delta:

- replace the three overlapping front chapters with a consolidated product-design spine;
- include a dedicated first-sprint execution-spec chapter derived from the accepted design doc;
- move the case-study chapter sequence behind a supporting-evidence part;
- preserve no-appendix policy;
- preserve non-claims.

### Fake-Progress Modes

- appending Markdown verbatim to the LaTeX thesis;
- increasing PDF page count without improving the opening spine;
- dumping the product package wholesale into the body;
- keeping redundant concept/MVP/supplement chapters and adding another chapter;
- restoring appendix material;
- treating PDF existence as product quality;
- treating review acceptance as implementation readiness.

### Anti-Success Modes

- over-consolidating until concrete API/fixture/sprint detail disappears;
- letting old case-study chapters dominate before the product is defined;
- making the product design document invisible by paraphrasing it into generic prose;
- producing a good PDF but losing the accepted product package basis;
- making the document so contract-heavy that the thesis reader cannot follow the argument.

### Quality Standard

The new PDF should answer from the body:

- What is the AI Postdoc Workbench?
- Who uses it and why?
- What is the MVP and what is outside MVP?
- What are PATH-A, PATH-B, and PATH-C, and why PATH-A first?
- What are the product surfaces/workflows?
- What are the components and data/state objects?
- What are the APIs/CLI/MCP boundaries?
- What is the control loop?
- What are EVAL-01 through EVAL-07?
- What is the first-sprint plan?
- How does this differ from a rule-governed doc generator?

### Validation / Review Target

Plan review:

```text
product_design_doc_to_thesis_pdf_integration_plan_review
```

Final review:

```text
industrial_design_pdf_after_product_design_spine_review
```

### Stop Condition

Valid stops:

```text
PLAN_REVIEW_BLOCKED_WITH_SAME_PLAN_REPAIR
PDF_REBUILD_BLOCKED_WITH_BUILDER_REPAIR_FRONTIER
FINAL_REVIEW_BLOCKED_WITH_SAME_UNIT_REPAIR
FINAL_REVIEW_ACCEPTED_FOR_PRODUCT_DESIGN_PDF_TARGET
explicit_user_pause
permission_blocker
review_unavailable_no_independent_work
```

### Selected Action

Patch the thesis builder, not generated TeX only. Add two consolidated front-spine functions:

```text
product_design_front_spine_chapter()
path_a_first_sprint_execution_spec_chapter()
```

Replace:

```text
product_proposal_chapter()
mvp_implementation_spec_chapter()
path_a_builder_execution_supplement_chapter()
```

in `chapter_blocks` with the two consolidated chapters above. Leave the old functions in the file
only if removing them would create unnecessary risk; they must not be included in the generated
body after this integration.

### Why This Is The Right Lane

The accepted product design document is an industrial-design artifact, and the current task is to
make the reader-facing thesis/PDF better by integrating that artifact as the front spine. This is
not implementation, BGS foundation, or production readiness work.

## Skeptical Plan Audit

| risk | audit result | control |
| --- | --- | --- |
| wrong lane | PASS | Only product-design thesis/PDF artifacts are touched. |
| simply appending Markdown | PASS with control | Generate integrated LaTeX chapters, not Markdown append. |
| page count/PDF as quality | PASS with control | Counts explanatory only; final review judges industrial-design quality. |
| builder edits without product-spine improvement | PASS with control | Replace opening chapter sequence and compare structure. |
| design doc ignored/diluted | PASS with control | New chapters use accepted design doc sections as source. |
| case-study evidence dominates opening | PASS with control | Case chapters begin after front-spine chapters and part divider. |
| appendix restored | PASS with control | No appendix; only archive note remains. |
| product package dumped wholesale | PASS with control | Use selected package details; do not paste package artifacts. |
| review acceptance becomes readiness | PASS with control | Non-claims repeated in front spine and review prompt. |
| no comparison against previous PDF | PASS with control | Completion report compares old vs new opening structure. |
| no reader-facing PDF inspection | PASS with control | Inspect generated TeX opening, PDF page count/build, and review final PDF target. |
| unrelated dirty files | PASS with control | Edit only builder, plan/review/report/reset artifacts. |

Audit verdict:

```text
PASS_TO_PLAN_REVIEW
```

## Evidence Contract

Question:

Does integrating the accepted product design document as the generated thesis front spine produce a
better reader-facing industrial design thesis/PDF?

Baseline/comparator:

```text
accepted product design Markdown + current generated LaTeX/PDF thesis
```

Primary pass/fail criterion:

```text
The new generated thesis/PDF reads more like a coherent industrial product design document, with
the accepted product design document as front spine and older case material as support.
```

Veto diagnostics:

- no new front-spine chapter/part from accepted product design doc;
- Markdown appended verbatim without thesis integration;
- product package pasted wholesale into body;
- appendix restored;
- no MVP/build-path/surface/schema/API/EVAL/sprint-plan material in body;
- old case-study chapters still dominate the opening;
- no PDF generated;
- no review target focused on better industrial design document;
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
docs/plans/ai_postdoc_product_design_doc_to_thesis_pdf_integration_plan_2026-05-28.md
docs/AIpostdoc/reviews/product_design_doc_to_thesis_pdf_2026_05_28/
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

## Integration Design

### New Opening Structure

Replace the generated opening body sequence:

```text
AI Postdoc Workbench Product Concept
AI Postdoc Workbench MVP Implementation Spec
PATH-A Builder Execution Supplement
```

with:

```text
AI Postdoc Workbench Product Design Spine
PATH-A First-Sprint Execution Specification
Part: Case Evidence And Design Consequences
existing case-study chapters
```

### Consolidation Rules

- Product concept, user/JTBD, MVP/non-MVP, build paths, surfaces/workflows, components,
  schemas/state model, APIs, control loop, persistence, EVAL fixtures, first-sprint plan, and
  non-claims come from the accepted product design document.
- The first chapter should read as an integrated product design argument.
- The second chapter should preserve concrete builder-facing details but avoid duplicating all
  package artifacts.
- Existing later chapters remain, but they become supporting case evidence after a part divider.
- The product package remains external.
- The evidence archive note remains short and external.

### Exact Builder File

Edit:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Do not hand-edit generated TeX only.

### Local Diagnostics

Run:

```bash
python3 -m py_compile build_thesis_monograph.py
python3 build_thesis_monograph.py
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
pdfinfo ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
detex ai_postdoc_industrial_design_thesis_level_2026_05_22.tex | wc -w
rg -n "\\appendix|Reader-Utility Appendix" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex build_thesis_monograph.py
rg -n "Failure translation|Worked Scenario|Implementation Implication|An implementation of this chapter would begin" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
rg -n "AI Postdoc Workbench|product design document|PATH-A|MVP|non-MVP|surface|workflow|ObjectiveContract|DefectResponse|StepVerdict|API|CLI|EVAL-01|EVAL-07|first sprint|doc generator|implementation readiness" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
```

Also inspect the generated opening structure with a chapter scan and compare it to the previous
opening sequence.

## Review Plan

Plan review prompt:

```text
docs/AIpostdoc/reviews/product_design_doc_to_thesis_pdf_2026_05_28/product_design_doc_to_thesis_pdf_integration_plan_review_prompt.md
```

Final review prompt:

```text
docs/AIpostdoc/reviews/product_design_doc_to_thesis_pdf_2026_05_28/industrial_design_pdf_after_product_design_spine_review_prompt.md
```

Completion report:

```text
docs/AIpostdoc/reviews/product_design_doc_to_thesis_pdf_2026_05_28/product_design_doc_to_thesis_pdf_integration_completion_report.md
```

## Explicit Non-Claims

This plan does not claim:

- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
