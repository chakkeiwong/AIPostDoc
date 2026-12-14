# Product Concept Package Builder-Actionability Review Prompt

Review target:

```text
product_concept_package_builder_actionability_review
```

Active lane: AI-PostDoc industrial design thesis writing/governance only.

Do not evaluate BGS foundation control, corrected-model claims, implementation readiness, or
production readiness.

Review artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_concept_package.md
```

Controlling program:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
```

Question:

Can this Product Concept Package authorize thesis rewriting by giving a small engineering team a
real product concept and first implementation slice?

Required verdict format:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: BLOCK
```

Reject if any veto diagnostic holds:

- a small engineering team cannot tell what to build first;
- case defects are recorded but not answered by product behavior;
- product surfaces/workflows are not concrete enough for a human to understand;
- components/data/API/tickets/test consequences are generic;
- appendix is retained or rehabilitated instead of removed/externalized;
- a rule-governed document generator could pass the evaluation;
- row presence substitutes for product quality;
- package acceptance could be transferred to Phase 7, monograph completion, implementation
  readiness, or production readiness.

Required review sections:

1. verdict;
2. whether a builder can start from this package;
3. table mapping at least five case defects to product response and ticket/test;
4. surface/workflow adequacy verdict;
5. appendix deletion/externalization verdict;
6. anti-doc-generator evaluation verdict;
7. whether thesis rewriting is authorized;
8. explicit non-claims.

Non-claims to preserve:

- no Phase 7 acceptance;
- no thesis progress certification;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.
