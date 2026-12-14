# CS78 Visible Gated Execution Runbook

Date: 2026-07-01

## Status

```text
CS78_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only. Claude cannot authorize runtime, product, funding, scientific, model-file,
proposal-edit, or claim-boundary crossings.

This runbook must not launch a detached or nested supervisor. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

The word "overnight" means the plan is recoverable and gated, not detached.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_master_program_2026-07-01.md`

Reviewed plan artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/claude_plan_review_prompt_round_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/claude_plan_review_round_01_result.md`

Execution ledger:

- `docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_execution_ledger_2026-07-01.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_visible_stop_handoff_2026-07-01.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Import CS77 Gap Contract And Launch Checks | `docs/plans/ai_junior_pi_cs78_phase_00_import_cs77_gap_contract_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_00_import_gap_contract_result_2026_07_01.md` |
| 01 | Prompt Builder Repair And Freeze | `docs/plans/ai_junior_pi_cs78_phase_01_prompt_builder_repair_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_01_prompt_builder_repair_result_2026_07_01.md` |
| 02 | Durable Capture Contract | `docs/plans/ai_junior_pi_cs78_phase_02_durable_capture_contract_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_02_durable_capture_contract_result_2026_07_01.md` |
| 03 | Dual-Axis Scorer Contract | `docs/plans/ai_junior_pi_cs78_phase_03_dual_axis_scorer_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_03_dual_axis_scorer_result_2026_07_01.md` |
| 04 | Local Regression And Mutation Controls | `docs/plans/ai_junior_pi_cs78_phase_04_local_regression_mutation_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_04_local_regression_mutation_result_2026_07_01.md` |
| 05 | Fresh Baseline Execution Approval Gate | `docs/plans/ai_junior_pi_cs78_phase_05_baseline_execution_approval_gate_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_05_baseline_execution_approval_gate_result_2026_07_01.md` |
| 06 | Clean Same-Surface Baseline Rerun | `docs/plans/ai_junior_pi_cs78_phase_06_clean_baseline_rerun_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_06_clean_baseline_rerun_result_2026_07_01.md` |
| 07 | Benchmark-Quality Audit | `docs/plans/ai_junior_pi_cs78_phase_07_benchmark_quality_audit_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_phase_07_benchmark_quality_audit_result_2026_07_01.md` |
| 08 | Proposal Boundary Packet | `docs/plans/ai_junior_pi_cs78_phase_08_proposal_boundary_packet_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_final_result_2026_07_01.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can CS78 close the CS77 benchmark gaps while preserving strict evidence and claim boundaries? |
| Baseline/comparator | CS77 final result, CS77 held-out package, CS77 local tools/reports, and CS72 dual-axis fixtures. |
| Primary pass criterion | Local repairs pass validators/self-tests, and fresh baseline execution is either approved and durably captured or blocked honestly as a runtime boundary. |
| Veto diagnostics | Malformed prompt separators, missing capture manifests, hidden key exposure, post-output scorer drift, exact/semantic axis conflation, unfair comparator parity, product runtime substitution, unsupported claims. |
| Explanatory diagnostics | Prompt reports, capture reports, scorecards, mutation reports, approval/blocker records, Claude read-only reviews. |
| Not concluded | Product capability, AI Junior PI superiority, clean baseline comparison before an approved fresh rerun, funding/implementation/scientific readiness, or benchmark victory. |
| Artifacts | CS78 ledger, phase results, local repair tools/reports, run tree if approved, final handoff. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Local repairs before runtime | CS77 final gaps | Fixes known evidence-quality defects before new outputs | Runtime rerun reproduces capture/prompt defects | Phase 01-04 validators | reviewed |
| Fresh rerun approval gate | Cross-agent policy | Runtime/model calls need explicit scope and call cap | Unapproved external model work | Phase 05 approval packet | approval-gated |
| Dual-axis scoring | CS72/CS77 evidence | Prevents semantic and controller-surface claims from collapsing | Wrong pass/fail interpretation | Dual-axis mutation fixtures | reviewed |
| Claude read-only review | User instruction | Catches plan defects without delegating execution | Review treated as authority | Claude prompt/result contract | reviewed |

## Skeptical Plan Audit

Before each phase, Codex must record a skeptical audit in the ledger. Check:

- wrong baselines;
- proxy metrics being treated as promotion criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- commands whose artifacts would not answer the phase question.

If the audit finds a material flaw, revise the plan or write a blocker before running the phase.

## Visible State Machine

For each phase:

1. `PRECHECK`
   - Read the phase subplan.
   - Confirm prerequisites.
   - Restate the phase evidence contract.
   - Append a ledger entry.
2. `EXECUTE_MINIMAL`
   - Run only visible commands in the current conversation.
   - Prefer the smallest diagnostic or implementation needed to answer the phase question.
   - Preserve unrelated dirty worktree changes.
3. `ASSESS_GATE`
   - Compare outputs against the primary criterion and veto diagnostics.
   - Write or update the required phase result artifact.
4. `PASS_REVIEW`
   - Send material plans, subplans, results, repairs, implementation diffs, or final decisions to Claude as
     read-only review when useful and approved.
   - Continue after `VERDICT: AGREE`, or revise and retry.
5. `REPAIR_LOOP`
   - For fixable blockers, write a visible repair note.
   - Get Claude review when material.
   - Apply the repair visibly.
   - Rerun focused checks.
   - Stop after five Claude review rounds for the same blocker.
6. `ADVANCE_OR_STOP`
   - Advance only after the current phase gate passes.
   - Stop and write the handoff if a human-required blocker appears.

## Claude Read-Only Review Template

Use Claude only as a reviewer. The prompt must say:

```text
READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Review:
- <phase result / blocker plan / implementation diff / final decision>

Check:
- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context;
- environment mismatch;
- unsupported claim;
- artifact mismatch.

Findings first. End with exactly:
VERDICT: AGREE
or
VERDICT: REVISE
```

Codex must preserve the review artifact and inspect whether Claude actually remained read-only.

## Human-Required Stop Conditions

Stop if continuing would require:

- fresh model/subagent/Claude-agent execution without the Phase 05 approval packet accepted;
- product/controller runtime;
- package installation, network fetch, credentials, or environment setup;
- destructive git or filesystem action;
- changing pass/fail criteria after seeing fresh outputs;
- changing default policy;
- modifying unrelated dirty user work;
- proposal text edits;
- funding/product/scientific/readiness claims;
- continuing after Claude and Codex do not converge after five review rounds.

## Final Visible Handoff

When execution completes or stops, write:

- final phase reached;
- final status;
- result artifacts;
- Claude review trail;
- tests/benchmarks actually run;
- unresolved blockers;
- what was not concluded;
- safest next human decision, if any.
