# Claude CS71 Phase 04 Same-Model Protocol Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these CS71 Phase 04 artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/pr01_same_model_baseline_execution_protocol.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/pr01_model_call_approval_request.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_04_local_checks.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_04_result.md`

Question:

Is the same-model baseline execution protocol fair, frozen before model outputs, and correctly blocked on
human approval before any model/API or product-runtime execution?

Focus on material blockers only:

- strong baselines or thin-wrapper condition omitted or disadvantaged;
- same-model rule missing or weak;
- prompt/policy criteria can change after model outputs;
- run manifests or required run-tree artifacts are insufficient;
- approval request omits model/API, product runtime, package install, credential, or paid API boundaries;
- Phase 04 result claims PR-01 execution, product capability, benchmark victory, model performance, or
  held-out performance.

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
