# Claude Read-Only Review Prompt: Exact Benchmark Suite Supplement

You are a skeptical funding-panel technical reviewer. Do not edit files.

Review:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Focus on whether the benchmark supplement fixes this objection:

```text
The proposal has benchmark slogans, but not exact benchmarks, fixture inputs, forbidden outputs,
or tests a reviewer can inspect.
```

Return one of:

```text
PASS
PASS_WITH_LIMITS
BLOCK
```

Check:

- Are the eight benchmark cards concrete enough to inspect?
- Do they include task inputs, baseline temptations, required AI Junior PI behavior, forbidden
  outputs, pass conditions, vetoes, and test sketches?
- Does the proposal now point to the supplement clearly?
- What are at most three remaining reviewer-killer objections?

Keep the review compact.
