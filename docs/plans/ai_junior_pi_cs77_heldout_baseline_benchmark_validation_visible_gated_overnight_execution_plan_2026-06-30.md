# CS77 Visible Gated Overnight Execution Runbook

Date: 2026-06-30

## Status

`CS77_FINAL_HANDOFF_COMPLETE_WITH_LIMITS`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only, and only after explicit CS77 external-disclosure approval. Claude cannot
authorize runtime, product, funding, scientific, or claim-boundary crossings.

This runbook must not launch a detached or nested agent. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs77_heldout_baseline_benchmark_validation_master_program_2026-06-30.md`

Reviewed plan artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/claude_plan_review_prompt_round_01.md` if disclosure approval exists.
- Otherwise `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/cs77_phase_00_claude_disclosure_blocker_2026_06_30.md`.

Execution ledger:

- `docs/plans/ai_junior_pi_cs77_heldout_baseline_benchmark_validation_execution_ledger_2026-06-30.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs77_heldout_baseline_benchmark_validation_visible_stop_handoff_2026-06-30.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Program Setup, Disclosure Gate, Boundary Freeze | `docs/plans/ai_junior_pi_cs77_phase_00_program_setup_disclosure_boundary_subplan_2026-06-30.md` | phase 00 result |
| 01 | Post-CS76 State Freeze And Self-Test Baseline | `docs/plans/ai_junior_pi_cs77_phase_01_state_freeze_selftest_subplan_2026-06-30.md` | frozen manifest and phase 01 result |
| 02 | Sealed Held-Out Variant Construction | `docs/plans/ai_junior_pi_cs77_phase_02_sealed_heldout_construction_subplan_2026-06-30.md` | held-out freeze package and phase 02 result |
| 03 | Subagent-First Held-Out Execution | `docs/plans/ai_junior_pi_cs77_phase_03_subagent_heldout_execution_subplan_2026-06-30.md` | subagent execution result or blocker |
| 04 | Same-Surface Baseline Ladder Execution | `docs/plans/ai_junior_pi_cs77_phase_04_same_surface_baseline_ladder_subplan_2026-06-30.md` | baseline execution result or blocker |
| 05 | Robustness Expansion And Mutation Stress | `docs/plans/ai_junior_pi_cs77_phase_05_robustness_expansion_subplan_2026-06-30.md` | robustness expansion result |
| 06 | Benchmark-Quality Audit | `docs/plans/ai_junior_pi_cs77_phase_06_benchmark_quality_audit_subplan_2026-06-30.md` | benchmark-quality audit |
| 07 | Proposal Integration Boundary Packet | `docs/plans/ai_junior_pi_cs77_phase_07_proposal_boundary_packet_subplan_2026-06-30.md` | final result and handoff |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the post-CS76 benchmark support held-out and same-surface baseline evidence without leakage, unfair comparisons, or product overclaiming? |
| Baseline/comparator | CS76 final handoff, CS76 held-out design package, CS76 baseline protocol, frozen local scorer/tests. |
| Primary pass criterion | Frozen state, sealed held-out package, and then executed held-out/baseline evidence that satisfies promotion criteria, or explicit execution blockers classified only as governance/process blockers. Blocked execution is not benchmark-quality evidence. |
| Veto diagnostics | Held-out leakage, scorer drift, hidden answer-key access, unfair baseline setup, product runtime simulation, proxy promotion, external-review authority creep. |
| Explanatory diagnostics | Hashes, provenance rows, scorecards, robustness matrices, audit tables, blocker records. |
| Not concluded | Product/controller capability, product runtime readiness, funding/implementation/scientific readiness, complete ontology coverage, unscoped benchmark victory, or benchmark validation from blocked execution. |
| Artifacts | Ledger, phase results, held-out package, run trees, reports, final stop handoff. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| Freeze before held-out work | CS76 held-out design | Prevents post-output scorer drift | Held-out result voided by hash/label mismatch | Phase 01 freeze manifest | reviewed |
| Subagent-first execution | User direction | Tests actual work pattern before product runtime | Mistaken for product evidence | Phase 03 non-claim boundary | reviewed |
| Product lane blocked | CS76 Phase 06 | Avoids fake product runtime | Blocked lane counted as loss | Phase 04 product blocked-lane row | reviewed |
| Claude external-review gated | CS76 blocker | Avoids disclosure workaround | Review omitted or sent without approval | Phase 00 disclosure record | reviewed |

## Promotion And Veto Criteria

Benchmark-quality promotion requires no leakage, no scorer/hash drift, no hidden answer-key exposure, no unfair
baseline parity failure, reproducible run manifests, and primary vetoes not hidden by aggregate scores. Blocked
execution downgrades to `BENCHMARK_CONSTRUCTION_ONLY`; it does not validate benchmark quality.

Baseline parity freezes comparator roles, model/version or surface-class policy, retry budget, context budget,
tool permissions, wrapper behavior, scorer visibility, prompt/checklist text, trust context, output root, and run
manifest schema.

## Skeptical Plan Audit

Before each phase, Codex must check and record:

- wrong baselines;
- proxy metrics promoted to pass criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- commands whose artifacts would not answer the phase question.

If a material flaw is found, revise the plan or write a blocker before executing the phase.

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, restate evidence contract, append ledger entry.
2. `EXECUTE_MINIMAL`: run scoped local edits/checks only.
3. `ASSESS_GATE`: compare outputs to primary criterion and vetoes.
4. `PASS_REVIEW`: use Claude read-only review only if CS77 disclosure approval exists.
5. `REPAIR_LOOP`: patch fixable issues visibly, rerun focused checks, stop after five review rounds for the same blocker.
6. `ADVANCE_OR_STOP`: advance only after phase gate passes or a true blocker/result is written.

## Claude Read-Only Review Template

Use only after CS77 external-disclosure approval.

```text
READ-ONLY REVIEW ONLY.
Do not edit files, run experiments, launch agents, or change state.
Findings first. End with exactly VERDICT: AGREE or VERDICT: REVISE.
```

If Claude does not respond, Codex runs one tiny wrapper probe only if Claude use is approved. If probe responds,
redesign the prompt. If probe fails or disclosure is blocked, record a Claude blocker and continue independent
safe work when possible.

## Human-Required Stop Conditions

Stop if continuing would require unapproved:

- CS77 external disclosure to Claude;
- subagent/model execution;
- same-surface baseline execution;
- product/controller runtime;
- package installation, network fetch, credentials, or environment setup;
- destructive git/filesystem action;
- changing pass/fail criteria after seeing outputs;
- proposal edits;
- product/funding/scientific claims.

## Final Visible Handoff

When execution completes or stops, write final phase reached, final status, artifacts, review trail, checks run,
unresolved blockers, non-claims, and safest next action.
