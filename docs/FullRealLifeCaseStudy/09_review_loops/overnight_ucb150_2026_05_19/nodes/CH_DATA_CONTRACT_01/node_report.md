# Node Report: CH-DATA-CONTRACT-01

Node: `CH-DATA-CONTRACT-01`
Primary family: Measurement/data
Target chapter: Measurement, data, and likelihood-readiness contract
Target class: `chapter_package`
Disposition: `expanded_with_contract_children`

## Research Question

Can the data/measurement chapter move from "final CSV observed" to an auditable measurement contract
that distinguishes included observables, auxiliary series, blocked raw-source parity, and likelihood
readiness?

## Source Witnesses

1. `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv` is semicolon-delimited, not
   comma-delimited.
2. The CSV has 188 lines: one header and 187 data rows.
3. The CSV header contains 17 fields:
   `date`, `GDP`, `Cons`, `Inv`, `Lab`, `Hours`, `Infl`, `Wage`, `FFR`, `CB_Bonds`, `CB_Loans`,
   `CBL`, `CB_Bonds_10Y`, `BAASpread`, `GZSpread`, `ACMTP10`, `R10obs`.
4. YAML declares 11 observables:
   `GDP`, `Cons`, `Inv`, `Lab`, `Infl`, `Wage`, `FFR`, `CB_Bonds_10Y`, `CBL`, `CB_Loans`,
   `GZSpread`.
5. MATLAB script constructs additional series `BAA`, `R10obs`, `CB_Bonds`, and `ACMTP10`.

## Observable Contract

| CSV field | YAML observable? | Script construction witness | Contract status |
| --- | --- | --- | --- |
| `date` | no | save table date column | index only |
| `GDP` | yes | per-capita real GDP growth | included |
| `Cons` | yes | per-capita real consumption growth | included |
| `Inv` | yes | per-capita real investment growth | included |
| `Lab` | yes | demeaned hours | included |
| `Hours` | no | not in YAML observable list | auxiliary/variant pending |
| `Infl` | yes | GDP-deflator inflation | included |
| `Wage` | yes | real wage growth | included |
| `FFR` | yes | quarterly Fed funds rate | included |
| `CB_Bonds` | no | Treasury holdings adjusted by pre-2003 baseline | auxiliary/variant pending |
| `CB_Loans` | yes | Fed holdings of corporate bonds/liquidity component | included |
| `CBL` | yes | liquidity injections | included |
| `CB_Bonds_10Y` | yes | 10-year equivalent Treasury/GDP | included |
| `BAASpread` | no | BAA minus 10Y spread | auxiliary/variant pending |
| `GZSpread` | yes | GZ spread | included |
| `ACMTP10` | no | ACM term premium | auxiliary/variant pending |
| `R10obs` | no | 10-year Treasury constant maturity | auxiliary/variant pending |

## Artifact Deltas

### DATA-DELTA-01: Delimiter Contract

The final dataset must be read as semicolon-delimited. A comma parser sees only one field and will
silently fail the observable contract.

### DATA-DELTA-02: Row Count Contract

The observed final dataset has 187 quarterly data rows after the header. This is a final-dataset
witness, not raw-source reproduction.

### DATA-DELTA-03: Included Observable Set

The 11 YAML observables match a subset of CSV columns. Those 11 are the included estimation
observables unless later evidence shows a different runtime selection.

### DATA-DELTA-04: Auxiliary Column Policy

The extra CSV columns must be classified as index, auxiliary, variant, or excluded. They cannot be
silently included in likelihood work.

### DATA-DELTA-05: QE Observable Ambiguity

Both `CB_Bonds` and `CB_Bonds_10Y` exist in the final CSV, but YAML uses `CB_Bonds_10Y`. The
contract must preserve this distinction because the script constructs both from different sources or
adjustments.

### DATA-DELTA-06: Spread Observable Ambiguity

The CSV contains both `BAASpread` and `GZSpread`, while YAML observes `GZSpread`. `BAASpread` is an
auxiliary or robustness series unless evidence says otherwise.

### DATA-DELTA-07: Term-Premium Auxiliary

`ACMTP10` appears in the final CSV but not in the YAML observables. It should be treated as
auxiliary/diagnostic until a separate measurement equation is admitted.

### DATA-DELTA-08: Measurement Error Blocker

The paper/YAML policy of small measurement errors still needs covariance materialization. The data
contract cannot become likelihood-ready until measurement-error covariance is instantiated with
source-cited scale and ordering.

### DATA-DELTA-09: Raw-Source Parity Blocker

The MATLAB script references FRED, New York Fed SOMA, Federal Reserve EBP, and ACM term-premium
sources. The run uses existing local artifacts only, so raw-source reproduction remains blocked.

### DATA-DELTA-10: State-Observable Ordering Blocker

A likelihood-ready contract requires solved state ordering and observable ordering. The current
contract has observable names and transformations but no solved state vector.

## Child Nodes

| Child | Purpose |
| --- | --- |
| `CH-DATA-COV-IMPLEMENT-01` | instantiate measurement-error covariance policy |
| `CH-DATA-STATE-ORDER-01` | connect YAML observables to solved-state ordering once available |
| `CH-DATA-AUX-COLUMNS-01` | classify non-YAML CSV columns with evidence |
| `CH-DATA-RAW-PARITY-01` | reproduce raw-source pipeline only if permissions allow |

## Claim Status Changes

- Data chapter now has a concrete observable inclusion/exclusion contract.
- Likelihood readiness remains blocked by covariance, state ordering, and raw-source parity.
- Extra CSV columns are no longer ambiguous logs; they are explicit auxiliary/variant policy items.

