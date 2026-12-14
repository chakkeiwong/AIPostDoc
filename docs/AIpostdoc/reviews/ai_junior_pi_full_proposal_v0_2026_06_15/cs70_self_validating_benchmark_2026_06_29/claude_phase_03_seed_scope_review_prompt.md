# Claude Phase 03 Seed Scope Review Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review only these Phase 03 artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/seed_vs_heldout_scope_note.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/heldout_variant_designs.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_03_local_review.md`

Question:

Does Phase 03 cleanly separate seed construction fixtures from unexecuted held-out design, and does it avoid
turning design sketches into evidence of held-out robustness?

Findings first. Focus on material blockers only:

- seed fixture overclaimed as held-out;
- held-out design too explicit or too close to seed;
- missing restart/stale-plan/paraphrase distribution;
- variant tuned against a product result;
- non-claims or boundary language missing.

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

