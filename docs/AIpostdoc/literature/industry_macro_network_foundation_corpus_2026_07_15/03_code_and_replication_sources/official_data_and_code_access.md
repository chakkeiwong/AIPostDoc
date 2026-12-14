# Official Data And Code Access

## BEA Input-Output Data

Official page: `https://www.bea.gov/industry/input-output-accounts-data`

The page states that Supply-Use, Make-Use-Import, and Requirements tables are
available through BEA's Input-Output Interactive Data Application (`reqid=1602`).
FSW calibrate a supplier-by-user matrix from BEA use tables: rows are goods sold
as inputs, columns are using industries, and each element is divided by the
using industry's gross output.

S2 must choose before downloading:

- benchmark or annual table;
- current or historical classification;
- before- or after-redefinition basis;
- producer/basic versus purchaser price treatment;
- commodity-to-industry transformation;
- industry aggregation and concordance to output, price, employment, and
  investment data.

No BEA table was downloaded in S1, so the toy calibration is not labeled U.S.
data.

## Software Witness

`pymrio` (`https://github.com/IndEcol/pymrio`) is an established Python package
for input-output table parsing, aggregation, and accounting. Its README was
inspected. It was not installed, cloned, or executed because S1 needs only a
small transparent matrix implementation. It may be useful in S2 after the data
contract is fixed.

No official or author code for the FSW structural factor model was recovered in
the bounded search. The S1 code is therefore a source-grounded local baseline,
not a replication package.

## Special-Case Source Check

The FSW article points to a companion technical appendix and to Horvath (1998)
for the special case behind Eq. (9). A bounded 2026-07-15 search checked the
article's former Princeton path, Crossref, OpenAlex, Elsevier metadata/API, and
the publisher surface. The old appendix URL returned 404; Crossref/OpenAlex
identify Horvath DOI `10.1006/redy.1998.0028`, but no tractable public full text
was recovered (the publisher PDF surface returned 403 and full API view needed
credentials). This is an access blocker for interpreting “no labor” more
finely, not evidence about the correct interpretation.
