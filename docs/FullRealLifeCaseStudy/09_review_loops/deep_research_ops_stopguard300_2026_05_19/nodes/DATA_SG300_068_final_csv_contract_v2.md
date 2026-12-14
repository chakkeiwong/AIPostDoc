# DATA-SG300-068: Final CSV Contract V2

Date: 2026-05-19
Operation id: `OP-068`
Selected node: `DATA-RAW-MANIFEST-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `data_measurement_contract_operation`

## Research Question

What exact final-data contract can be documented from the local `BGS_est_data.csv` fixture?

## Contract

Delimiter: semicolon.

Header:

```text
date;GDP;Cons;Inv;Lab;Hours;Infl;Wage;FFR;CB_Bonds;CB_Loans;CBL;CB_Bonds_10Y;BAASpread;GZSpread;ACMTP10;R10obs
```

Rows:

```text
188 total lines = 1 header + 187 observations.
first observation date: 1-apr-73
last observation date: 01-Oct-2019
```

## YAML Observable Relation

The YAML observable block has eleven model observables:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

The final CSV contains additional columns not used in that YAML observable block:

```text
date, Hours, CB_Bonds, BAASpread, ACMTP10, R10obs
```

## Claim Delta

The final CSV contract is now documented precisely enough for a diagnostic reader. It is not yet a
production data contract, because raw source reconstruction and solved-state observation mapping
remain blocked.
