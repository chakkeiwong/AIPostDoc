# DATA-SG300-173: Data-Loading Claim Boundary

Date: 2026-05-20
Operation id: `OP-173`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Data and measurement
Review target: `node_execution`

## Research Question

What exactly can be claimed from the final CSV fixture and pydsge data-loading methods?

## Admitted Claims

- The local final CSV contains columns matching the eleven YAML observable names.
- pydsge documents methods that read observables from a `pandas.DataFrame` using YAML definitions.
- Diagnostic data loading is a legitimate documented-candidate component.

## Blocked Claims

- The final CSV reconstructs the raw FRED/SOMA/EBP/ACM pipeline.
- The YAML observable formulas have been compiled into a production observation matrix.
- pydsge likelihood/filter readiness has been established.
- A diagnostic `.mod` candidate gains solution, determinacy, OBC runtime, or likelihood badges from
  data loading alone.

## Claim Delta

This boundary prevents a drift observed in prior runs: a correct data fixture can be useful without
being promoted into likelihood readiness.
