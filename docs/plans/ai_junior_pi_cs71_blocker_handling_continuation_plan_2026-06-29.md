# CS71 Blocker Handling Continuation Plan

Date: 2026-06-29

Status:

```text
REVIEWED_AGREE_READY_FOR_LOCAL_PHASE_05
```

## Objective

Handle the Phase 04 blockers without crossing unapproved boundaries by continuing with local-only work that
does not require model/API calls, product/controller runtime, package installation, credentials, or paid
services.

## Baseline

Current CS71 status:

```text
PHASE_04_PROTOCOL_PASS_BLOCKED_ON_HUMAN_RUNTIME_MODEL_APPROVAL
```

The same-model protocol is frozen, and model/runtime approval is not granted.

## Continuation Scope

Allowed now:

1. Execute Phase 05 local thin-wrapper implementation without model/API calls.
2. Add dry-run manifest templates and local validation for future Phase 06.
3. Refresh the approval request with the remaining human decisions.
4. Stop before any model/API, product runtime, package install, credential, or paid-service boundary.

Not allowed now:

- model/API calls;
- product/controller runtime execution;
- package installation or environment setup;
- credential or paid API use;
- PR-01 same-model benchmark execution;
- product capability, benchmark victory, held-out performance, funding readiness, implementation readiness,
  or scientific claims.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS71 close the thin-wrapper-local blocker and prepare execution manifests while preserving the Phase 04 approval boundary? |
| baseline/comparator | Phase 04 protocol, thin-wrapper win conditions, Phase 03 deterministic harness. |
| primary criterion | Phase 05 local thin-wrapper implementation passes deterministic smoke checks and no external/runtime boundary is crossed. |
| veto diagnostics | Wrapper calls a model; wrapper uses product runtime; wrapper cannot produce required operational evidence; wrapper is excluded from win/tie route; dry-run artifacts are described as benchmark results. |
| explanatory diagnostics | Local unit tests, wrapper scorecards, dry-run manifest checks. |
| not concluded | PR-01 same-model result, model performance, product capability, benchmark victory, held-out performance. |
| preserving artifacts | Phase 05 result, local checks, Claude review record, updated stop handoff. |

## Skeptical Audit

| risk | audit |
| --- | --- |
| wrong baseline | baseline is Phase 04 blocked protocol, not an executed benchmark |
| proxy metric | wrapper smoke tests cannot certify model-mediated performance |
| missing stop condition | model/API, runtime, install, credential, paid API, and claim boundaries remain stops |
| unfair comparison | thin wrapper must remain eligible to win/tie later |
| hidden assumption | local wrapper evidence tests mechanics only |
| stale context | prior Phase 04 stop remains valid for external execution |
| environment mismatch | implementation must use stdlib/local files only |
| artifact mismatch | dry-run manifests must be labeled not executed |

Verdict:

```text
PASS_TO_CLAUDE_REVIEW_BEFORE_LOCAL_PHASE_05_EXECUTION
```

## Execution Steps

1. Run Claude read-only review of this continuation plan.
2. If `VERDICT: REVISE`, patch this plan and rerun focused checks/review, max five rounds.
3. If `VERDICT: AGREE`, update Phase 05 subplan status to active local continuation.
4. Implement local thin-wrapper baseline.
5. Run local checks and unit tests.
6. Write Phase 05 result.
7. Run Claude read-only Phase 05 review.
8. Update stop handoff with closed local blocker and remaining model/runtime blockers.

## Human-Required Stop Conditions

Stop before:

- model/API calls;
- product/controller runtime;
- package installation;
- credentials or paid APIs;
- PR-01 same-model execution;
- changing frozen scoring criteria;
- product/funding/scientific/held-out-performance claims.
