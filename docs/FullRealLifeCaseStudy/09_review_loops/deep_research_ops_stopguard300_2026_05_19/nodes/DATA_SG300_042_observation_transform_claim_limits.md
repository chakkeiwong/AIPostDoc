# DATA-SG300-042: Observation Transform Claim Limits

Date: 2026-05-19
Operation id: `OP-042`
Selected node: `TOOL-OBSERVATION-MATRIX-CONTRACT-BUILDER-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

What can the YAML/MATLAB witness map prove?

## Admitted Claims

- The local MATLAB script constructs named series corresponding to the YAML observable names.
- Growth rows for GDP, consumption, investment, inflation, and wage are explicit transformations.
- QE/CBL rows have explicit local GDP scaling formulas.
- `GZSpread` uses an external EBP CSV then quarterly averaging and scaling.

## Rejected Claims

- The witness map does not prove raw-source/vintage parity.
- It does not prove helper expansion into solved state variables.
- It does not prove production measurement covariance.
- It does not prove likelihood readiness.

## Claim Delta

The data candidate is strengthened as a local diagnostic measurement contract and protected from
overpromotion.
