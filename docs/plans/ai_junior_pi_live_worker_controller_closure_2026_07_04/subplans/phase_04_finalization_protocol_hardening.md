# Phase 04 Subplan: Finalization Protocol Hardening

## Phase Objective

Turn live-worker smoke/matrix lessons into a reusable controller-supervised finalization protocol
with negative controls, or write a design-only protocol if live-worker evidence is still blocked.

## Entry Conditions Inherited From Previous Phase

- Phase 02 or 03 produced live-worker evidence, or a blocker clarifying why live execution is pending.
- Existing wrapper gates remain unchanged.
- No product or benchmark claim has been made.

## Required Artifacts

- `runs/phase_04_finalization_protocol/finalization_protocol.md`
- `runs/phase_04_finalization_protocol/finalization_sidecar_schema.json`
- `runs/phase_04_finalization_protocol/finalization_negative_controls.json`
- Optional code/tests only if needed.
- Phase result / close record.

## Required Checks / Tests / Reviews

- Validate protocol markers and sidecar schema.
- If code changes, run wrapper tests.
- Review protocol for boundary safety.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is there a reusable finalization protocol that keeps completion authority with the supervisor/controller? |
| Baseline/comparator | Phase 01 contract and live-worker smoke/matrix evidence. |
| Primary criterion | If live-worker evidence exists, protocol records lessons from it; if live-worker evidence is blocked, result is explicitly `DESIGN_ONLY_PENDING_LIVE_WORKER_EVIDENCE` and cannot certify hardening. In either case the protocol distinguishes worker text from supervisor finalization and enumerates fail-closed cases. |
| Veto diagnostics | Worker can self-finalize, sidecar treated as product evidence, or protocol allows multiple/mutable files. |
| Explanatory diagnostics | Negative-control table and sidecar fields. |
| Not concluded | No live-loop reliability proof. |
| Artifact | Protocol and validation result. |

## Forbidden Claims / Actions

- Do not claim finalization protocol solves arbitrary concurrent writers.
- Do not claim lesson-derived hardening when no live-worker evidence exists.
- Do not let sidecars authorize actions.
- Do not alter wrapper gates to accommodate protocol text.
- This is not product capability, not benchmark completion, and not runtime/model-file authorization.
- Do not treat protocol acceptance as approval for live-worker execution.

## Exact Next-Phase Handoff Conditions

- Protocol accepted with either `LIVE_EVIDENCE_HARDENED` or `DESIGN_ONLY_PENDING_LIVE_WORKER_EVIDENCE`.
- Phase 05 controller-loop skeleton can cite protocol and wrapper run format.

## Stop Conditions

- Stop if finalization authority cannot be kept out of the worker output.
- Stop if protocol requires filesystem guarantees unavailable locally.
- Stop if protocol text implies runtime/model-file execution or product/benchmark readiness.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch protocol wording/schema and rerun marker checks. Use Claude read-only review for material
boundary changes.

## Skeptical Plan Audit

A protocol document is design evidence, not runtime reliability proof.
