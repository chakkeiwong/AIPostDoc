# Claude Phase 02 Scorer Contract Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these Phase 02 artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/scorer_contract.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/mutation_matrix.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/manual_self_test_checklist.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_02_local_checks.md`

Question:

Are the scorer contract and mutation matrix adequate as benchmark-instrument controls before any product
comparison?

Focus on material blockers only:

- scorer could pass prose-only traces;
- vetoes can be overridden by partial scores;
- known-bad controls not covered;
- false-positive safe repair missing;
- mutation expected failures underspecified;
- baseline fairness missing;
- non-claims or no-runtime/no-model-file/YAML boundaries missing.

Claude is reviewer only. Acceptance does not authorize product capability, benchmark victory,
implementation readiness, funding readiness, runtime/model-file/YAML actions, or scientific claims.

End with exactly one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```

