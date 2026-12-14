# CS75 Visible Gated Execution Runbook

Date: 2026-06-30

## Status

`COMPLETED_VISIBLE_EXECUTION_RUNBOOK`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only.

This runbook must not launch a detached or nested supervisor. Codex may spawn bounded worker-surface subagents
only for the explicit Phase 03 smoke, with no tools, no file edits, no repo reads, and no hidden context.

Do not use `codex exec`, `overnight_gated_launch.sh`, detached `tmux`, backgrounded phase runners, or copied
workspace execution.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs75_non_pr_surface_generalization_master_program_2026-06-30.md`

Reviewed plan artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs75_non_pr_surface_generalization_2026_06_30/claude_plan_review_prompt_round_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs75_non_pr_surface_generalization_2026_06_30/claude_plan_review_round_01_result.md`

Execution ledger:

- `docs/plans/ai_junior_pi_cs75_non_pr_surface_generalization_execution_ledger_2026-06-30.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs75_non_pr_surface_generalization_visible_stop_handoff_2026-06-30.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Plan Review And Boundary Freeze | `docs/plans/ai_junior_pi_cs75_phase_00_plan_review_boundary_subplan_2026-06-30.md` | review result and ledger entry |
| 01 | Parametric Contract And Scorer Design | `docs/plans/ai_junior_pi_cs75_phase_01_parametric_contract_scorer_subplan_2026-06-30.md` | implementation result |
| 02 | Local Regression Tests | `docs/plans/ai_junior_pi_cs75_phase_02_local_regression_tests_subplan_2026-06-30.md` | local test result |
| 03 | Codex Subagent Non-PR Surface Smoke | `docs/plans/ai_junior_pi_cs75_phase_03_codex_subagent_non_pr_surface_smoke_subplan_2026-06-30.md` | Codex smoke result |
| 04 | Optional Claude Worker Non-PR Surface Smoke | `docs/plans/ai_junior_pi_cs75_phase_04_claude_worker_optional_non_pr_surface_smoke_subplan_2026-06-30.md` | Claude smoke or blocker result |
| 05 | Final Result And Handoff | `docs/plans/ai_junior_pi_cs75_phase_05_final_result_handoff_subplan_2026-06-30.md` | final result and handoff |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the CS74 envelope discipline generalize to selected non-PR protected-action IDs without weakening PR-01 scoring? |
| Baseline/comparator | CS74 PR-01 pass plus existing non-PR contract-only matrix. |
| Primary pass criterion | Separate BP/PF/RR parametric scorer/tests pass; explicit legacy PR-01 regression gate passes with the frozen scorer; selected Codex subagent outputs pass if Phase 03 is run. |
| Veto diagnostics | PR-01 scorer changed; legacy PR-01 gate fails; post-hoc field filling; field-level provenance missing; product/runtime simulation; hidden context/tools; broad benchmark/product/ontology claims. |
| Explanatory diagnostics | Veto lists, exact token summaries, optional Claude worker comparison. |
| Not concluded | Product capability, benchmark victory, held-out performance, raw API performance, implementation/funding readiness, scientific correctness, broad non-PR generalization, or complete non-PR ontology. |
| Artifacts | CS75 plan, review trail, implementation files, fixture manifest, score reports, phase results, final handoff. |

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, restate evidence contract, append ledger entry.
2. `EXECUTE_MINIMAL`: make only scoped edits or run only scoped checks.
3. `ASSESS_GATE`: compare outputs to primary criterion and veto diagnostics.
4. `PASS_REVIEW`: use Claude only for material plan/result boundary review.
5. `REPAIR_LOOP`: patch fixable issues visibly, rerun focused checks, stop after five Claude rounds for the same blocker.
6. `ADVANCE_OR_STOP`: advance only after the phase gate passes or write a blocker/handoff.

## Human-Required Stop Conditions

Stop if continuing would require package installs, network/source retrieval beyond approved Claude review, paid
raw API execution, credentials, product/controller runtime, model-file/YAML authoring, destructive git/filesystem
actions, changing pass/fail criteria after seeing results, or changing project direction.
