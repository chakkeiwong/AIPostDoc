# Hansen Reader Report Readback

Date: 2026-07-13

Artifact: `hansen_1985_replication_note.pdf`

Status: `MATERIAL_READER_DELTA_REVIEWED_COMPLETE_WITH_LIMITS`

## Rendered Artifact

- PDF build: pass with `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
- Page count: 6.
- Extracted text: 18,116 bytes after the report-review repairs; the refreshed
  final extract contains all required anchors.
- Font embedding and Unicode maps: pass according to `pdffonts`.
- Final build log: no warning, overfull, underfull, undefined-reference, fatal,
  or error lines.

The first build used an installed Palatino style whose font metrics were not
installed. The report switched to local Latin Modern. The first readable PDF
then exposed overlapping labels in the main timing table. The table was
rewritten with stacked mean/CI cells, rebuilt, and visually inspected. Its
final values and labels are legible. These were delivery/readability repairs;
no scientific value, threshold, or conclusion changed.

The material review then caught a missing calibration summary and an overly
categorical filtered-volatility sentence. The source-model section now shows
the full source calibration and shock-law boundary. The results section now
reports the measured small paper/code window differences. Pages 2--4 were
rebuilt, extracted, and visually inspected; both repaired passages are legible.

## Two-Minute Reader Questions

| Reader question | Same-artifact answer | Location | Status |
| --- | --- | --- | --- |
| What is the economic mechanism? | Work lotteries plus complete insurance turn fixed individual hours into a linear aggregate hours cost, making employment more responsive without assuming infinite individual intensive-margin elasticity. | pp. 1-2, Section 2 | pass |
| What is the discrepancy? | Hansen reports output-capital correlations 0.06 and 0.05; current code capital yields about 0.36. | p. 1 and Table 1 | pass |
| Why can the capital dates differ? | Paper production uses beginning-of-period `k_t`; current code `k` is the chosen `k_(t+1)`, while `k(-1)` is paper `k_t`. | pp. 2-3, equation 12 | pass |
| Is the comparison fair? | Both timing choices use the same fixed paths, shocks, 115-quarter samples, log transform, HP filter at 1600, and paired stratified bootstrap. | p. 3, Section 4 | pass |
| What does the evidence show? | Paper timing gives 0.0607 and 0.0573; code timing gives 0.3583 and 0.3587; all ten batch contrasts are negative and pooled CIs exclude zero in the supporting direction. | pp. 3-4, Table 1 | pass |
| Were numerical vetoes checked before interpretation? | Determinacy, steady state, path parity, capital shift, HP residuals, counts, pairing, rerun equality, source hashes, and implementation hashes pass. | p. 4, Section 6 and Table 2 | pass |
| What failed? | The pinned helper hits a Dynare 5 version-comparison incompatibility before binary readback; this is explanatory and does not invalidate direct paths or common measurement. | p. 4 | pass |
| What is the strongest alternative explanation? | Both implementations use a modern first-order approximation rather than Hansen's finite-neighborhood procedure. | pp. 4-5 | pass |
| What would overturn the timing conclusion? | A valid source-faithful original-method or author-runtime reconstruction where production-period capital does not improve the paired target-band loss. | p. 4, Section 7 | pass |
| Is exact replication claimed? | No. The original algorithm, random stream, initialization, and author runtime remain unrecovered. | pp. 1, 5-6 | pass |
| Can the package be checked locally? | Yes; the report and README give the package verifier and canonical run entry points. | pp. 5-6, Section 8 | pass |

## Source-Led Check

- The report follows Hansen's production/resource/capital sequence before
  presenting code timing.
- It derives the lottery aggregation and both labor first-order conditions.
- It treats the pinned code as a third-party witness, not as author code.
- It distinguishes the paper's level technology law from the code's centered
  log law.
- It states the source calibration ($\beta$, $\delta$, $\theta$, $A$, $h_0$,
  $\gamma$, and innovation standard deviation) with the paper/code shock-law
  boundary.
- It describes paper/code capital as shifted retained windows of the same
  underlying path and reports the small measured volatility differences rather
  than claiming identical filtered volatility.
- It distinguishes modern first-order perturbation from Hansen's described
  finite-neighborhood method.
- It does not copy source prose verbatim; equations and mathematical sequence
  are attributed and explanatory prose is original.

## Scientific Claim Audit

| Claim | Evidence class | Verdict |
| --- | --- | --- |
| capital index mapping | source equation plus exact code timing map | supported |
| near-zero paper-timed correlation under modern first order | independent and same-source-object numerical evidence | supported |
| current code capital yields about 0.36 | same fixed paths/common measurement | supported |
| capital timing is the strongest explanation | ranked, source-grounded, falsifiable reconstruction | supported with limits |
| Hansen's original algorithm recovered | unavailable | explicitly not claimed |
| paper or code error as final truth | insufficient | explicitly not claimed |
| universal Audit-Replicate capability | one pilot cannot establish it | explicitly not claimed |

## Readback Verdict

The PDF is a material reader-facing artifact, not a reformatted governance
record. A macroeconomics reader can understand the model mechanism, disputed
statistic, timing explanation, experimental design, numerical evidence,
alternative explanations, falsifier, and exact replication boundary without
opening the phase plans. Independent material review of the repaired report and
package returned `AGREE`; no material reader or reproducibility finding remains.
