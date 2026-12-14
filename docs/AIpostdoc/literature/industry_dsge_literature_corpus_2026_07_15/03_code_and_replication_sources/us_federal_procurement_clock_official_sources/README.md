# U.S. Federal Procurement Clock: Official Source Record

Retrieved: 2026-07-17

Status: `OFFICIAL_SCHEMA_AND_DOCUMENTATION_CAPTURED_STATIC_INSPECTION_ONLY`

## Decision Role

This package tests whether Candidate 2 can construct distinct public clocks for
procurement opportunity, award/action, obligation revision, scheduled
performance, delivery, and payment. It is a data-contract source unit, not a
paper, a causal design, or a downloaded research dataset.

The official sources support solicitation, action, obligation-modification, and
contractual schedule clocks. They do not expose a clean invoice-level sequence
of realized delivery and vendor payment dates in the inspected public FPDS
transaction schema. That absence materially narrows Candidate 2.

## Official Sources And Hashes

| File | Official source | SHA-256 | Static role |
| --- | --- | --- | --- |
| `Data_Dictionary_Crosswalk.xlsx` | USAspending API repository, `usaspending_api/data/Data_Dictionary_Crosswalk.xlsx` | `975eb6fef1fc139fa26b7a37c88b49af92ce3aa257968692dd30555f9f6d3ae0` | authoritative crosswalk for action, solicitation, performance, obligation, outlay, and accounting-state fields |
| `transaction_fpds_model.py` | USAspending API repository, `usaspending_api/awards/models/transaction_fpds.py` | `96675b7633286e5e6db2ff65fc18bfff1bad290cfe6523eab0c3883851e4ac4a` | public contract-transaction schema witness |
| `award_api_contract.md` | USAspending API repository, award-profile API contract | `05ccfd684124aa0a0eac0ddbe00eaf1b4da4cf28ee1234e568e321eb24c59974` | award date, recipient, latest contract attributes, and performance bounds |
| `transactions_api_contract.md` | USAspending API repository, transaction-history API contract | `76a50f3445670d8ee5488770d6583a7f6399a093a903dabfbab77344f1eba078` | action date/type, modification number, and transaction obligation |
| `sam_contract_opportunities_api.html` | GSA Open Technology, SAM.gov Get Opportunities Public API | `448b85ab4a22e33d139295cb1d6a3a6384b685a936d8c645dd12e69ed938fa62` | opportunity posted date, solicitation number, response deadline, notice type, and award fields when available |
| `contract_update_frequency.mdx` | USAspending website repository, frequency of contract prime-award updates | `e476dd29a8ec39de8b31977f39dcfbaeae1949d9e93be3ac39fc230200445289` | reporting/publication lags and DOD/USACE exception |
| `account_update_frequency.mdx` | USAspending website repository, frequency of agency account updates | `0c9d6202f37d23296f5ff5b37ce964f2fcef97afb1b8c404f36cf8d1b73576a1` | monthly File A/B/C reporting and pre-FY2022 outlay-coverage limit |
| `file_c.md` | USAspending website repository, File C definition | `3d0611916b3257b349c02fc4e4dc5309bccc72c0d2ef934abbc63e5d3f491873` | award-level lifetime obligation/outlay accounting by monthly reporting period |
| `data_validation_source_systems.mdx` | USAspending website repository, source-system validation note | `855b9193e89859a6e42ceaaa90e5c60b7081617008d425a22a54bc9045ec022f` | source-system and cross-file validation boundary |
| `obligations_vs_outlays.mdx` | USAspending official explainer | `e874ffacebe389a3c52075b78debf773ef447df6537b822602da8d0ab9b641a2` | obligation versus payment/outlay definition |

The current data-dictionary API response was inspected during retrieval but was
not retained as a second 358 KB copy. The hash-bound official workbook is the
durable field authority.

## Clock Classification

| Clock class | Public object | What it dates | What it does not date |
| --- | --- | --- | --- |
| opportunity event | SAM `postedDate`, `solicitationNumber`, `responseDeadLine`, notice `type` and `baseType` | public posting and response window of a notice version | first agency planning, private vendor information, or an unobserved amendment |
| solicitation field | FPDS `SolicitationDate` and `SolicitationIdentifier` | issuance/linkage information reported with a procurement transaction | proof that the opportunity was publicly advertised or first learned on that date |
| award/action event | FPDS `ActionDate`, SAM award date when available | issuance/signature or binding agreement for the reported action | database publication date or first information date |
| obligation modification | `ActionType`, modification number, `FederalActionObligation` | new work, funding-only action, change order, option, termination, administration, and the associated obligation/deobligation | expenditure, delivery, invoice, or cash payment |
| contractual schedule | performance start/current end/potential end and ordering-period end | agreed start, scheduled completion/latest scheduled delivery bound, optional completion, or last order date | observed completion or realized delivery event |
| accounting/reporting state | File C outlays and delivered/undelivered, paid/unpaid balances | cumulative award/account status as of a monthly reporting period | invoice-level payment date or exact good/service delivery date |

## Revision And Availability Boundary

- The SAM public API returns only the latest active opportunity version.
  Historical versions require the separately published archive; active notices
  update daily and archived notices weekly.
- Contract actions are generally visible on USAspending within about five days,
  after a three-business-day FPDS reporting allowance and downstream publication.
- DOD and U.S. Army Corps of Engineers FPDS publication is delayed 90 days.
  Certain urgent actions can have a 30-day submission allowance.
- File C is submitted monthly. Award-linked outlays were required broadly only
  from FY2022; earlier values were optional except specified COVID reporting.
- USAspending validates linkages and business rules, but relies on source-system
  validation for FPDS and SAM and warns that extracted records may not always
  align with Treasury/OMB standards.

## Static Audit Boundary

No API query result was used as an empirical observation, no bulk transaction
or historical-notice data were downloaded, and no contract linkage, timing
distribution, event study, local projection, or causal estimate was run. Public
field existence is evidence of potential feasibility, not evidence of coverage,
accuracy, surprise, or identification.

