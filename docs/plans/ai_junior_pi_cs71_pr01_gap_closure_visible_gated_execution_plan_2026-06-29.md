# CS71 Visible Gated Execution Plan

Date: 2026-06-29

Status:

```text
VISIBLE_RUNBOOK_REVIEWED_AGREE_READY_FOR_PHASE_00
```

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude Opus/max is a read-only reviewer only after explicit CS71 disclosure approval.

This runbook follows the visible-gated execution template. It must not launch a detached or nested agent.
Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

If detached overnight execution is later desired, stop and write a separate detached-supervisor plan.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs71_pr01_gap_closure_master_program_2026-06-29.md`

Execution ledger:

- `docs/plans/ai_junior_pi_cs71_pr01_gap_closure_execution_ledger_2026-06-29.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs71_pr01_gap_closure_visible_stop_handoff_2026-06-29.md`

Review root:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/`

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 0 | Freeze CS70 Contract And Scope | `docs/plans/ai_junior_pi_cs71_phase_00_freeze_contract_scope_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_00_result.md` |
| 1 | Local Scorer Implementation And Self-Test Gate | `docs/plans/ai_junior_pi_cs71_phase_01_local_scorer_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_01_result.md` |
| 2 | Mutation Regression Harness | `docs/plans/ai_junior_pi_cs71_phase_02_mutation_harness_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_02_result.md` |
| 3 | PR-01 Runner Harness Without Model Calls | `docs/plans/ai_junior_pi_cs71_phase_03_pr01_runner_harness_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_03_result.md` |
| 4 | Same-Model Baseline Execution Protocol And Approval Gate | `docs/plans/ai_junior_pi_cs71_phase_04_same_model_baseline_protocol_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_04_result.md` |
| 5 | Thin-Wrapper Baseline Implementation | `docs/plans/ai_junior_pi_cs71_phase_05_thin_wrapper_baseline_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_05_result.md` |
| 6 | Authorized PR-01 Proof-Slice Execution | `docs/plans/ai_junior_pi_cs71_phase_06_pr01_execution_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_06_result.md` |
| 7 | Non-PR Proof-Slice Expansion Contracts | `docs/plans/ai_junior_pi_cs71_phase_07_non_pr_expansion_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_07_result.md` |
| 8 | Held-Out Protocol And Blinding Package | `docs/plans/ai_junior_pi_cs71_phase_08_heldout_protocol_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_08_result.md` |
| 9 | Final Benchmark Readiness Review And Handoff | `docs/plans/ai_junior_pi_cs71_phase_09_final_readiness_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/final_cs71_readiness_review.md` |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Codex visibly close the CS70 benchmark gaps in a gated sequence without using benchmark infrastructure as product evidence? |
| baseline/comparator | CS70 final adequacy review and close record. |
| primary pass criterion | Each executed phase has a subplan, local checks, result or blocker, next-phase handoff, and review trail; local scorer/runner gates pass before any model/API execution; final package states remaining gaps and non-claims. |
| veto diagnostics | Detached execution, Claude used as executor/authority, model/API call before approval, product runtime before approval, criteria changed after results, strong-baseline unfairness, thin-wrapper exclusion, seed-as-held-out overclaim. |
| explanatory diagnostics | Ledger entries, local test outputs, schema checks, mutation reports, Claude read-only reviews. |
| not concluded | Product capability, benchmark victory, held-out performance, implementation readiness, funding readiness, scientific correctness. |
| artifacts | Master program, phase subplans/results, scorer/runner artifacts if implemented, ledger, reviews, final handoff. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Visible recoverable execution | Template | Keeps repair loop inspectable. | Detached execution could bypass review and boundary checks. | This runbook forbids detached/nested execution. | reviewed default |
| Claude read-only review | User request and repo policy | Helps catch plan drift but cannot authorize actions. | Claude treated as authority. | Every prompt requires read-only verdict and non-authority boundary. | reviewed default |
| Local first, external later | CS70 gaps and permissions | Scorer/runner mechanics can be checked without model/API calls. | Local checks overclaimed as product evidence. | Phase results must list non-claims and unresolved external execution gaps. | reviewed default |

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, restate evidence contract, append ledger entry.
2. `EXECUTE_MINIMAL`: perform only phase-scoped local actions.
3. `ASSESS_GATE`: compare outputs against primary criterion and vetoes; write phase result.
4. `PASS_REVIEW`: use Claude read-only review for material phases only after explicit CS71 approval.
5. `REPAIR_LOOP`: patch same artifact visibly, rerun focused checks, stop after five Claude rounds for the same blocker.
6. `ADVANCE_OR_STOP`: advance only after gate passes; write handoff if a human-required blocker appears.

## Claude Review Protocol

Use the narrow wrapper only after explicit CS71 approval:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name <name> --model opus --effort max <prompt>
```

Prompt constraints:

- read-only review only;
- named artifacts or bounded excerpts only;
- no whole-file dump when artifact pointers are enough;
- findings first;
- end with exactly `VERDICT: AGREE` or `VERDICT: REVISE`.

If Claude does not respond, run a tiny probe through the same wrapper. If the probe responds, record
`claude_prompt_problem`, redesign the review prompt, and retry. If the probe does not respond, record
`claude_unavailable_review_pending` and continue only independent safe local work that does not require
Claude review.

## Human-Required Stop Conditions

Stop if continuing would require:

- CS71 Claude disclosure without explicit approval;
- model/API calls, remote service access, or credentials;
- product/controller runtime execution;
- package installation or environment setup;
- destructive git/filesystem action;
- changing pass/fail criteria after seeing results;
- product/funding/scientific/held-out-performance claim authorization;
- detached agent execution;
- continuing after five unresolved Claude review rounds for the same blocker.

## Final Visible Handoff

At completion or stop, write:

- final phase reached;
- final status;
- result artifacts;
- Claude review trail;
- tests/checks actually run;
- unresolved blockers;
- forbidden conclusions;
- safest next human decision if one is needed.
