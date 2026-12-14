# Phase 00 Subplan: Program Setup And Review

## Phase Objective

Validate and review the continuation master program before any live-worker or controller-loop
execution.

## Entry Conditions Inherited From Previous Phase

- Prior wrapper lane exists and Phase 06 result states `PASSED_LOCAL_WRAPPER_BOUNDARY`.
- Current repo has no requirement to revert unrelated dirty work.
- No live-worker/model execution is authorized by this subplan.

## Required Artifacts

- Master program.
- Visible gated runbook.
- Execution ledger.
- Local runbook validator.
- Claude read-only review records, if available.
- Phase result / close record.

## Required Checks / Tests / Reviews

- Run `python3 docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/validate_runbook.py`.
- Run `PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -k "wrap_worker_output or wrapper_provenance"`.
- Claude read-only plan review through `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh`.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is the continuation plan internally consistent and boundary-safe? |
| Baseline/comparator | Prior accepted local wrapper package. |
| Primary criterion | Local validator passes as structural hygiene, Codex skeptical audit records no material unresolved boundary flaw, and Claude returns `VERDICT: AGREE`, or a bounded blocker is written after at most five review rounds. |
| Veto diagnostics | Missing phase subplan fields, missing approval boundary, product overclaim, live-worker execution before authorization, or artifact mismatch. |
| Explanatory diagnostics | Claude suggestions and local validator warnings. |
| Not concluded | No live-worker result or product capability. |
| Artifact | Phase 00 result and review records. |

## Forbidden Claims / Actions

- Do not launch live workers.
- Do not modify wrapper code unless validator/review finds a setup defect that requires it.
- Do not claim plan acceptance or validator acceptance is product progress or substantive capability proof.
- This is not product capability, not benchmark completion, and not runtime/model-file authorization.

## Exact Next-Phase Handoff Conditions

- Local validator passes.
- Claude plan review agrees or human explicitly overrides review non-convergence.
- Phase 01 subplan remains consistent with approval boundaries.

## Stop Conditions

- Stop after five Claude review rounds for the same blocker.
- Stop if review identifies a live-worker boundary missing from Phase 01/02.
- Stop if local validator blocks and cannot be repaired without changing scope.
- Stop if the plan implies runtime/model-file execution or benchmark/product approval.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch the plan package visibly for fixable setup/review issues and rerun the validator. Use Claude
for material plan defects only.

## Skeptical Plan Audit

This phase validates plan mechanics only. It cannot authorize live-worker execution or product
claims.
