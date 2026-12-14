# Industrial Design PDF After Product Design Spine Review Prompt

You are reviewing an AI-PostDoc industrial design thesis/PDF candidate.

Target:

```text
industrial_design_pdf_after_product_design_spine_review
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

## Baseline And Comparator

The accepted product design document is:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
```

The generated thesis/PDF candidate is:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Execution report:

```text
docs/AIpostdoc/reviews/product_design_doc_to_thesis_pdf_2026_05_28/product_design_doc_to_thesis_pdf_integration_completion_report.md
```

The prior problem was that the accepted product design document existed as separate Markdown while
the LaTeX thesis/PDF still opened with older incremental repair chapters. The goal of this review is
to decide whether the rebuilt PDF is now a better industrial design document because the accepted
product design document controls the front spine.

## Required Inspection

Inspect the generated TeX/PDF opening structure and the execution report. Judge the reader-facing
artifact, not just file existence.

Check whether:

1. The thesis opens with a real product design spine.
2. A reader can answer from the body:
   - What is the AI Postdoc Workbench?
   - Who uses it and why?
   - What is the MVP?
   - What is not in MVP?
   - What are the build paths and why PATH-A first?
   - What are the product surfaces/workflows?
   - What are the components?
   - What is the data/state model?
   - What are the APIs/CLI/MCP boundaries?
   - What is the control loop?
   - What are EVAL-01 through EVAL-07?
   - What is the first-sprint plan?
   - How does this differ from a rule-governed doc generator?
3. Later case-study material supports the product design rather than dominating the opening.
4. The product package was not dumped wholesale into the thesis body.
5. The appendix stayed removed, except for at most a short external evidence archive note.
6. The rebuilt PDF reads better than the previous PDF for the goal of a good industrial design
   document.
7. Implementation readiness is not claimed.

## Veto Conditions

Return `BLOCK` if any of these are true:

- no new front-spine chapter/part from the accepted product design document;
- Markdown was appended verbatim rather than integrated;
- the product package was pasted wholesale into the body;
- appendix material returned as thesis filler;
- MVP/build-path/surface/schema/API/EVAL/first-sprint material is absent from the body;
- old case-study chapters still dominate the opening;
- no PDF was generated;
- implementation readiness, production readiness, Phase 7 acceptance, BGS correctness, or
  corrected-model status is claimed;
- the document is merely longer rather than better as an industrial design document.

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
