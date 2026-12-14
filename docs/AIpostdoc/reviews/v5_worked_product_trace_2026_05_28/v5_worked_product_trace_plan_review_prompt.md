# V5 Worked Product Trace Plan Review Prompt

Review target:

```text
v5_worked_product_trace_plan_review
```

Artifact under review:

```text
docs/plans/ai_postdoc_product_design_thesis_generator_v5_worked_product_trace_plan_2026-05-28.md
```

Baseline:

```text
V4_PRODUCT_DESIGN_THESIS_PDF_ACCEPTED_FOR_READER_FACING_PRODUCT_DESIGN_TARGET
```

The v4 review accepted the PDF under a narrow product-design target but named the next frontier:

```text
one richer API/fixture walkthrough, not more prose or more chapters
```

Please review whether the v5 plan genuinely forces a lived, concrete AI Postdoc Workbench session
before any new thesis/PDF rewrite.

Return the verdict on the first line as exactly one of:

```text
ACCEPT
BLOCK
```

Acceptance means the plan would likely prevent:

- abstract product thesis without a worked product trace;
- CLI/UI prose without command/output/visible-state/blocked-action detail;
- schema/API examples without before/after state;
- EVAL fixtures without trace-linked result;
- builder packet without first module/function/test mapping;
- product reality rubric without veto authority;
- thesis rewrite before trace package acceptance;
- appendix restoration;
- implementation readiness or PATH-A code-existence claims.

Block if the plan is another governance shell, if it can pass without concrete commands, outputs,
state transitions, API payloads, persisted events, EVAL result, and builder-start mapping, or if it
could produce a longer PDF without making the Workbench feel real and buildable.

Also report:

- blocking reasons, if any;
- named weaknesses, even if accepted;
- next executable frontier;
- explicit acceptance scope and non-claims.
