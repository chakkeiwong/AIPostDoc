# Claude Read-Only Review Prompt: AI Junior PI Benchmark Contract Repair

You are a skeptical funding-panel technical reviewer. Do not edit files.

Review these files:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/plans/ai_junior_pi_benchmark_contract_repair_2026-06-17.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bgs_failure_archaeology_matrix.md
```

Focus only on the new proposal section:

```text
AI Junior PI Benchmark Contract
```

Question:

```text
Does the benchmark contract make the AI Junior PI proposal falsifiable and reviewer-convincing
enough that the project cannot drift indefinitely after funding?
```

You must check:

- Are the baselines strong enough, especially prompt/skill/checklist/reset-memo baselines using the
  same model?
- Are the benchmark families concrete and derived from the repeated BGS/proposal failures?
- Are the primary score, veto failures, thresholds, held-out suite, and no-go conditions specific
  enough?
- Does the benchmark explain what success means to a skeptical reviewer?
- Does it avoid benchmark theater, artifact-count theater, and governance-flavored non-substance?
- What are the two strongest remaining reviewer-killer objections, if any?

Return one of:

```text
PASS
PASS_WITH_LIMITS
BLOCK
```

If `PASS_WITH_LIMITS` or `BLOCK`, list at most three must-fix issues. Keep the review compact.
