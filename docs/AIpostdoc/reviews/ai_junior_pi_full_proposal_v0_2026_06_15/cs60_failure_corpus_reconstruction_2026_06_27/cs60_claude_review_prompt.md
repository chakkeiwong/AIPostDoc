# CS60 Claude Read-Only Review Prompt

You are Claude acting as a read-only skeptical reviewer for a Codex-supervised CS60 study package.
Do not edit files. Do not propose final proposal prose. Review the artifacts and return a concise but
substantive verdict.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Artifacts to review:

```text
docs/plans/ai_junior_pi_cs60_failure_corpus_reconstruction_plan_2026-06-27.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_failure_corpus_inventory.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_failure_family_atlas.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_prevention_mechanism_map.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_benchmark_regression_suite.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_proposal_translation_map.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/cs60_adversarial_depth_review.md
```

Review questions:

1. Does this package materially improve over the failed thin CS58/CS59 case-study attempt, or is it
   still mostly slogans?
2. Are the major recurring failure families concrete enough: problem, attempted controls, recurrence
   mechanism, changed action authority, product object/gate/interface/test?
3. Does the package fairly handle the fact that prior local controls sometimes worked but did not
   compose?
4. Does the benchmark suite treat strong prompts, skill files, reset memos, templated audits, and thin
   wrappers as serious baselines that can win or tie?
5. Is the proposal translation map likely to keep future public chapters human-readable, or does it risk
   dragging artifact vocabulary back into the proposal?
6. What are the top must-fix issues before proposal-chapter rewriting?

Return:

```text
VERDICT: ACCEPT_WITH_LIMITS | REPAIR_REQUIRED | REJECT
Top strengths:
Top weaknesses:
Must-fix before proposal rewrite:
Optional improvements:
Overclaim check:
```

Remember: CS60 is not final proposal prose, not product capability evidence, not benchmark execution,
and not final proposal readiness.

