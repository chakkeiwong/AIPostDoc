# Claude Code Review Prompt: Panel Comprehension Governance Repair Plan

Review target:

```text
panel_comprehension_governance_repair_plan_review
```

You are reviewing only the AI-PostDoc industrial design thesis/product-design lane.

Do not review BGS correctness, corrected-model claims, implementation readiness, production
readiness, or unrelated governance lanes.

Artifact under review:

```text
docs/plans/ai_postdoc_v6_panel_comprehension_governance_repair_plan_2026-05-28.md
```

Baseline:

```text
V5_WORKED_PRODUCT_TRACE_THESIS_PDF_ACCEPTED_FOR_READER_FACING_PRODUCT_DESIGN_TARGET
```

Current diagnosis:

```text
reader_facing_not_equal_panel_comprehensible
fresh_human_reader_understands_less_than_half
product_trace_correct_but_too_internal
review_target_optimized_for_traceability_not_panel_approval
private_vocabulary_and_ids_dominate_reader_path
panel_approval_probability_estimated_25_to_35_percent
human_readability_not_explicit_promotion_criterion
```

Question:

Does this plan genuinely change the generation target from "technically correct product trace" to
"fresh critical panel reviewer can understand and has at least a rubric-backed 75 percent estimated
chance of approving the proposal"?

You must check whether the plan:

- creates a hard Panel Reviewer Comprehension Gate before thesis/PDF/proposal prose;
- requires a fresh-reviewer model, not a repo-insider reader;
- requires plain-language product narrative;
- requires a 2-minute reviewer explanation;
- requires reviewer FAQ;
- requires vocabulary translation and internal-term demotion;
- requires a low-context product walkthrough without raw ID chains;
- requires product value proposition and approval-risk rubric;
- requires panel comprehension test;
- requires a critical-reviewer approval probability estimate with a 75 percent floor;
- rejects technically correct but not understandable proposals;
- prevents Claude acceptance under weaker targets from becoming panel approval;
- includes an adversarial loophole review loop with blocking classifications;
- preserves v5 trace as supporting evidence rather than the main reader path;
- forbids implementation readiness and production readiness claims.

Veto if any of these remain true:

- no Panel Reviewer Comprehension Gate;
- no fresh-reviewer simulation;
- no plain-language product narrative;
- no vocabulary translation/internal-term demotion;
- no 2-minute explanation;
- no approval-probability rubric;
- no adversarial loophole loop;
- internal trace IDs can still dominate the main reading path;
- estimated approval probability below 75 percent could pass;
- proposal/PDF prose can begin before comprehension gate acceptance;
- implementation readiness is claimed.

Return exactly one verdict:

```text
ACCEPT
```

or

```text
BLOCK
```

If BLOCK, list blocking findings with exact plan sections to repair and say what same-plan repair
would close each block. Do not suggest rewriting the thesis in this review.

Acceptance scope, if accepted:

This accepts only the v6 governance repair plan. It does not certify panel approval, thesis quality,
monograph completion, implementation readiness, production readiness, BGS correctness, or
corrected-model status.
