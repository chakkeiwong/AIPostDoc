# T6 Generic Workflow Subplan

## Objective

Implement the target-neutral workflow from intake through limited close, with
state-derived reports and explicit scientific outcome classes.

## Entry Conditions

T4 adapters and T5 restart store pass.

## Required Artifacts

- generic stage registry and gate engine;
- reviewed-package end-to-end vertical slice;
- report and close records;
- `results/T6_result.md`.

## Checks And Reviews

- fresh generic run reaches close using frozen reviewed evidence;
- no manual state mutation;
- close preserves evidence class and nonclaims;
- interruption at each transition.

## Evidence Contract

The first close is `reviewed_existing_evidence`, not fresh replication. A generic
close must show who produced each scientific artifact.

## Forbidden Claims/Actions

No universal capability, exact replication, or product-readiness claim.

## Handoff

T7 begins when the generic core owns a complete limited close.

## Stop Conditions

Stop if the vertical slice requires direct imports from case modules in core.
