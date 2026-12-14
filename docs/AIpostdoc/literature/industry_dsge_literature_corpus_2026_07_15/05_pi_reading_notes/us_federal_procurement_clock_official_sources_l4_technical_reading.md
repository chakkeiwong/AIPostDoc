# U.S. Federal Procurement Clock Official Sources: L4 Technical Reading

Source identity: official SAM.gov/GSA and USAspending/FPDS field definitions,
API contracts, repository schema, reporting-frequency documentation, and DATA
Act/File C accounting documentation, inspected 2026-07-17.

Reading state: `L4_DATA_CONTRACT_TECHNICAL_READ_COMPLETE_NO_DATASET_NO_EXECUTION`

## Why this source unit can change Candidate 2

Candidate 2 asks when procurement news reaches recipient, supplier, and
customer industries. The earlier question presumed a sequence from solicitation
through delivery and payment. That sequence is useful economically, but it is
not automatically observable in the public U.S. procurement records. Before
searching for a timing estimator, the lane must distinguish legal event dates,
contractual schedule dates, accounting-period states, and database publication
dates. Treating those objects as equivalent would make the empirical treatment
wrong relative to the stated news-timing target.

## Sources inspected

The hash-bound package under
`03_code_and_replication_sources/us_federal_procurement_clock_official_sources/`
contains the current USAspending data-dictionary workbook, FPDS transaction
model, award and transaction API contracts, SAM opportunity API documentation,
USAspending update-frequency notes, the File C definition, source-system
validation guidance, and the official obligation/outlay explainer. The package
README records individual hashes and official repository routes.

No empirical records, bulk downloads, archived notice vintages, or API output
entered an analysis dataset. No source code or endpoint was executed.

## Opportunity and solicitation clocks

The SAM.gov public Opportunities API exposes `postedDate`,
`solicitationNumber`, `responseDeadLine`, notice `type`, notice `baseType`, and
award information when available. This is the strongest public opportunity
clock in the inspected sources. It can date when a specific public notice
version was posted and when responses were due.

The current API has a decisive version limitation: it returns only the latest
active opportunity version. SAM directs users to separate active and archived
data services for all versions, with daily active updates and weekly archived
updates. A retrospective API query can therefore overwrite or omit the exact
notice version an agent observed in real time. Historical version capture is a
required design input, not optional provenance.

FPDS/USAspending separately exposes `SolicitationDate` and
`SolicitationIdentifier`. The official dictionary defines solicitation date as
the issue date required for specified contract actions above the simplified
acquisition threshold, including cases that were not advertised or competed.
It is therefore not equal to a universal public-news date. The identifier is a
linkage field, not proof that a clean one-to-one SAM notice match exists.

## Award, action, and obligation clocks

The official dictionary defines `ActionDate` as the date the reported action
was issued or signed by the government, or a binding agreement was reached.
The transaction API supplies action date, action type, modification number,
description, and `FederalActionObligation`. These fields create a transaction-
level legal/action sequence.

Action types are economically heterogeneous. They distinguish additional work,
supplemental agreements, funding-only actions, change orders, option exercises,
terminations, closeout, and administrative changes. Pooling all modifications
as fresh demand news would be wrong: some change quantities or options, some
only fund an existing commitment, and some terminate or administratively amend
it. A timing design must preclassify action types and obligation signs.

An obligation is a binding promise that will cause spending immediately or in
the future. `FederalActionObligation` is the transaction-level obligation or
deobligation, not a payment and not a measure of goods delivered. The BCT equal-
month outflow allocation is therefore one constructed spending path imposed on
these records; it is not an official observed cash-flow series.

## Contractual performance is not realized delivery

The transaction schema exposes period-of-performance start, current end,
potential end, and ordering-period end dates. The start date is the agreed date
on which contract requirements begin. The current end is scheduled completion;
for supplies its definition is tied to the latest scheduled delivery date. The
potential end assumes all options, and the ordering-period end is the final date
new orders may be placed under an indefinite-delivery vehicle.

These are schedule bounds. They do not record the actual date on which a
supplier delivered a good, an agency accepted a service, or performance was
completed. Calling them delivery dates would change the outcome being measured.

## Outlays and accounting states are not invoice clocks

An outlay is a payment that liquidates an obligation. File C contains award-
linked obligation and outlay amounts over the award's life, reported by agencies
each month. The data dictionary also distinguishes cumulative delivered/unpaid,
delivered/paid, undelivered/unpaid, and undelivered/prepaid balances.

Those distinctions can test whether an award remains in a broad delivery/
payment state at a reporting-period boundary. They do not expose the underlying
invoice, acceptance, disbursement, or vendor receipt timestamp. The inspected
FPDS transaction model contains a purchase-card-as-payment-method flag, but a
payment-method flag is not a payment date.

Coverage also changes over time. Monthly award-outlay reporting became broadly
mandatory in FY2022; earlier reporting was optional except the specified COVID
supplemental requirement from 2020. File C is thus a poor exact clock and an
uneven historical validation arm for a long pre-2022 sample.

## Legal event time versus public availability time

The legal action date is not the database publication date. USAspending states
that ordinary contract awards or modifications are generally available within
about five days: contracting officers normally have three business days to
report to FPDS, followed by transfer and publication. DOD and USACE records are
delayed 90 days, and specified urgent actions can be submitted within 30 days.

This distinction creates two possible estimands:

1. response around the legal contract event, which may be known privately or
   publicly through other channels before the database is updated; and
2. response around public database availability, which can be mechanically
   delayed and agency-dependent.

Neither is automatically the first information date. Historical SAM notices,
award announcements, bidder participation, media, and procurement rules are
needed to bound who could know what and when.

## Candidate 2 verdict

| Decision field | Verdict |
| --- | --- |
| Public event clocks that survive | opportunity posting/response deadline; solicitation issue/link; award or binding action; classified modifications and transaction obligations |
| Public schedule clocks that survive | performance start/current end/potential end and ordering-period end, explicitly as contractual bounds |
| Coarse validation states | monthly award-linked outlays and delivered/undelivered, paid/unpaid accounting balances, mainly from FY2022 |
| Unsupported presumed clocks | exact realized delivery, invoice, agency acceptance, vendor payment, or first private-information dates |
| Identification consequence | a defensible comparison is solicitation/opportunity versus award/base action versus economically classified obligation modifications versus BCT's constructed equal-month outflow; performance and File C can only bound or validate states |
| Revision consequence | historical SAM versions and reporting/publication lag must be preserved; a current latest-version or current-award download cannot be treated as the contemporaneous information set |
| Candidate-changing implication | Candidate 2 remains potentially feasible but is narrower and more measurement-intensive; delivery/payment timing is removed from the core public-data treatment unless a new source supplies actual event timestamps |
| Promotion veto | the candidate fails if opportunity-to-award linkage and version coverage are too selective, action types cannot be separated economically, pre-responses cannot distinguish anticipation from endogenous selection, or the design relabels schedules/accounting balances as realized events |
| Non-claim | field availability does not establish data completeness, surprise, causal identification, network linkage, or a DSGE shock process |

## Next research branch

The next literature search should not ask generically for a procurement event
study. It should prioritize designs that can work with multiple observed news
dates, test anticipation or pre-response, preserve revisions/historical
vintages, and distinguish distributed news from a smoothed expenditure path.
Sources that require exact delivery or invoice dates are lower priority unless
they introduce a new public administrative dataset.

