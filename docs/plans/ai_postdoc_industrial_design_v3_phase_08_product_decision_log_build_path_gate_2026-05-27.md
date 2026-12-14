# V3 Phase 08: Product Decision Log / Build-Path Gate

Outputs:

```text
product_design_package_2026_05_27/product_decision_log.md
product_design_package_2026_05_27/product_design_comparator_rubric.md
```

Contract: compare build paths and define the hard product-design comparator.

Required build paths: PATH-A local Workbench CLI/library, PATH-B MCP orchestration service,
PATH-C IDE/research-editor plugin.

Decision log required content: criteria, comparison table, recommended MVP path, rejected-path
reasons, risks, open questions.

Comparator required dimensions: builder actionability, user workflow concreteness, surface
specificity, schema example completeness, API failure behavior, fixture testability, sprint
estimability, doc-generator separation, non-readiness discipline.

Veto checks:

- fewer than three build paths;
- no decision criteria;
- no recommended MVP path;
- rejected paths lack reasons;
- comparator lacks dimensions;
- comparator lacks thresholds;
- comparator lacks negative controls;
- comparator lacks authority to veto package/document acceptance.

Same-artifact repair: patch the decision log and rubric until all vetoes clear and final verdict is
`PASS` in both artifacts.
