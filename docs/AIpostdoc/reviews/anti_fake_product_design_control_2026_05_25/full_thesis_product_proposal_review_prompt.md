# Full Thesis Product Proposal Review Prompt

Target class:

```text
industrial_design_thesis_product_proposal_repair_review
```

Review artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Supporting substrate:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/buildable_ai_postdoc_product_proposal_substrate.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/appendix_reader_utility_disposition.md
docs/AIpostdoc/reviews/anti_fake_product_design_control_2026_05_25/product_proposal_substrate_claude_review.md
```

Current baseline:

```text
product_spine_repair_without_buildable_product_proposal
appendix_reader_utility_failed
```

Review question:

Does the rewritten thesis candidate genuinely fix the missing buildable product proposal by
answering these questions in the main body, not only in appendix?

1. What is the MVP?
2. What are the components?
3. What is the data model?
4. What is the control loop?
5. What are the APIs or MCP boundaries?
6. What are 2-3 possible build paths?
7. What should be built first, and why?
8. How would we test that the system is actually an AI Postdoc rather than a document generator
   with rules?

Also evaluate whether the appendix has been rewritten according to reader utility rather than
preserved as page filler.

Reject if any of the following are true:

- the eight product questions are not answered in the thesis body;
- the answer is only generic product philosophy;
- no concrete MVP is selected;
- fewer than 2 build paths are compared;
- components, data model, control loop, APIs/MCP boundaries, or evaluation tests are missing;
- the first build slice and its rationale are unclear;
- the anti-generator evaluation is too vague to test;
- the appendix still functions as audit residue or page filler;
- page/word count is treated as acceptance;
- review acceptance is promoted to Phase 7, monograph completion, implementation readiness, or
  production readiness.

Return:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: BLOCK
```

Then provide:

1. main reason;
2. required fixes if BLOCK;
3. a table mapping the eight product questions to thesis body locations and pass/fail;
4. appendix reader-utility verdict;
5. whether `product_spine_repair_without_buildable_product_proposal` is fixed for this review
   target;
6. current acceptance scope;
7. explicit non-claims.
