# AI Postdoc Product Design Document Junior PI Review Prompt

Date: 2026-05-27

Review target:

```text
ai_postdoc_product_design_document_junior_pi_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design governance only.
```

Do not review or certify BGS foundation control, BGS correctness, corrected-model status,
implementation readiness, production readiness, Phase 7 acceptance, monograph completion, thesis
integration, or unrelated governance lanes.

## Artifacts To Review

Product design document:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
```

Accepted product package:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_design_package_2026_05_27/
```

Package review:

```text
docs/AIpostdoc/reviews/junior_pi_product_design_2026_05_27/product_design_package_builder_actionability_claude_review.md
```

Comparator:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_design_package_2026_05_27/product_design_comparator_rubric.md
```

## Review Question

Does the document now read like a real product design document rather than thesis/governance prose,
and can a builder understand what to build first?

## Required Checks

Return `ACCEPT` only if:

1. The document is generated from the accepted product package and names source artifacts for major
   sections.
2. The document states the product, target user, job-to-be-done, MVP, non-MVP, build-path
   comparison, and recommended first build path.
3. It includes concrete product surfaces/workflows.
4. It includes components, schemas/data/state model, APIs/CLI/MCP boundaries, control loop,
   persistence/resume behavior, and failure recovery.
5. It includes EVAL-01 through EVAL-07 with inputs/expected behavior/doc-generator failure.
6. It includes a first-sprint plan with modules/files/tests and what should be built first.
7. It applies or cites the product comparator/rubric.
8. It does not claim implementation readiness, code existence, production readiness, Phase 7
   acceptance, thesis integration, BGS correctness, or corrected-model status.

## Negative Controls

Return `BLOCK` if:

- the document reads mainly as thesis/governance prose;
- a builder cannot identify the first sprint;
- surfaces/workflows are missing or abstract;
- schemas or APIs lack examples/failure cases;
- EVAL fixtures lack inputs or expected behavior;
- doc-generator baseline is not separated;
- major sections lack accepted artifact basis;
- the document could have been written without the product package;
- implementation readiness or code existence is claimed or implied.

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
