# CS72 Phase 06 Subplan: Same-Model Execution Protocol And Approval Surface

Date: 2026-06-29

Status:

```text
PHASE_06_COMPLETED_PASS_EXECUTION_NOT_AUTHORIZED_HANDOFF_TO_PHASE_07_BLOCKER
```

## Phase Objective

Freeze the CS72 same-model execution protocol and produce the approval surface required before any
model/API or product/controller runtime execution.

## Entry Conditions Inherited From Previous Phase

- CS72 meta-benchmark validation passes.
- Scorer criteria are frozen before model-mediated outputs.
- Sanitized packets, wrapper enforcement, and local fixtures are stable.
- No CS72 model/API or product runtime execution has occurred.

## Required Artifacts

- CS72 same-model execution protocol.
- CS72 approval request/profile for model/API calls.
- Product/controller runtime intake form or blocker record.
- pre-execution manifests and run-tree templates.
- `phase_06_local_checks.md`
- `phase_06_result.md`
- refreshed Phase 07 subplan.

## Required Checks, Tests, And Reviews

- Verify provider/model/model-pair are fixed or execution remains blocked.
- Verify max calls, retries, dollar/token budget, and command family are fixed or execution remains blocked.
- Verify product/controller runtime command/path is fixed or AI Junior PI remains blocked.
- Verify no package installs, new credentials, or paid services occur without explicit approval.
- Verify scorer and packet validators are frozen before execution.
- Claude read-only review for execution protocol if bounded disclosure is authorized.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are the execution conditions frozen fairly enough to run CS72 without changing criteria after outputs? |
| baseline/comparator | CS71 same-model protocol and safe-default profile. |
| primary criterion | Protocol lists exact model/API/product-runtime boundaries and either records approval or blocks execution. |
| veto diagnostics | Model/provider unspecified but execution proceeds; product runtime simulated; retries hidden; budget absent; scorer mutable after outputs; thin wrapper excluded. |
| explanatory diagnostics | Approval matrix and pre-execution manifests. |
| not concluded | Any model performance or product result. |
| preserving artifact | Phase 06 result and approval profile/blocker. |

## Forbidden Claims And Actions

- Do not execute model/API calls in this phase.
- Do not execute product/controller runtime in this phase.
- Do not infer user approval from vague runtime language.
- Do not change scorer criteria after protocol freeze except by starting a new version.

## Exact Next-Phase Handoff Conditions

Advance to Phase 07 only if:

- execution profile is approved and exact, or Phase 07 is explicitly an execution-blocker recording phase;
- scorer, packets, and wrapper enforcement are frozen;
- call budget and no-retry policy are explicit.

## Stop Conditions

Stop if model/API, credentials, paid services, package installs, or product/controller runtime are needed but
not approved, or if the execution protocol cannot be made fair.
