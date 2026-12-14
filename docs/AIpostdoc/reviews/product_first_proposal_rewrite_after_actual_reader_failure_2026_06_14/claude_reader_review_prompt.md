# Claude Reader Review Prompt: Product-First Proposal Rewrite

You are a read-only reviewer. Do not edit files. Do not run code. Do not create artifacts.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Read only this rendered-artifact text:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.txt
```

You may also inspect these review-context files:

```text
docs/AIpostdoc/reviews/proposal_reader_rejection_failure_2026_06_14/actual_reader_failure_record.md
docs/AIpostdoc/reviews/product_first_proposal_rewrite_after_actual_reader_failure_2026_06_14/local_focused_checks.md
docs/AIpostdoc/reviews/product_first_proposal_rewrite_after_actual_reader_failure_2026_06_14/local_human_readability_review.md
```

Do not use repo history, plan rows, source TeX, prior acceptance labels, or internal artifact
packages to rescue the proposal. Judge the rendered proposal as a fresh reader.

The previous actual target reader failure was:

```text
1. purpose unclear
2. filenames/internal artifacts confusing
3. achievement target unclear
4. handwavy product substance
5. governance/process feeling without real product substance
```

Review question:

```text
Does the rewritten proposal now pass the product-first front-door test for a skeptical professor or
senior industrial practitioner?
```

You must answer:

1. What is the product in one sentence?
2. Who uses it?
3. What concrete output does the user receive?
4. What decision is the proposal asking the reader to make?
5. Does the first 1-2 pages work without filenames, row IDs, or internal artifact labels?
6. Does it feel like a product proposal or governance/process theater?
7. What negative emotion, if any, does it create: confusion, irritation, suspicion, boredom, desire
   to reject?
8. Is the product substance still handwavy?
9. Would you keep reading after page 2?
10. What one repair, if any, is required before close?

Start with exactly one:

```text
VERDICT: PASS
```

or

```text
VERDICT: REPAIR_REQUIRED
```

Use `REPAIR_REQUIRED` if the old actual-reader failure remains in substance.

Non-claims: your review must not certify proposal acceptance, funding readiness, product
capability, implementation readiness, thesis progress, BGS correctness, runtime/model-file
authorization, `.mod`/YAML authorization, or unsupervised autonomy.
