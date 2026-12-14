# Claude CS71 Phase 02 Mutation Harness Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these CS71 Phase 02 artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/generate_mutation_fixtures.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/score_self_tests.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_score_self_tests.py`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_02_local_checks.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_02_result.md`

Question:

Is the mutation harness adequate as a deterministic Phase 02 benchmark self-test, with honest caveats about
non-PR rows that reify existing negative controls?

Focus on material blockers only:

- not all mutation matrix rows are represented;
- mutation expected-veto matching is subset-based or otherwise too weak;
- mutation fixtures can pass despite intended failure;
- mutation generator creates live forbidden `.mod`, YAML, runtime, or product review artifacts;
- non-PR rows are overclaimed as positive-base single-delta mutations;
- Phase 02 result claims product behavior, benchmark victory, model-mediated behavior, or held-out
  performance.

Claude is reviewer only. Acceptance does not authorize model/API calls, product runtime, package
installation, benchmark victory, product capability, implementation readiness, funding readiness, held-out
performance, runtime/model-file/YAML actions, or scientific claims.

End with exactly one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
