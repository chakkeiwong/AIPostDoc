# DATA-SG300-118: Helper Expansion Claim Boundary

Date: 2026-05-20
Operation id: `OP-118`
Selected node: `CH-DATA-STATE-ORDER-OBS-MATRIX-02`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `node_execution`

## Boundary

Admitted:

- all eleven YAML observables map to final CSV columns;
- helper dependencies can be listed from YAML;
- direct rows and helper rows can be separated.

Blocked:

- production observation matrix;
- solved-state column order;
- policy for lead/expectation helper `excessreturnkb`;
- likelihood/filter readiness.

## Claim Delta

State-order work moves from "missing solved-state order" to a precise helper-expansion blocker.
