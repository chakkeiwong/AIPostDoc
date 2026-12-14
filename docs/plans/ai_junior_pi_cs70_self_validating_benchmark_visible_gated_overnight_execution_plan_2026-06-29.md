# CS70 Visible Gated Overnight Execution Plan

Date: 2026-06-29

Status:

```text
COMPLETED_VISIBLE_RUNBOOK_CS70_CLOSED
```

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude Opus/max is a read-only reviewer only.

This runbook is the "overnight" control plan requested by the PI, but it follows the visible-gated
execution template. It must not launch a detached or nested agent. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

If detached overnight execution is later desired, stop and write a separate detached-supervisor plan.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs70_self_validating_benchmark_master_program_2026-06-29.md`

Execution ledger:

- `docs/plans/ai_junior_pi_cs70_self_validating_benchmark_execution_ledger_2026-06-29.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs70_self_validating_benchmark_visible_stop_handoff_2026-06-29.md`

Claude review root:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/`

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 0 | Program Setup And Validity Contract | `docs/plans/ai_junior_pi_cs70_phase_00_program_setup_validity_contract_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_00_result.md` |
| 1 | Deterministic Benchmark Self-Test Controls | `docs/plans/ai_junior_pi_cs70_phase_01_self_test_controls_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_01_result.md` |
| 2 | Scorer Contract And Mutation Matrix | `docs/plans/ai_junior_pi_cs70_phase_02_scorer_contract_mutation_matrix_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_02_result.md` |
| 3 | Seed Relabeling And Held-Out Variant Design | `docs/plans/ai_junior_pi_cs70_phase_03_seed_relabel_heldout_design_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_03_result.md` |
| 4 | Baseline Fairness And False-Positive Controls | `docs/plans/ai_junior_pi_cs70_phase_04_baseline_fairness_false_positive_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_04_result.md` |
| 5 | Minimal PR-01 Runner Proof-Slice Contract | `docs/plans/ai_junior_pi_cs70_phase_05_pr01_runner_proof_slice_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_05_result.md` |
| 6 | Final Benchmark Adequacy Review And Handoff | `docs/plans/ai_junior_pi_cs70_phase_06_final_adequacy_review_handoff_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/final_benchmark_adequacy_review.md` |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Codex visibly supervise CS70 through a repair-loop program that validates the benchmark before trusting benchmark results? |
| baseline/comparator | Current benchmark specification and baseline calibration, with no self-validating benchmark controls. |
| primary pass criterion | Each executed phase has subplan, local checks, result/close record, next-subplan handoff, and review trail; final package contains self-test controls and adequacy review without product overclaim. |
| veto diagnostics | Detached execution; Claude used as executor or authority; phase closes without checks; self-test fixtures treated as product win; benchmark criteria changed after observing results; hidden runtime/model-file/YAML action. |
| explanatory diagnostics | Ledger entries, local check outputs, Claude review records, artifact coverage. |
| not concluded | Product capability, benchmark win, funding readiness, implementation readiness, held-out performance, scientific correctness. |
| artifacts | Master program, subplans, ledger, self-test package, phase results, Claude review records, handoff. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Visible/recoverable overnight plan | Template and user request | Preserves repair loop and avoids detached authority drift. | User expected detached launch. | This runbook states detached launch is forbidden by template. | reviewed default |
| Claude Opus/max read-only review | User request | Catches plan defects while Codex remains executor. | Claude silence or prompt too large. | Use bounded prompt; if no response, run small probe and redesign prompt. | reviewed default |
| Phase-by-phase gates | User request | Prevents no-valid-reason stops and hidden phase skipping. | File-count churn. | Each phase requires objective checks and close result. | reviewed default |

## Skeptical Plan Audit

Before executing a phase, Codex must append a ledger entry checking wrong baselines, proxy metrics,
missing stop conditions, unfair comparisons, hidden assumptions, stale context, environment mismatch,
and artifacts that would not answer the phase question.

If the audit finds a material flaw, Codex revises the plan or writes a blocker note before execution.

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, restate evidence contract, append ledger entry.
2. `EXECUTE_MINIMAL`: perform only phase-scoped local file edits/checks.
3. `ASSESS_GATE`: compare outputs against primary criterion and vetoes; write phase result.
4. `PASS_REVIEW`: use Claude read-only review for material phase plans/results when available.
5. `REPAIR_LOOP`: patch same artifact visibly, rerun focused checks, stop after five Claude rounds for
   the same blocker.
6. `ADVANCE_OR_STOP`: advance only after gate passes; write handoff if human-required blocker appears.

## Claude Review Protocol

Use the narrow wrapper:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name <name> --model opus --effort max <prompt>
```

Prompt constraints:

- read-only review only;
- do not edit files, run experiments, launch agents, or change state;
- inspect named artifacts or bounded excerpts, not whole-file pasted blobs;
- findings first;
- end with exactly `VERDICT: AGREE` or `VERDICT: REVISE`.

If Claude does not respond, run a tiny probe through the same wrapper. If the probe responds, record
`claude_prompt_problem`, redesign the review prompt, and retry. If the probe does not respond, record
`claude_unavailable_review_pending` and continue only independent safe local work that does not require
Claude review.

## Human-Required Stop Conditions

Stop if continuing would require:

- package installation, network fetch, credentials, or environment setup;
- runtime/model-file/YAML/.mod creation or execution;
- destructive git or filesystem action;
- changing pass/fail criteria after seeing results;
- funding/product/scientific claim authorization;
- modifying unrelated dirty user work;
- detached agent execution;
- continuing after Claude and Codex do not converge after five review rounds.

## Final Visible Handoff

At completion or stop, write the final handoff with:

- final phase reached;
- final status;
- result artifacts;
- Claude review trail;
- tests/checks actually run;
- unresolved blockers;
- forbidden conclusions;
- safest next human decision if one is needed.
