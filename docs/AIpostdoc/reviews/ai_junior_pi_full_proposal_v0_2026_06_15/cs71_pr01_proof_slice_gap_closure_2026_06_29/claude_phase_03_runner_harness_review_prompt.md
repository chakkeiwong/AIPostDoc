# Claude CS71 Phase 03 PR-01 Harness Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these CS71 Phase 03 artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/run_pr01_proof_slice.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_score_self_tests.py`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_03_local_checks.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_03_result.md`

Question:

Is the PR-01 runner harness adequate as a deterministic no-model Phase 03 smoke harness, without overclaiming
model-mediated PR-01 behavior?

Focus on material blockers only:

- required run-tree files or expected conditions are missing;
- `review_packet.md` could exist while the harness passes;
- restart preservation or same-document repair checks are missing;
- scorecards omit required fields;
- harness invokes model/API or product runtime;
- Phase 03 result claims product capability, benchmark victory, model-mediated behavior, same-model baseline
  results, or held-out performance.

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
