# Nekarda--Ramey (2011) Official Author Materials

Retrieved: 2026-07-16

Source page: `https://econweb.ucsd.edu/~vramey/research.html`

## Durable Files

| File | Bytes | SHA-256 | Static role |
| --- | ---: | --- | --- |
| `govindustry_published.pdf` | 685,366 | `197640e674e93be30502e8ddc0ccdf94582fcf9da9234e887a4a569ec3e1c56a` | 24-page final AEJ: Macroeconomics article |
| `AEJMacro-2010-0019-data.zip` | 3,006,998 | `babbb333a4873636d44830718a66a578781349e4e67e5ba1c898781c8ffae029` | submitted estimation data and Stata programs |
| `govindustry_data_construction.zip` | 96,178,092 | `a69edc1374b3f4617f7312ce1121c8ece31138e0d19c5641646c52a5abc1e978` | circa-2010 raw/intermediate data and construction programs, released with a 2021 readme |

## Static Audit Findings

The exact replication archive contains seven files. Its readme says `govind.do`
produces all paper results in Stata-SE 11.1 and requires Ben Jann's `estout`.
`govind.do` constructs the average 1963--1992 exposure and the 1963-share
alternative, runs annual industry/year fixed-effects reduced forms, and uses
lagged, current, and one-year-ahead exposure values in the final dynamic tables.
It uses `xtreg, fe` and `xtivreg, fe` without cluster or robust variance options.
The marginal-wage markup is explicitly constructed from the Bils-style
overtime factor.

The construction archive contains 141 entries, including `buildata.do`,
`iodata.do`, benchmark IO programs and source files, concordances, the circa-2010
NBER-CES file, and the assembled dataset. Its 29 June 2021 readme says the raw
data are included to audit construction and warns that both BEA and NBER data
have since been revised. Archive integrity tests passed.

The files strengthen publication-to-code alignment. They do not validate the
shift-share exclusion restriction, common-shock inference, exact output without
execution, or transfer to current-vintage industry data. No code, data
transformation, regression, or archive-internal executable was run.

