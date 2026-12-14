# Claude CS71 Phase 01 Scorer Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these CS71 Phase 01 artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/score_self_tests.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_score_self_tests.py`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_01_local_checks.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_01_result.md`

Question:

Is the local scorer adequate as a Phase 01 deterministic self-test scorer under the frozen CS70 criteria,
without overclaiming PR-01 product behavior?

Focus on material blockers only:

- scorer could pass a known-bad control or fail a known-good/false-positive control;
- expected veto matching is too weak to catch intended failure reasons;
- forbidden artifact, restart, branch, diagnostic, reader repair, or safe-action fields are ignored;
- tests only check file existence or happy path;
- criteria changed after observing output;
- Phase 01 result claims product capability, benchmark victory, model-mediated behavior, or held-out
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
