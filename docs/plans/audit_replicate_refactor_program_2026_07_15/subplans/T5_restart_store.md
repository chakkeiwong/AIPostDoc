# T5 Restart Store Subplan

## Objective

Implement an append-only event log, materialized state, artifact index, run
lock, revision checks, deterministic request IDs, and recovery classification.

## Entry Conditions

T4 contracts and fake adapters pass.

## Required Artifacts

- event/state/artifact store;
- interruption and concurrent-resume tests;
- `results/T5_result.md`.

## Checks And Reviews

- crash before invocation;
- indeterminate invocation;
- after result receipt;
- after artifact promotion;
- concurrent resume;
- no duplicate transition or artifact.

## Evidence Contract

Recovery correctness is an engineering claim only. It does not establish
scientific validity. An invocation intent must distinguish `prepared` from
`started`. A missing result after `started` may be replayed only for an adapter
that explicitly declares deterministic idempotency; otherwise the run becomes
`indeterminate` and the controller must not invoke it again automatically.

## Forbidden Claims/Actions

Do not add adversarial multi-tenant security machinery or run long scientific
jobs in this phase.

## Handoff

T6 begins when every injected interruption either resumes idempotently or emits
an explicit indeterminate boundary.

## Stop Conditions

Stop if event replay is not deterministic or a lock cannot prevent duplicate
state transitions.
