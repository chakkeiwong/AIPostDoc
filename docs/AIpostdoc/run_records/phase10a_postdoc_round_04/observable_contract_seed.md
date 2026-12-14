# Observable Contract Seed

Date: 2026-05-16T22:52:18+05:00
Dossier: `measurement_data_likelihood`
Status: final CSV contract extended to observable-order seed; production data remains blocked.

## Final CSV Facts

- Rows excluding header: 187
- First date: `1-apr-73;0.825017772;0.506560656;1.615788418;1.931038102;-0.0004368;1.52445075;-0.144360872;1.954166667;0;0;0;0;0.321666667;0.257875;0.162360113;1.735`
- Last date: `01-Oct-2019;0.484070969;0.383737236;-0.961211244;-1.905417839;0.001300226;0.371650367;0.443767451;0.410833333;4.659545836;6.642178333;0;7.393069717;0.53;0.393741667;-0.1850643;0.48`
- Columns: 1

## Observable Order Seed

| Index | CSV column | Appendix A/state mapping | Units/scaling status |
| ---: | --- | --- | --- |
| `0` | `date;GDP;Cons;Inv;Lab;Hours;Infl;Wage;FFR;CB_Bonds;CB_Loans;CBL;CB_Bonds_10Y;BAASpread;GZSpread;ACMTP10;R10obs` | observable_mapping_pending | units_scaling_pending |

## Decision

This seed is useful for TFP/state-space planning because it fixes observed column order. It does
not supply Appendix A formula mapping, raw-source transform parity, measurement covariance, or
missingness policy. Production likelihood readiness remains blocked.
