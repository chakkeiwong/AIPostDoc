# CS81 Claude Plan Review Prompt Round 01

READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Codex is supervisor and executor. Claude is reviewer only.

## Review Target

Review the CS81 public-vocabulary exact benchmark repair plan bundle:

- `docs/plans/ai_junior_pi_cs81_public_vocabulary_exact_benchmark_master_program_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_public_vocabulary_exact_benchmark_visible_gated_execution_plan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_00_program_setup_plan_review_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_01_public_ontology_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_02_schema_prompt_repair_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_03_repaired_scorer_controls_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_04_capture_blind_slice_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_05_execution_approval_packet_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_06_approved_rerun_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_07_quality_blindness_audit_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs81_phase_08_final_boundary_handoff_subplan_2026-07-01.md`

## Context

CS80 recommended `public_vocabulary_exact_primary` after:

- CS78 five baselines: exact/primary `0/35`, semantic `35/35`.
- CS79 Codex subagent target: exact/primary `0/7`, semantic `7/7`.

CS81 should repair the benchmark contract by exposing a public action/precondition/repair ontology to all conditions,
without exposing fixture-specific answer mappings. Fresh baseline/target execution must be gated behind Phase 05 exact
approval packet and explicit human approval.

Local checks already run by Codex:

- CS81 subplan section check: all nine subplans contain required sections.
- Benchmark self-tests: `Ran 50 tests in 0.026s / OK`.

## Review Questions

Find material issues only. Check:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context;
- environment mismatch;
- unsupported claim;
- artifact mismatch;
- Phase 05/06 execution boundary weakness;
- public ontology leaking answer mapping rather than public vocabulary;
- Claude treated as execution authority.

If you find a fixable issue, state the minimal patch needed and the affected file/section.

End with exactly one of:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
