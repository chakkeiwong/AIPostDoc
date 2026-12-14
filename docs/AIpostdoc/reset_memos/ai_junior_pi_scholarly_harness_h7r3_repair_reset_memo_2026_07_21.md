# H7R3 Scholarly Harness Repair Reset Memo

Date: 2026-07-21

## Restart State

The H7R3 repair is complete through deterministic preflight. The live
comparison has not started. No model calls were made and the industry-DSGE M7
artifact was not edited.

Current contract:

`tests/fixtures/scholarly_harness/h7r3/h7_contract.json`

Current implementation:

`src/dynaremcp/scholarly_harness/h7.py`

Plan:

`docs/plans/ai_junior_pi_long_horizon_scholarly_authoring_harness_h7r3_repair_2026_07_21.md`

Result:

`docs/AIpostdoc/results/ai_junior_pi_long_horizon_scholarly_authoring_harness_h7r3_repair_result_2026_07_21.md`

## Why H7R3 Exists

H7R2 failed at the persistent B0 unit-002 edit/readback boundary. The worker
declared pages `[4,5,6]`, while the controller's post-edit map was `[4,5]`.
Because the persistent conversation could not be rolled back, resuming or
restoring that arm would have changed the comparison object.

H7R3 therefore makes persistent conversation failure terminal for that arm.
It also makes the controller-derived rendered map authoritative and requires
exact worker agreement.

## Verified Invariants

- persistent invocation or validation failure yields arm status `arm_vetoed`;
- the failed action is terminal and no action in that arm remains `running`;
- remaining arm actions are skipped and cannot be selected by the frontier;
- the call record preserves the terminal veto status and failure payload;
- fresh-call failures still restore the exact pre-state and remain retryable;
- H7R2 remains historical and is not reused;
- the v3 contract binds the repaired implementation and has a `74`-attempt
  worst-case reservation;
- deterministic preflight and dry-run make `0` model calls.

## Do Not Do

- do not resume `/tmp/scholarly_harness_h7r2_live_2026_07_20`;
- do not mutate the H7 or H7R2 fixture trees;
- do not treat deterministic tests or dry-run output as readability evidence;
- do not edit M7 or integrate the harness into the readability skill;
- do not launch a model-backed H7R3 run without fresh explicit authorization.

## If H7R3 Is Authorized

Start a new run outside the fixture tree with the frozen v3 contract. Preserve
every attempt directory. If B0 reaches a post-call validation failure, accept
the terminal `arm_vetoed` result as the boundary and do not retry or rank that
arm. Any comparison conclusion remains blocked until the complete planned
evidence and independent reader/PI review exist.
