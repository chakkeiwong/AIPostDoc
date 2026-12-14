# DATA-SG300-069: Transform Trace And Source Absence Certificate

Date: 2026-05-19
Operation id: `OP-069`
Selected node: `DATA-RAW-MANIFEST-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `node_execution`

## Research Question

Can the local bundle support raw parity for the final CSV?

## Transform Trace Available

The MATLAB script provides transform formulas for the major final columns:

- `GDP`, `Cons`, and `Inv`: per-capita real growth rates using GDP deflator and population.
- `Lab`: log average hours adjusted by employment/population and demeaned.
- `Infl`: GDP-deflator inflation.
- `Wage`: real wage growth.
- `FFR`: quarterly federal funds rate.
- `CB_Bonds_10Y`, `CB_Loans`, and `CBL`: balance-sheet ratios against GDP with unit conversions.
- `GZSpread`, `ACMTP10`, and `R10obs`: external spread/term-premium/rate sources converted to
  quarterly values.

## Raw Source Absence

The local bundle lacks the raw workbooks/files needed to rerun all transforms:

- `SOMA_data.xlsx`;
- `ebp_csv.csv`;
- `ACMTermPremium.xls`;
- live FRED download cache for the listed FRED series.

## Certificate

Raw parity is blocked, not disproved. The final CSV is usable as a cited fixture, but the run cannot
claim reproducible data reconstruction from raw sources.

## Child Nodes

- `DATA-RAW-FRED-CACHE-MANIFEST-02`;
- `DATA-SOMA-WORKBOOK-WITNESS-02`;
- `DATA-EBP-ACM-SOURCE-WITNESS-02`;
- `DATA-FINAL-CSV-TO-YAML-OBS-SUBSET-02`.
