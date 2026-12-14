# T5 Restart Store Result

Date: 2026-07-15  
Status: `PASS`

## Implemented Contract

The compact run store now provides:

- append-only hash-chained events carrying state updates;
- recoverable atomic materialized state;
- advisory run locking and optimistic revision checks;
- stage-stable request IDs;
- frozen request payloads and input-artifact provenance;
- prepared, invocation-started, result-received, and result-committed events;
- content-addressed artifact promotion;
- replay-safe retry and non-idempotent indeterminate classification.

## Repair Loop

Two defects were found after the first green pass:

1. request IDs included the current revision, so a retry was not the same
   logical request;
2. after artifact promotion but before stage commit, a regenerated request
   included the current-stage artifact as its own input.

Request identity is now bound to run and stage, and the original typed request
is persisted and reused. State lag after an event append is repaired by replay
of event-carried state updates.

## Injected-Crash Checks

The focused suite covers:

- state-write failure before invocation;
- replay-safe invocation failure and retry;
- non-idempotent invocation failure becoming indeterminate;
- restart after result receipt without adapter reinvocation;
- restart after artifact promotion with content deduplication;
- concurrent nonblocking lock rejection;
- stale revision rejection.

Combined T3-T5 result: `17 passed in 0.53s`. `git diff --check` and lane mission
validation also passed.

## Decision

T5 passes as an engineering recovery claim only. It does not establish
scientific correctness. T6 may begin.
