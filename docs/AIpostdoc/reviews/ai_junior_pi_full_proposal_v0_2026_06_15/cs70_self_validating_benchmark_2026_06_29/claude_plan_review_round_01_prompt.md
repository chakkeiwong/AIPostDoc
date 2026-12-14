# Claude Plan Review Round 01 Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

You are reviewing a Codex-supervised CS70 plan for improving the AI Junior PI benchmark by adding
benchmark self-tests. Codex remains supervisor and executor. Claude is reviewer only.

Please inspect these named artifacts in the repository, but do not reproduce or quote them at length:

- `docs/plans/ai_junior_pi_cs70_self_validating_benchmark_master_program_2026-06-29.md`
- `docs/plans/ai_junior_pi_cs70_self_validating_benchmark_visible_gated_overnight_execution_plan_2026-06-29.md`
- `docs/plans/ai_junior_pi_cs70_phase_00_program_setup_validity_contract_subplan_2026-06-29.md`
- `docs/plans/ai_junior_pi_cs70_phase_01_self_test_controls_subplan_2026-06-29.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/local_plan_structure_check_2026_06_29.md`

Target class:

```text
cs70_self_validating_benchmark_plan_boundary_review
```

Review question:

```text
Is this plan safe and sufficient to launch Phase 00 and then Phase 01 without turning benchmark self-tests
into product-capability claims, without using Claude as execution authority, and without stopping for no
valid reason?
```

Check, findings first:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context after CS69;
- environment/permission mismatch;
- unsupported product/benchmark/funding/scientific claim;
- artifact mismatch between master program, visible runbook, Phase 00, and Phase 01;
- whether each Phase 00/01 handoff condition is concrete enough to prevent vague closeout;
- whether the repair loop follows the user's requested protocol.

Claude is not an execution authority. Acceptance under this target cannot authorize product capability,
benchmark victory, implementation readiness, funding readiness, runtime/model-file/YAML actions,
scientific claims, detached execution, or crossing human decision boundaries.

End with exactly one of:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```

