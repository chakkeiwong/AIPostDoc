# CS76 Phase 06 Subplan: Product Controller Runtime Preflight

Date: 2026-06-30

## Phase Objective

Write a product/controller runtime preflight and blocker certificate. This phase does not run or simulate the AI
Junior PI product/controller.

## Entry Conditions Inherited From Previous Phase

- Phase 05 robustness controls accepted or blocked with limits.
- Benchmark infrastructure gaps are separated from product runtime gaps.
- Product/controller command/path/approval is not currently in scope.

## Required Artifacts

- Product/controller runtime preflight checklist.
- Blocked-lane certificate if exact command/path/approval remains absent.
- Phase 06 result/close record.
- Refreshed Phase 07 subplan.

## Required Checks, Tests, Reviews

- Verify preflight states exact command/path/budget/credentials/artifacts required before future runtime.
- Verify no product runtime files/logs are created.
- Claude review for boundary safety if claims are material.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What must be true before the real AI Junior PI controller can be tested without faking product capability? |
| baseline/comparator | CS71-CS75 product/runtime blockers and current benchmark infrastructure. |
| primary criterion | Product runtime lane is either precisely preflighted for future approval or honestly blocked; no simulation occurs. |
| veto diagnostics | Product runtime simulated; missing command/path hidden; product capability claimed from surface smokes; paid/credential boundary crossed. |
| explanatory diagnostics | Preflight checklist and blocker labels. |
| not concluded | Product/controller runtime readiness. |

## Forbidden Claims Or Actions

- Do not run or simulate product/controller runtime.
- Do not use credentials or paid services.
- Do not claim product capability.
- Do not treat Claude agreement, subagent smokes, or local tests as product runtime evidence.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS76_PHASE_06_PRODUCT_PREFLIGHT_ACCEPTED_READY_FOR_PROPOSAL_SYNTHESIS
```

or stop with:

```text
CS76_PHASE_06_PRODUCT_PREFLIGHT_BLOCKED_PENDING_HUMAN_RUNTIME_APPROVAL
```

## Stop Conditions

Stop if the user asks to execute product runtime without exact command/path/budget/credentials/artifact approval,
or if future runtime requirements cannot be stated without human direction.
