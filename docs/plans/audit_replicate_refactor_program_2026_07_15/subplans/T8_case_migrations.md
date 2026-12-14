# T8 Case Migration Subplan

## Objective

Run Born-Pfeifer and Aguiar-Gopinath through the generic core using separate
scientific plugins and preserve their exact evidence classes and nonclaims.

## Entry Conditions

T3 witness policy, T6 generic workflow, and T7 legacy isolation pass.

## Required Artifacts

- Born-Pfeifer adapter and replay/runtime records;
- Aguiar-Gopinath adapter and point-moment records;
- two-plugin integration tests;
- `results/T8_result.md`.

## Checks And Reviews

- no manual state or ledger mutation;
- all numerical vetoes run before interpretation;
- adapter-specific defaults and assumptions are recorded;
- one read-only review for material scientific interpretation.

## Evidence Contract

The core owns orchestration; plugins own equations, targets, and numerical
diagnostics. Exactness and historical-runtime identity remain case-level claims.

## Forbidden Claims/Actions

No automatic new paper, new model run, publication, or claim promotion.

## Handoff

T9 begins when both cases complete through the same core interfaces.

## Stop Conditions

Stop if either migration requires a paper-name conditional in generic code.
