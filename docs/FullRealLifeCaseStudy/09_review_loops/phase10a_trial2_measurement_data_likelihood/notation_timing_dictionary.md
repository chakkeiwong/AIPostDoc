# Trial-2 Measurement/Data/Likelihood Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Observable Mapping

| CSV column | YAML measurement equation | Status |
| --- | --- | --- |
| `GDP` | `trend + dy` | mapped final-data observable |
| `Cons` | `trend + dc` | mapped final-data observable |
| `Inv` | `trend + di` | mapped final-data observable |
| `Lab` | `mean_l + l` | mapped final-data observable |
| `Hours` | none in YAML observables | extra final-CSV column |
| `Infl` | `mean_Pi + Pi` | mapped final-data observable |
| `Wage` | `trend + dw` | mapped final-data observable |
| `FFR` | `(PI/(beta*gamma^(-sig_c))-1)*100 + r` | mapped final-data observable |
| `CB_Bonds` | none in YAML observables | extra final-CSV column |
| `CB_Loans` | `eps_qe_k_GDP` | mapped final-data observable |
| `CBL` | `cbl` | mapped final-data observable |
| `CB_Bonds_10Y` | `eps_qe_b_GDP` | mapped final-data observable |
| `BAASpread` | none in YAML observables | extra final-CSV column |
| `GZSpread` | `mean_spread + excessreturnkb` | mapped final-data observable |
| `ACMTP10` | none in YAML observables | extra final-CSV column |
| `R10obs` | none in YAML observables | extra final-CSV column |

## Timing And Date Semantics

| Object | Semantics | Status |
| --- | --- | --- |
| script start date | `01-Jan-1973` | static script witness |
| script end date | `01-Oct-2019` | static script witness |
| final first date | `1-apr-73` | final CSV witness; start shifted by growth differences |
| final last date | `01-Oct-2019` | final CSV witness |
| rows | 187 data rows | final CSV witness |
| delimiter | semicolon | final CSV witness |
| missing literals | zero blanks/NaN strings | final CSV witness, not raw missingness proof |

## Transformation Nodes

| Node | Script operation | Gate status |
| --- | --- | --- |
| `DATA-GROWTH-DIFF` | log differences for GDP/Cons/Inv/Infl/Wage | static witness only |
| `DATA-QUARTERLY-RETIME` | retime monthly/weekly/daily to quarterly mean or last value | static witness only |
| `DATA-FILL-ZERO` | fill weekly/SOMA missing values with zero | missingness policy review debt |
| `DATA-RMMISSING` | drop missing rows after retiming for several series | missingness policy review debt |
| `DATA-CB-BONDS-PRE2003` | set Treasury holdings before 2003Q1 to 5.5 and subtract 5.5 | transformation review debt |
| `DATA-GZ-ACM` | load external GZ and ACM files | raw-source/vintage review debt |
| `DATA-FINAL-CSV` | final author output artifact | final-data witness only |

## Likelihood Readiness Nodes

| Node | Requirement | Status |
| --- | --- | --- |
| `MODEL-STATE-ORDER` | solved model transition and state vector | blocked |
| `OBS-ORDER` | observable vector tied to model states | partial final-data/YAML map only |
| `MEASUREMENT-COV` | measurement-error covariance or zero-error policy | blocked |
| `MISSINGNESS` | explicit missing-data treatment policy | blocked |
| `REFERENCE-FILTER` | reference likelihood/filter target | blocked |

## Forbidden Shortcuts

- Do not infer raw-source parity from final CSV facts.
- Do not treat zero literal blanks as proof that no missing data were transformed or dropped.
- Do not feed extra CSV columns into a likelihood silently.
- Do not claim likelihood readiness without model state order and measurement covariance.
