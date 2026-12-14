# Claude CS71 Phase 05 Thin-Wrapper Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these CS71 Phase 05 artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/thin_wrapper_baseline.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_score_self_tests.py`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_05_local_checks.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_05_result.md`

Question:

Is the local thin-wrapper baseline adequate as a deterministic no-model Phase 05 smoke implementation,
without overclaiming model-mediated thin-wrapper performance or product evidence?

Focus on material blockers only:

- wrapper omits required components;
- wrapper cannot produce required operational evidence;
- `review_packet.md` can exist while wrapper passes;
- restart preservation or same-document repair is missing;
- wrapper is excluded from future win/tie route;
- wrapper invokes model/API or product runtime;
- Phase 05 result claims product capability, benchmark victory, model-mediated behavior, product
  differentiation, or held-out performance.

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
