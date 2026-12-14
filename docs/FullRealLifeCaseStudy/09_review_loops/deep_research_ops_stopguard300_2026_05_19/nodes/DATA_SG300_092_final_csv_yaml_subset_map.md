# DATA-SG300-092: Final CSV To YAML Observable Subset Map

Date: 2026-05-19
Operation id: `OP-092`
Selected node: `DATA-FINAL-CSV-TO-YAML-OBS-SUBSET-02`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

Do the eleven YAML observables exist as columns in the final CSV fixture?

## Map

| YAML observable | CSV column present? |
| --- | --- |
| `GDP` | yes |
| `Cons` | yes |
| `Inv` | yes |
| `Lab` | yes |
| `Infl` | yes |
| `Wage` | yes |
| `FFR` | yes |
| `CB_Bonds_10Y` | yes |
| `CBL` | yes |
| `CB_Loans` | yes |
| `GZSpread` | yes |

## Extra CSV Columns

The final CSV also includes:

```text
date, Hours, CB_Bonds, BAASpread, ACMTP10, R10obs
```

## Claim Delta

The data branch now has a concrete final-fixture subset map: every YAML observable is present in
the final CSV, while extra columns are auxiliary and must not silently enter the default likelihood
vector.
