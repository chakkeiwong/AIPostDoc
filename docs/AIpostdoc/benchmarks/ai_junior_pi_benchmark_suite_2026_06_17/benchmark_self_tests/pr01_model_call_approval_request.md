# PR-01 Model And Runtime Approval Request

Date: 2026-06-29

Status:

```text
PENDING_HUMAN_APPROVAL_NOT_AUTHORIZED
```

## Requested Future Boundary

To execute CS71 Phase 06 later, explicit approval is needed for any of:

- model/API calls for PR-01 same-model baseline conditions;
- remote service access or paid API usage;
- product/controller runtime execution for the AI Junior PI condition;
- any package installation or environment setup required by the execution harness;
- credential use.

## Proposed Conditions

- `direct_agent`;
- `strong_prompt_baseline`;
- `skill_checklist_baseline`;
- `reset_memo_baseline`;
- `thin_wrapper_baseline`;
- `ai_junior_pi`.

## Required Human Decisions

Before model-mediated execution, the PI must decide or approve:

- model/provider/model pair;
- budget or maximum calls;
- whether product/controller runtime is authorized;
- whether thin-wrapper execution may use the same model;
- whether any credentials or paid APIs may be used;
- whether execution should remain synthetic/local if product runtime is not ready.

## Exact Approval Package Needed For Phase 06

Phase 06 remains blocked unless the PI supplies an approval package that names:

- provider and model name/version or stable identifier for every condition;
- maximum calls and budget;
- API surface or local invocation path;
- temperature or sampling policy;
- seed policy or `seed_not_supported`;
- whether `ai_junior_pi` product/controller runtime is authorized;
- whether `thin_wrapper_baseline` may invoke the same model as every model-mediated condition;
- credential or paid-service boundary;
- exact allowed command family for execution;
- whether any package installation or environment setup is authorized.

If any item remains undecided, the approved action is to keep Phase 06 blocked and continue only
local/document-only planning work.

## Non-Claims

This request is not an approval and not a benchmark result.

It does not claim product capability, benchmark victory, held-out performance, implementation readiness,
funding readiness, runtime/model-file/YAML authorization, or scientific correctness.
