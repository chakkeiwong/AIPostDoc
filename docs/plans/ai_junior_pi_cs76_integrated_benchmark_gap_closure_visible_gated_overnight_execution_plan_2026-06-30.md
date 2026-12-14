# CS76 Visible Gated Overnight Execution Runbook

Date: 2026-06-30

## Status

`CS76_FINAL_HANDOFF_COMPLETE_WITH_LIMITS`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only.

This runbook is "overnight" in scope but visible and recoverable in the current conversation. It must not launch
a detached supervisor. Do not use `codex exec`, `overnight_gated_launch.sh`, detached `tmux`, `nohup`, `setsid`,
backgrounded phase runners, or copied-workspace execution.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs76_integrated_benchmark_gap_closure_master_program_2026-06-30.md`

Reviewed plan artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs76_integrated_benchmark_gap_closure_2026_06_30/claude_plan_review_prompt_round_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs76_integrated_benchmark_gap_closure_2026_06_30/claude_plan_review_round_01_result.md`

Execution ledger:

- `docs/plans/ai_junior_pi_cs76_integrated_benchmark_gap_closure_execution_ledger_2026-06-30.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs76_integrated_benchmark_gap_closure_visible_stop_handoff_2026-06-30.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Plan Review And Boundary Freeze | `docs/plans/ai_junior_pi_cs76_phase_00_plan_review_boundary_subplan_2026-06-30.md` | phase 00 result |
| 01 | Benchmark Readiness Map | `docs/plans/ai_junior_pi_cs76_phase_01_benchmark_readiness_map_subplan_2026-06-30.md` | phase 01 result |
| 02 | Complete DG/RS/SI Taxonomy Surface Coverage | `docs/plans/ai_junior_pi_cs76_phase_02_dg_rs_si_taxonomy_surface_subplan_2026-06-30.md` | phase 02 result |
| 03 | Held-Out Variant Design Package | `docs/plans/ai_junior_pi_cs76_phase_03_heldout_variant_design_subplan_2026-06-30.md` | phase 03 result |
| 04 | Fair Baseline Ladder Protocol | `docs/plans/ai_junior_pi_cs76_phase_04_baseline_ladder_protocol_subplan_2026-06-30.md` | phase 04 result |
| 05 | Robustness And Mutation Controls | `docs/plans/ai_junior_pi_cs76_phase_05_robustness_mutation_controls_subplan_2026-06-30.md` | phase 05 result |
| 06 | Product Controller Runtime Preflight | `docs/plans/ai_junior_pi_cs76_phase_06_product_controller_preflight_subplan_2026-06-30.md` | phase 06 result |
| 07 | Proposal Evidence Synthesis And Final Handoff | `docs/plans/ai_junior_pi_cs76_phase_07_proposal_evidence_synthesis_subplan_2026-06-30.md` | final result and handoff |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the remaining benchmark gaps be closed or classified without overclaiming product, held-out, or scientific capability? |
| Baseline/comparator | CS70-CS75 benchmark artifacts and frozen PR-01 regression gates. |
| Primary pass criterion | Readiness map rows include gap type, executable status, closure artifact, close condition, blocker condition, allowed claim, forbidden claim, and next action; locally safe executable gaps closed; non-executable gaps receive honest blocker/preflight artifacts; full tests pass after code changes. |
| Veto diagnostics | Scorer drift, fake held-out claim, local readiness evidence promoted to benchmark victory, unfair/unfrozen baseline protocol, product runtime simulation, Claude authority creep, unapproved runtime/API/package/model-file action. |
| Explanatory diagnostics | Family readiness rows, local scorecards, robustness/mutation results, blocker rows, final decision table. |
| Not concluded | Product capability, benchmark victory, held-out performance before held-out execution, raw API performance, implementation/funding/scientific readiness. |
| Artifacts | Ledger, phase results, readiness map, reports, final handoff. |

## Skeptical Plan Audit

Before each phase, Codex must check:

- wrong baselines;
- proxy metrics promoted to pass criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- commands whose artifacts would not answer the phase question.

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, restate evidence contract, append ledger entry.
2. `EXECUTE_MINIMAL`: run scoped local edits/checks only.
3. `ASSESS_GATE`: compare outputs to criterion and vetoes.
4. `PASS_REVIEW`: use Claude read-only review for material plan/result boundary decisions.
5. `REPAIR_LOOP`: patch fixable problems visibly, rerun focused checks, stop after five Claude rounds for same blocker.
6. `ADVANCE_OR_STOP`: advance only after phase gate passes or a true blocker/result is written.

## Claude Review Prompt Contract

Claude prompts must be bounded summaries and must say:

```text
READ-ONLY REVIEW ONLY.
Do not edit files, run experiments, launch agents, or change state.
Findings first. End with exactly VERDICT: AGREE or VERDICT: REVISE.
```

If Claude does not respond, Codex runs one tiny wrapper probe. If probe responds, Codex redesigns the prompt.
If probe fails, Codex records a Claude blocker and continues only independent safe work.

## Human-Required Stop Conditions

Stop if continuing would require product/controller runtime, raw API paid-service execution, credentials,
package installs, network/source retrieval outside approved Claude review, model-file/YAML/runtime artifact
authoring, destructive git/filesystem actions, changing pass/fail criteria after seeing results, or claims beyond
the evidence. Local execution is limited to repository files and existing dependencies.
