# DATA-SG300-094: Auxiliary Column Policy V2

Date: 2026-05-19
Operation id: `OP-094`
Selected node: `DATA-FINAL-CSV-TO-YAML-OBS-SUBSET-02`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `node_execution`

## Policy

The default diagnostic observation vector follows the YAML observable block. Therefore:

- `date` is an index, not an observable;
- `Hours` is auxiliary because YAML uses `Lab`;
- `CB_Bonds` is auxiliary because YAML uses `CB_Bonds_10Y`;
- `BAASpread`, `ACMTP10`, and `R10obs` are auxiliary spread/rate worlds, not default YAML rows.

## Claim Delta

The data chapter can now state why the final CSV has more columns than the YAML observable block
without treating that as an inconsistency. Extra columns are allowed as source fixtures, but they
do not enter the default likelihood claim without a separate model/observable contract.
