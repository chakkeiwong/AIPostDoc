# Product Design Document To Thesis PDF Integration Plan Review Prompt

Date: 2026-05-28

Review target:

```text
product_design_doc_to_thesis_pdf_integration_plan_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only.
```

Do not review or certify BGS foundation control, corrected-model status, BGS correctness,
implementation readiness, production readiness, Phase 7 acceptance, monograph completion, or
unrelated governance lanes.

## Artifact To Review

```text
docs/plans/ai_postdoc_product_design_doc_to_thesis_pdf_integration_plan_2026-05-28.md
```

## Baseline

The accepted product design document is separate Markdown, while the generated thesis/PDF still has
an older repaired opening sequence:

```text
AI Postdoc Workbench Product Concept
AI Postdoc Workbench MVP Implementation Spec
PATH-A Builder Execution Supplement
```

## Review Question

Will this plan likely produce a better industrial design document/PDF rather than merely a longer
PDF?

## Required Checks

Return `ACCEPT` only if the plan:

1. Uses the accepted product design document as the front spine.
2. Replaces or consolidates the older product concept/MVP/PATH-A supplement opening rather than
   appending another chapter.
3. Keeps older case-study chapters as supporting evidence after the product spine.
4. Preserves no-appendix policy.
5. Does not dump the product package wholesale into the thesis body.
6. Specifies exact builder file to edit and forbids generated-TeX-only edits.
7. Requires TeX/PDF regeneration.
8. Requires diagnostics for appendix, old scaffold labels, required product terms, and opening
   structure comparison.
9. Creates a final review target focused on whether the new PDF is a better industrial design
   document.
10. Preserves non-claims and avoids implementation-readiness claims.

## Negative Controls

Return `BLOCK` if:

- Markdown can be appended verbatim;
- product package can be pasted wholesale;
- PDF/page count can substitute for quality;
- old case-study chapters can still dominate the opening;
- no comparison against previous PDF/source structure is required;
- no final PDF review is required;
- implementation readiness can be claimed or implied.

## Verdict Format

The first non-empty verdict line must be exactly:

```text
ACCEPT
```

or

```text
BLOCK
```

Then provide rationale, required repairs if blocked, acceptance scope if accepted, remaining
weaknesses, next mandatory frontier, and explicit non-claims.
