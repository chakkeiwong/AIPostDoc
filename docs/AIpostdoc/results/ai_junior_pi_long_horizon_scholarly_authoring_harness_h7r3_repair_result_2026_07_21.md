# H7R3 Scholarly Harness Repair Result

Date: 2026-07-21

Status: `deterministic_repair_preflight_accepted_no_model_calls`

## Decision

The H7R3 engineering repair is accepted for a new authorization boundary.
H7/H7R2 remain immutable historical evidence. H7R3 has not been launched with
Codex or any other model, and therefore provides no writing-quality,
readability, scientific, or comparative result.

## Failure Repaired

H7R2 exposed a persistent B0 failure in which the worker advanced its remote
conversation and candidate workspace, then reported rendered pages that did not
match the controller's post-edit map. The old recovery path could leave the
action blocked while the persistent arm remained logically retryable.

H7R3 repairs this boundary by:

- deriving the active-unit page map from the controller's post-edit rendered
  candidate and requiring exact equality with the worker declaration;
- atomically marking a persistent invocation or validation failure as a
  terminal `arm_vetoed` state;
- closing the failed action and call record with an explicit persistent-veto
  result;
- marking the remaining actions in that arm `skipped` with `arm_vetoed`;
- preventing `next_action()` from selecting any action in a vetoed arm; and
- preserving raw output, invocation manifest, pre-state, workspace, and event
  evidence.

Fresh-call failures retain the existing exact workspace restoration and retry
path. Persistent B0 is diagnostic-only after a veto and cannot be silently
retried or used in a ranking decision.

## Deterministic Evidence

| Check | Result |
| --- | --- |
| H7 focused harness tests | `25 passed` |
| Full scholarly-harness tests | `59 passed` |
| H7 contract validation | accepted |
| H7R2 contract validation | accepted with explicit historical non-runnable implementation-drift warning |
| H7R3 contract validation | accepted, schema `dynaremcp.scholarly_harness.h7_contract.v3` |
| H7R3 implementation manifest | bound to repaired `h7.py` implementation |
| H7R3 deterministic preflight | accepted, `0` model calls |
| H7R3 dry-run schedule | `64` completed, `2` conditional skipped, `0` model calls |
| H7R3 reserved maximum | `74` attempts: `62` mandatory + `4` conditional + `6` retries + `2` failure allowance |
| AI Junior PI mission validator | accepted |
| Scholarly readability mission validator | accepted |
| Live M7 dossier | unchanged |

The deterministic dry run reports the evidence boundary
`orchestration_only_no_model_or_readability_evidence`.

## Preserved Boundaries

- `tests/fixtures/scholarly_harness/h7/` was not changed.
- `tests/fixtures/scholarly_harness/h7r2/` was not changed.
- H7R2's prior result, reset memo, run artifacts, and veto remain historical.
- `tests/fixtures/scholarly_harness/h7r3/` is a new copied fixture namespace;
  its contract is the only current v3 runnable contract.
- No live scholarly artifact was edited.
- No model-backed command was launched.

## What This Does Not Establish

- no condition is viable, superior, or statistically ranked;
- no blind-reader advantage or long-horizon writing improvement;
- no elimination of context rot;
- no scientific correctness, source fidelity, or publication readiness;
- no improvement to M7 or the industry-DSGE dossier;
- no product-readiness or hosted-worker claim.

## Next Authorization Boundary

The next action is a new explicit human decision on whether to launch the
H7R3 model-backed comparison. If authorized, use only the frozen H7R3 contract,
record all attempts under a new run directory, and stop or veto a persistent
arm on the first post-call validation failure. Do not resume H7 or H7R2 and do
not edit M7 as part of that run.
