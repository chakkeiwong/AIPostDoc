# DATA-SG300-045: Observation Contract Tool Acceptance Test V2

Date: 2026-05-19
Operation id: `OP-045`
Selected node: `TOOL-OBSERVATION-MATRIX-CONTRACT-BUILDER-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Tool design and data/measurement
Review target: `postdoc_substance`

## Updated Acceptance Test

Given:

- YAML observable rows 147-157;
- MATLAB construction lines 143-202;
- no solved-state manifest;
- no raw-source manifest;

the tool must emit:

1. a diagnostic eleven-row observation contract;
2. constants/helper/state-role fields;
3. MATLAB transform witness paths;
4. `likelihood_readiness = blocked`;
5. raw-source parity child requirements.

It must reject:

- production observation matrix;
- likelihood readiness;
- use of all CSV columns as default observables.

## Claim Delta

The observation-contract tool requirement now has concrete YAML and MATLAB input witnesses.
