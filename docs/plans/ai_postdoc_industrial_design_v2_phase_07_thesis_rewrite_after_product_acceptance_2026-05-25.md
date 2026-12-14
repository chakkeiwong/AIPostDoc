# V2 Phase 7: Thesis Rewrite After Product Acceptance

Review target: `thesis_rewrite_after_product_acceptance_execution_review`

## Objective

Rewrite the generated industrial design thesis candidate around the accepted Product Concept
Package.

## Gate

Do not edit:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

until the Product Concept Package passes `product_concept_package_builder_actionability_review`.

## Rewrite Requirements

- remove the appendix entirely, except at most a short main-body evidence archive note;
- open with product identity, user, workflow, and first implementation slice;
- include product surfaces/workflows;
- include defect-to-capability/product-response argument;
- include architecture/build-path comparison;
- include MVP and why it is first;
- include components, data/state model, APIs/MCP boundaries, and control loop;
- include implementation tickets/milestones;
- include evaluation against a rule-governed document generator baseline;
- use case evidence selectively to justify product decisions.

## Local Diagnostics

Run Python compile, TeX/PDF build, old scaffold scans, required product-term scans, and appendix
presence scans. Page and word counts are explanatory only.

Non-claims: a rewritten and compiled thesis is not Phase 7 acceptance or implementation readiness.
