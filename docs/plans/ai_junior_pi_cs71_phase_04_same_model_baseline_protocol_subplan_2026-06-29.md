# CS71 Phase 04 Subplan: Same-Model Baseline Execution Protocol And Approval Gate

Date: 2026-06-29

Status:

```text
PHASE_04_COMPLETED_PASS_BLOCKED_ON_HUMAN_RUNTIME_MODEL_APPROVAL
```

## Phase Objective

Freeze the same-model baseline execution protocol and obtain explicit approvals before any model/API,
external-service, or product/controller runtime execution.

## Entry Conditions Inherited From Previous Phase

- Local scorer, mutation harness, and PR-01 runner harness pass.
- No actual PR-01 model-mediated run has occurred.
- Same-model baseline fairness is mandatory.

## Required Artifacts

- `benchmark_self_tests/pr01_same_model_baseline_execution_protocol.md`
- `benchmark_self_tests/pr01_model_call_approval_request.md`
- `phase_04_local_checks.md`
- `phase_04_result.md` or `phase_04_blocker_result.md`

## Required Checks, Tests, And Reviews

- Verify conditions include direct agent, strong prompt, skill/checklist, reset memo, thin wrapper, and AI Junior PI.
- Verify same model or model-pair rule is explicit.
- Verify prompts, temperature/seed policy if applicable, artifact capture, and stop rules are frozen before runs.
- Verify approvals needed are listed.
- Claude read-only review if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the PR-01 execution protocol fair and fully specified before model/API execution? |
| baseline/comparator | CS70 baseline fairness contract and Phase 03 runner harness. |
| primary criterion | Protocol freezes condition list, same-model rule, prompts/policies, artifacts, run manifest fields, and approval gates. |
| veto diagnostics | Strong baselines excluded; thin wrapper excluded; AI Junior PI uses stronger model; criteria can change after results; model/API call happens before approval. |
| explanatory diagnostics | Protocol checklist and approval request. |
| not concluded | Model performance, PR-01 result, product capability. |
| preserving artifact | Phase 04 result or blocker. |

## Forbidden Claims And Actions

- Do not run model/API calls in this phase.
- Do not run product/controller runtime.
- Do not claim benchmark result.
- Do not weaken baselines.
- Do not omit thin-wrapper condition.

## Exact Next-Phase Handoff Conditions

Advance to Phase 05 only if:

- protocol is frozen;
- thin-wrapper baseline implementation remains local and does not require model/API calls yet;
- any required future model/API or product runtime approvals are explicitly requested or recorded as blocker.

## Stop Conditions

Stop if fair protocol cannot be specified, if model/API/product runtime approval is needed before continuing,
or if the user must decide which model/provider/budget to use.
