# Product Thesis Generation Package Review Prompt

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
product_thesis_generation_package_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Do not certify Phase 7 acceptance, monograph completion, PATH-A code existence, implementation
readiness, production readiness, BGS correctness, or corrected-model status.

## Package Under Review

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_thesis_generation_package_2026_05_28/
```

Required files:

```text
product_thesis_one_page_narrative.md
product_taste_rubric.md
chapter_deletion_subordination_matrix.md
architecture_diagram_spec.md
end_to_end_user_workflow_walkthrough.md
schema_api_test_excerpt_pack.md
thesis_structure_map.md
old_chapter_retention_justification_matrix.md
no_appendix_enforcement_check.md
pdf_comparison_rubric.md
```

Governance accepted:

```text
docs/AIpostdoc/reviews/v4_artifact_first_product_design_thesis_2026_05_28/v4_artifact_first_thesis_generator_governance_claude_review.md
```

## Review Question

Is this package strong enough to drive a new reader-facing industrial design thesis/PDF that is
materially better than the current accepted PDF-spine candidate?

Specifically, does it have enough deletion authority and product taste to prevent old case-study
chapters from surviving by inertia?

## Veto Conditions

Return `BLOCK` if any are true:

- any required artifact is missing;
- any artifact lacks final PASS/BLOCK verdict;
- package permits thesis rewrite before review acceptance;
- product, title, abstract, or opening remain BGS-first;
- product taste rubric is advisory rather than veto authority;
- deletion/subordination matrix retains all inherited chapters;
- retained chapters lack named product decision/component/workflow/schema/API/test/roadmap ties;
- architecture diagram spec is vague prose rather than nodes/edges/state/boundaries;
- workflow walkthrough lacks user action, state change, diagnostic, repair, review/frontier;
- schema/API/test pack lacks concrete examples;
- thesis structure map keeps old chapter lineage as the organizing structure;
- appendix can return;
- PDF comparison rubric treats page/word count as quality;
- implementation readiness is claimed.

After the verdict, provide:

- rationale;
- acceptance scope if accepted;
- blocking reasons and same-artifact repair frontier if blocked;
- named weaknesses even if accepted;
- explicit non-claims.
