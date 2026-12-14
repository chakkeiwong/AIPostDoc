# Ramey (2011) Official Author Materials

Retrieved: 2026-07-16

Source page: `https://econweb.ucsd.edu/~vramey/research.html`

## Durable Files

| File | SHA-256 | Static role |
| --- | --- | --- |
| `Ramey-Identifying-QJE-published.pdf` | `ca0bc380735a9460675af8bbb5a928ab20929b411616c7dac3eb28d053573b7b` | 50-page final QJE article, DOI `10.1093/qje/qjq008` |
| `Ramey_Govt_Public_Data.xls` | `f5da43471be92e8aee2f8080ad427c35613e650cd208527fd87213d4dc2ade5e` | author summary workbook saved 1 February 2011 |
| `govdat3908.csv` | `b5a3854a73550bd8478d826f7e50342a3249bd696f855c83a51b171299917267` | 281-row, 76-column VAR input; author page says updated 10 January 2013 to renormalize the GDP deflator |
| `var.do` | `3845280b6fda9b99347e33bf4d4b3862f1586ba60fc1b5068a9a466bc05683f8` | Stata VARs using Ramey--Shapiro dates |
| `varpdv.do` | `e0345a03a611c36eec82a5192943022cbc4caece3528035e64bfe0b35203684d` | Stata VARs using the 1939--2008 defense-news series |
| `varspf.do` | `6faed40bfef856c8f675f3c76c05270a3f8d59a91f7d44dea9383ae7d4bc2342` | Stata VARs using SPF forecast errors; comments record a 2018 typo correction |

## Static Audit Boundary

The programs specify four lags and a quadratic trend. `var.do` covers the
post-1947 baseline and alternative war dates, `varpdv.do` places defense news
first in a six-variable rotating system and defaults to 1939, and `varspf.do`
places the forecast error first. The program comments and current CSV establish
an author implementation route, but the 2013 data update and 2018 code comment
mean the current files are not automatically the exact 2011 publication vintage.

No program, workbook transformation, VAR, or bootstrap was executed.

