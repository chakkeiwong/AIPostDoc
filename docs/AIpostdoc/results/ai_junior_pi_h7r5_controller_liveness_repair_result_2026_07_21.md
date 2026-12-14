# H7R5 Controller Liveness Repair Result

Date: 2026-07-21

Status: `deterministic_repair_preflight_accepted_zero_model_calls`

## Decision

The two engineering defects exposed by invalid H7R4 are repaired
deterministically:

- dispatch and recovery share a non-blocking OS-level exclusive controller
  lock, so recovery cannot race a still-live original controller; and
- a post-call validation rejection closes its call record with token usage,
  wall time, exact validation errors, and terminal status.

H7R5 makes no writing-quality or comparison claim and has no model-call
authorization.

## Evidence

| Check | Result |
| --- | --- |
| H7 focused tests | `33 passed` |
| Full scholarly-harness tests | `68 passed` |
| H7R5 contract validation | accepted |
| H7R5 contract hash | `caab233fd5f68c22d0d70d92bf0639709492f0bbacc5270478a2452420bce61a` |
| Concurrent recovery/dispatch test | both rejected while controller lock is held |
| Validation-failure call record test | terminal status plus input/cached/output usage and exact errors |
| Restartable dry run | 17 actions, restart, then complete 64/2 schedule |
| Model calls | `0` |
| Mission validators | accepted |

## Nonclaims

This does not establish a valid comparison, workflow advantage, readability
improvement, scientific correctness, product readiness, or permission to edit
M7 or the installed readability skill. Any H7R5 model-backed execution requires
new explicit PI authorization.
