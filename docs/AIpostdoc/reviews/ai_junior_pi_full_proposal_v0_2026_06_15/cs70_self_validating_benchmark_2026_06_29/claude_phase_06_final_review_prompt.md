# Claude Phase 06 Final Benchmark Adequacy Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these Phase 06 artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/final_benchmark_adequacy_review.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/cs70_close_record.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_06_local_checks.md`

Question:

Does the final CS70 adequacy review honestly classify the benchmark instrument as ready only for later
PR-01 proof-slice implementation/execution, while preserving the missing gaps and non-claim boundaries?

Focus on material blockers only:

- final status implies product capability, benchmark victory, held-out performance, funding readiness, or
  implementation readiness;
- runner/scorer absence, same-model baseline absence, or held-out absence is omitted;
- Claude acceptance is treated as authority;
- seed fixtures are treated as held-out evidence;
- final handoff should be `CS70_BLOCKED_PENDING_NAMED_REPAIR` rather than
  `CS70_BENCHMARK_INSTRUMENT_READY_FOR_PR01_PROOF_SLICE_EXECUTION`;
- the close record omits a material unresolved benchmark-instrument gap.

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
