# AI Junior PI Live-Worker Controller Closure Visible Gated Runbook

Date: 2026-07-04

## Status

`COMPLETED_WITH_LIMITS`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only.

This runbook must not launch a detached or nested supervisor. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

Automatic execution means visible continuation in this conversation. If there is no blocker, Codex
continues to the next phase and executes the next subplan. If a phase reaches a live-worker/model execution boundary
without explicit approval, Codex writes an approval packet and stops at that boundary.

## Quiet Visible Execution Pattern

Full stdout/stderr is an artifact, not chat content. For commands with large output:

1. Predeclare the log path and structured artifact path.
2. Redirect full stdout/stderr to a log file.
3. Prefer commands that write JSON/Markdown/result artifacts.
4. Report only exit status, artifact paths, pass/fail fields, and bounded failure tails.
5. Treat excessive stdout as an execution-flow defect.

## Program

Master program:

- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/master_program.md`

Reviewed plan artifacts:

- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/reviews/`

Execution ledger:

- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/execution_ledger.md`

Stop handoff:

- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/stop_handoff.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Program Setup And Review | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_00_program_setup_and_review.md` | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_00_program_setup_and_review_result.md` |
| 01 | Live Worker Input And Finalization Contract | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_01_live_worker_input_finalization_contract.md` | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_01_live_worker_input_finalization_contract_result.md` |
| 02 | Single-File Live Worker Smoke | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_02_single_file_live_worker_smoke.md` | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_02_single_file_live_worker_smoke_result.md` |
| 03 | Live Worker Fixture Matrix | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_03_live_worker_fixture_matrix.md` | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_03_live_worker_fixture_matrix_result.md` |
| 04 | Finalization Protocol Hardening | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_04_finalization_protocol_hardening.md` | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_04_finalization_protocol_hardening_result.md` |
| 05 | Controller Loop Skeleton | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_05_controller_loop_skeleton.md` | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_05_controller_loop_skeleton_result.md` |
| 06 | Benchmark And Product Boundary Handoff | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_06_benchmark_product_boundary_handoff.md` | `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_06_benchmark_product_boundary_handoff_result.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the accepted local wrapper be extended toward supervised live-worker execution and a first controller-loop skeleton, and then closed with an honest benchmark/product boundary? |
| Baseline/comparator | Prior Phase 05 local wrapper matrix and deterministic stub lifecycle. |
| Primary pass criterion | Each phase either passes its local checks or stops at a named human/model/runtime boundary with a result artifact; no phase overclaims product or benchmark readiness. |
| Veto diagnostics | Unauthorized live worker launch, grammar broadening after seeing live output, worker authority leakage, forbidden artifacts, unvalidated run tree, or product/scientific claim. |
| Explanatory diagnostics | Sidecar verification, hashes, worker prompt, validation JSON, loop-state ledger. |
| Not concluded | Product capability, benchmark win, scientific correctness, runtime/model-file/YAML authorization, broad NLP robustness. |
| Artifacts | Plan package, ledger, phase results, review records, prompt packets, run trees, validation artifacts. |

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, restate evidence contract, append ledger entry.
2. `EXECUTE_MINIMAL`: run only commands that answer the phase question and stay inside boundaries.
3. `ASSESS_GATE`: compare artifacts against pass criterion and veto diagnostics.
4. `PASS_REVIEW`: use Claude read-only review for material subplans/results when useful or required.
5. `REPAIR_LOOP`: patch fixable issues visibly, rerun focused checks, stop after five Claude rounds
   for the same blocker.
6. `ADVANCE_OR_STOP`: advance only after phase gate passes; stop on human/model/runtime boundary.

## Claude Read-Only Review Template

Claude prompt must say:

```text
READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Review bounded plan/result artifacts by path. Check wrong baseline, proxy metrics, missing stop
conditions, unfair comparison, hidden assumptions, stale context, environment mismatch, unsupported
claims, artifact mismatch, and boundary safety.

End with exactly:
VERDICT: AGREE
or
VERDICT: REVISE
```

Claude review commands must use the trusted/elevated wrapper:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh
```

Non-trusted Claude hangs, auth errors, network errors, or missing output are sandbox evidence only
until a minimal prompt is retried with the trusted wrapper. Claude remains read-only reviewer and
cannot authorize live-worker, runtime, model-file, funding, product, or scientific boundaries.

## Human-Required Stop Conditions

Stop if continuing would require:

- launching a live output-producing model/subagent/Claude worker without explicit approval;
- package installation, network fetch, credentials, paid service, or environment setup;
- runtime/model-file/YAML authoring or execution;
- destructive git/filesystem action;
- changing pass/fail criteria after seeing results;
- product, benchmark, funding, scientific, or publication claim;
- continuing after Claude and Codex do not converge after five review rounds.

## Final Visible Handoff

When execution completes or stops, write final phase reached, final status, artifacts, Claude review
trail, checks run, unresolved blockers, non-claims, and safest next human decision.


## Final Frontier

This lane is complete with limits. The next start point, if needed, is a fresh benchmark/product program.
