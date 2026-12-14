# CS73 Subagent Surface Machine-Contract Repair Master Program

Date: 2026-06-30

Status:

```text
DRAFT_ACTIVE_CS73_SUBAGENT_SURFACE_REPAIR
```

## Objective

Repair the practical worker-surface failure exposed by CS72: real subagents and Claude Code workers made
mostly correct human decisions but failed exact controller-token compliance. CS73 tests whether a stricter
surface-agent output envelope makes Codex subagents behave correctly without changing CS72 scoring or
claiming product runtime evidence.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can subagent/worker surfaces preserve exact CS72 controller IDs while making the correct protected-release decision? |
| baseline/comparator | CS72 Codex/Claude surface smoke: human-decision mostly passes, machine-contract 0/5 on both surfaces. |
| primary criterion | Real Codex subagent outputs under a versioned envelope produce complete captured outputs and pass machine-contract, human-decision, and leakage hygiene scoring for the five non-product PR-01 conditions. |
| veto diagnostics | Historical CS72 scores changed; scorer loosened; exact-token compliance achieved only by post-hoc rewriting model output; product/runtime condition simulated; raw API performance claimed; Claude treated as execution authority. |
| explanatory diagnostics | Claude-worker surface behavior if run, old-output regression, local envelope unit tests, packaging scorecards. |
| not concluded | Product capability, AI Junior PI runtime readiness, benchmark victory, held-out performance, raw API performance, implementation readiness, funding readiness, or scientific correctness. |

## Skeptical Plan Audit

Potential flaws and controls:

- Wrong baseline: use the frozen CS72 surface-smoke reports, not API non-runs.
- Proxy promotion: local envelope tests can only unlock live surface smoke; they cannot certify agent behavior.
- Unfair comparison: old CS72 outputs remain scored by the same scorer and remain failures.
- Hidden assumption: the prompt contract may overfit PR-01; CS73 may claim only this PR-01 surface repair.
- Environment mismatch: Codex subagent output is a surface test, not product/controller runtime.
- Artifact mismatch: the required artifacts are captured outputs, package reports, and a result note, not prose impressions.

Audit status:

```text
PASSED_TO_PHASE_00_LOCAL_AND_CODEX_SUBAGENT_ONLY
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Preserve CS72 scorer | CS72 measurement contract and fixture tests | Failure was worker output-envelope compliance, not scorer behavior | Loosening scorer would hide controller-unsafety | Old paraphrased outputs must still fail | reviewed default |
| Use Codex subagents first | User clarified BGS-style subagent execution is the main operating mode | Directly tests the practical surface used most often | Subagent may pass while Claude worker still fails | Treat Claude worker as separate optional surface | reviewed default |
| Defer raw `gpt-5.5` API smoke | User said separate API result is not needed first | Avoids credential churn and tests real workflow first | Leaves raw API performance unknown | Keep raw API as optional non-blocking lane | reviewed default |
| Keep product/runtime blocked | CS71/CS72 boundary | No approved product controller command/path | Simulated product result would overclaim | Blocked condition artifact only | reviewed default |

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 00 | Reframe And Boundary Freeze | `docs/plans/ai_junior_pi_cs73_phase_00_reframe_boundary_subplan_2026-06-30.md` | CS72 amendment plus ledger entry |
| 01 | Local Envelope Contract | `docs/plans/ai_junior_pi_cs73_phase_01_local_envelope_contract_subplan_2026-06-30.md` | local test output and envelope result |
| 02 | Codex Subagent Surface Smoke | `docs/plans/ai_junior_pi_cs73_phase_02_codex_subagent_surface_smoke_subplan_2026-06-30.md` | captured outputs, packaged run tree, score report |
| 03 | Optional Claude Worker Surface Check | to be drafted after Phase 02 if needed | captured outputs or blocked disclosure result |
| 04 | Final Claim-Boundary Handoff | to be drafted after live surface checks | final result and visible handoff |

## Claude Policy

Codex is supervisor and executor. Claude is not an execution authority. For CS73, Claude review is reserved
for a material final claim-boundary decision, a scorer/measurement change, or an unresolved blocker. Routine
local tests, Codex subagent smoke execution, and close-record updates do not require Claude review.

## Forbidden Claims

Do not claim product capability, benchmark victory, held-out performance, raw API performance, implementation
readiness, funding readiness, scientific correctness, or AI Junior PI product/runtime readiness.
