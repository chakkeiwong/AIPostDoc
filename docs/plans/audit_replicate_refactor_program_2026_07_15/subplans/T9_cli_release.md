# T9 CLI And Release Subplan

## Objective

Expose `run`, `status`, `resume`, `validate`, and `report` over the generic core
and verify the lane from a clean archive.

## Entry Conditions

T8 has two migrated case adapters and accepted close records.

## Required Artifacts

- high-level CLI integration;
- clean archive and package smoke tests;
- final lane result and close record;
- refreshed reset memo only if lane state changes.

## Checks And Reviews

- full Audit-Replicate suite;
- clean archive generic reviewed-package run;
- architecture scan;
- `git diff --check`;
- mission-control validator.

## Evidence Contract

CLI completion establishes usable engineering workflow, not universal paper
replication or product readiness.

## Forbidden Claims/Actions

No commit/push, publication, or global mission-state edit in this program.

## Handoff

The lane may close the program only with a result record that separates
engineering, numerical, and scientific ledgers.

## Stop Conditions

Stop if clean archive behavior depends on ignored workspace evidence or if the
CLI cannot report a truthful next action.
