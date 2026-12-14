# Hodrick-Prescott 1981 Filter Reconstruction

Paper: **Postwar U.S. Business Cycles: An Empirical Investigation** (`hodrick-prescott-1981`)

## Question

Can the source-defined Hodrick-Prescott filtering operator, endpoint treatment, and finite-lambda behavior be reconstructed from the 1981 discussion paper on deterministic fixtures?

## Result

A source-derived HP operator at lambda 1600 is tested on deterministic fixtures against the paper's linear-trend limit using independent solvers and analytical vetoes.

Scientific outcome: `partial_replication`
Selected candidate: `source-hp`
Declared validation vetoes: `0`

## Candidate Ranking

| Rank | Candidate | Score |
| --- | --- | ---: |
| 1 | `source-hp` | 0.140271339637 |
| 2 | `linear-trend` | 0.142263402724 |

## Limitations

- The historical U.S. dataset was not reconstructed.
- Table 1 and Figure 1 were not reconstructed.
- The 1981 discussion paper was not proven byte-identical to the 1980 working paper or 1997 journal version.
- The deterministic fixture does not establish the paper's empirical findings.
- Lambda 1600 is paper- and quarterly-frequency-bound, not a universal default.

## Nonclaims

- `not_complete_historical_empirical_replication`
- `not_table_1_replication`
- `not_figure_1_replication`
- `not_1980_1981_1997_version_identity`
- `not_universal_lambda_1600_default`
- `not_universal_paper_replication_capability`
- `not_product_readiness`
