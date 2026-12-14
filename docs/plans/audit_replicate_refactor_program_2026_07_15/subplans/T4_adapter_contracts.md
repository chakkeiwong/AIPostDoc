# T4 Adapter Contracts Subplan

## Objective

Define target-neutral protocols for corpus ingestion, reviewed-package replay,
bounded runtime, scientific stage execution, and artifact validation.

## Entry Conditions

T1 package exists; T2 baseline is truthful; T3 witness policy is recorded.

## Required Artifacts

- typed adapter/domain contracts;
- one reviewed-package adapter;
- contract tests with fake deterministic adapters;
- `results/T4_result.md`.

## Checks And Reviews

- no case names in core modules;
- adapter result schema rejects claims-authority fields;
- artifact provenance links inputs to outputs;
- focused unit tests.

## Evidence Contract

Adapters may produce evidence and diagnostics, never scientific authority or
promotion decisions.

## Forbidden Claims/Actions

No fresh third-party runtime or publication. No paper-specific branch in core.

## Handoff

T5 begins when two fake adapters can produce deterministic typed results through
the same interface.

## Stop Conditions

Stop if the adapter contract must encode a paper's equations or fixed paths.
