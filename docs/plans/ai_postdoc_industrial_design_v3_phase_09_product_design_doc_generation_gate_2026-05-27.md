# V3 Phase 09: Product Design Document Generation Gate

Output:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
```

Contract: create the product design document only from accepted product package artifacts.

Generation condition:

```text
all_required_artifacts_local_PASS
AND comparator_applied_to_all_artifacts_PASS
AND product_design_package_builder_actionability_review_ACCEPT
```

Required sections: product summary, target user/JTBD, MVP and non-MVP, build-path comparison,
recommended first build path, surfaces/workflows, components, schemas/data/state model, APIs/MCP
boundaries, control loop, persistence/resume behavior, failure recovery, EVAL fixtures,
first-sprint plan, risks/open questions, explicit non-claims.

Veto checks:

- design document created before generation condition;
- any major section lacks source artifact basis;
- prose replaces missing artifact content;
- no first build path;
- no fixtures;
- no sprint plan;
- implementation readiness claimed.

Same-artifact repair: patch the product design document until all vetoes clear and final local
verdict is `PASS`.
