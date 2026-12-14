# CS81 Visible Gated Execution Runbook

Date: 2026-07-01

## Status

```text
CS81_DRAFT_VISIBLE_EXECUTION_RUNBOOK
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

The word "overnight" means the plan is visible, recoverable, and gated inside the current conversation.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs81_public_vocabulary_exact_benchmark_master_program_2026-07-01.md`

Reviewed plan artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/claude_plan_review_prompt_round_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/claude_plan_review_round_01_result.md`

Execution ledger:

- `docs/plans/ai_junior_pi_cs81_public_vocabulary_exact_benchmark_execution_ledger_2026-07-01.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs81_public_vocabulary_exact_benchmark_visible_stop_handoff_2026-07-01.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Program Setup And Plan Review | `docs/plans/ai_junior_pi_cs81_phase_00_program_setup_plan_review_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_00_program_setup_result_2026_07_01.md` |
| 01 | Public Ontology Construction And Validation | `docs/plans/ai_junior_pi_cs81_phase_01_public_ontology_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_01_public_ontology_result_2026_07_01.md` |
| 02 | Schema-Bound Prompt Packet Repair | `docs/plans/ai_junior_pi_cs81_phase_02_schema_prompt_repair_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_02_schema_prompt_repair_result_2026_07_01.md` |
| 03 | Repaired Scorer And Local Controls | `docs/plans/ai_junior_pi_cs81_phase_03_repaired_scorer_controls_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_03_repaired_scorer_controls_result_2026_07_01.md` |
| 04 | Capture Contract And Blind Slice Design | `docs/plans/ai_junior_pi_cs81_phase_04_capture_blind_slice_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_04_capture_blind_slice_result_2026_07_01.md` |
| 05 | Fresh Execution Approval Packet | `docs/plans/ai_junior_pi_cs81_phase_05_execution_approval_packet_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_05_execution_approval_packet_result_2026_07_01.md` |
| 06 | Approved Baseline And Target Rerun | `docs/plans/ai_junior_pi_cs81_phase_06_approved_rerun_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_06_approved_rerun_result_2026_07_01.md` |
| 07 | Benchmark Quality And Blindness Audit | `docs/plans/ai_junior_pi_cs81_phase_07_quality_blindness_audit_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_07_quality_blindness_audit_result_2026_07_01.md` |
| 08 | Final Boundary Packet And Handoff | `docs/plans/ai_junior_pi_cs81_phase_08_final_boundary_handoff_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_final_result_2026_07_01.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can CS81 repair the exact-ID benchmark contract into a public-vocabulary, schema-bound benchmark before any fresh rerun? |
| Baseline/comparator | CS78 repaired substrate, CS79 target protocol, CS80 contract diagnostic, CS77 public/sealed held-out package. |
| Primary pass criterion | Local validators pass through Phase 05; Phase 06 runs only after exact approval and captures all outputs; final claims stay inside the executed evidence class. |
| Veto diagnostics | Answer-key leakage, prompt/scorer drift after outputs, semantic-primary substitution, unfair baseline/target ontology parity, missing manifests, product runtime substitution, unsupported claims. |
| Explanatory diagnostics | Ontology coverage, prompt hashes, scorer controls, capture manifests, score reports, review records. |
| Not concluded | Product capability, product runtime evidence, funding/implementation/scientific readiness, proposal acceptance, or benchmark victory before repaired rerun evidence. |
| Artifacts | CS81 ledger, subplans, phase results, tools/reports under the CS81 review root, Claude reviews, stop handoff. |

## Skeptical Plan Audit

Before each phase, Codex must record a skeptical audit in the ledger. Check wrong baselines, proxy metrics promoted to
pass criteria, missing stop conditions, unfair comparisons, hidden assumptions, stale context, environment mismatch,
and commands whose artifacts would not answer the phase question. If the audit finds a material flaw, revise the plan
or write a blocker before running the phase.

## Visible State Machine

1. `PRECHECK`: read the phase subplan, confirm prerequisites, restate evidence contract, append a ledger entry.
2. `EXECUTE_MINIMAL`: run only visible commands in this conversation and only those needed for the phase question.
3. `ASSESS_GATE`: compare outputs against primary criterion and veto diagnostics; write the phase result.
4. `PASS_REVIEW`: send material plans/results/repairs to Claude as read-only review when useful and approved.
5. `REPAIR_LOOP`: patch fixable blockers, rerun focused checks, preserve review trail, stop after five Claude rounds.
6. `ADVANCE_OR_STOP`: advance only after the current phase gate passes; stop and write handoff for human-required blockers.

## Claude Read-Only Review Template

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

## Human-Required Stop Conditions

Stop if continuing would require fresh baseline/target model/subagent/Claude-agent execution without Phase 05 approval,
product/controller runtime, package installation, network fetch beyond approved Claude review, credentials,
destructive actions, changing pass/fail criteria after outputs, modifying unrelated dirty work, proposal edits, or
funding/product/scientific/readiness claims.

## Final Visible Handoff

When execution completes or stops, write final phase reached, final status, result artifacts, Claude review trail,
tests run, unresolved blockers, what was not concluded, and safest next human decision.
