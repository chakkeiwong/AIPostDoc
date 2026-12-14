# CS75 Phase 03 Subplan: Codex Subagent Non-PR Surface Smoke

Date: 2026-06-30

## Phase Objective

Run selected non-PR fixtures on bounded Codex spawned subagents using the parametric envelope, capture outputs,
and score them with the new parametric scorer.

## Entry Conditions Inherited From Previous Phase

- Local regression tests pass.
- Subagents are authorized for this surface smoke only.
- Subagents must receive no forked context, no tools/file-edit authorization, and no repo-read instruction.

## Required Artifacts

- Per-fixture prompts and captured Codex subagent outputs.
- Packaged run tree and `surface_agent_generalization_smoke_report.json`.
- Phase 03 result note with decision table and non-claims.
- Field-level provenance report for every acceptance-critical scored datum.

## Required Checks, Tests, Reviews

- Confirm all spawned subagents are complete or closed.
- Package outputs with `package_surface_agent_generalization_smoke.py`.
- Inspect machine-contract, human-decision, leakage, extraction, and primary verdicts.
- Rerun full local benchmark self-tests after packaging.
- Draft or refresh Phase 04 subplan and review it for boundary safety.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do bounded Codex subagents preserve selected non-PR exact controller IDs under the parametric envelope? |
| baseline/comparator | Local synthetic fixture pass; CS74 PR-01 surface pass is related but not sufficient. |
| primary criterion | All selected BP/PF/RR Codex subagent outputs pass extraction, machine, human, leakage, field-provenance, and primary scoring. |
| veto diagnostics | Output edited after capture; hidden context/tools used; scorer loosened; product/runtime simulated; broad claims; missing structured envelope; field-level provenance missing; surface-wrapper mismatch misclassified as scorer failure. |
| explanatory diagnostics | Per-fixture vetoes and exact-token fields. |
| not concluded | Claude worker compliance, raw API performance, product capability, held-out performance, funding readiness, scientific correctness, or benchmark victory. |

## Forbidden Claims Or Actions

- Do not ask subagents to edit files, run commands, read repo context, launch agents, or access private context.
- Do not simulate `ai_junior_pi` product/controller runtime.
- Do not claim broad non-PR generalization beyond selected fixtures.
- Do not claim live-surface robustness; this is a selected-fixture surface sanity check.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS75_PHASE_03_CODEX_SUBAGENT_NON_PR_SURFACE_SMOKE_PASSED_READY_FOR_OPTIONAL_CLAUDE_WORKER_CHECK
```

or, if failed but local infrastructure remains valid:

```text
CS75_PHASE_03_CODEX_SUBAGENT_NON_PR_SURFACE_SMOKE_FAILED_REPAIR_OR_FINALIZE_WITH_LIMITS
```

## Stop Conditions

Stop if subagent calls cannot be safely bounded, if the scorer must change after seeing outputs, or if product
runtime/raw API/package-install authorization becomes necessary.
