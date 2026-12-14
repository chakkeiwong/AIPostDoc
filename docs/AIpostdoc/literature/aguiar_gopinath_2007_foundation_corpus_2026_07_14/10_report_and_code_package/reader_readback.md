# Aguiar-Gopinath Reader Report Readback

Date: 2026-07-15

Artifact: `aguiar_gopinath_table5_replication_note.pdf`

Status: `RENDERED_AND_INDEPENDENTLY_REVIEWED_COMPLETE_WITH_LIMITS`

## Reader Contract

The rendered report must let a macroeconomics reader answer, without reopening
the phase plan:

| Question | Required same-artifact answer |
| --- | --- |
| What is the numerical object? | Ten paired 100,000-period HP-filtered finite simulations per beta branch. |
| What does the paper report? | Theoretical moments for Mexico Table 5 panel A, specification 1. |
| Is this exact replication? | No; the numerical objects, author runtime, GMM/data exercise, and empirical pipeline are unmatched. |
| Did numerical vetoes pass? | Yes; 20/20 processes and all frozen runtime checks passed. |
| What is compatible? | Paper beta: 5 rows; public-code beta: 6 rows. |
| What remains uncertain? | Nine of 20 branch-row classifications are Monte Carlo inconclusive. |
| Are fitted rows validation? | No; both fitted rows remain calibration checks. |
| What does beta change? | Only the net-export volatility row changes class; all paired mean shifts are small. |
| What would overturn the verdict? | Authoritative analytical moments, author code, or matched empirical/GMM evidence with materially different transformations or results. |
| Can existing evidence be checked locally? | Yes, with the no-model package verifier. |

## Render Record

- Build: pass with `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
- Page count: 4.
- Final PDF size: 205,493 bytes.
- Fonts: all embedded and all have Unicode maps.
- Build log: no warning, overfull, underfull, undefined-reference, fatal, or
  error lines after the stable second pass.
- Text extraction: pass with `pdftotext -layout`; all evidence-contract,
  branch-count, fitted-row, three-ledger, falsifier, and no-model anchors are
  present.
- Visual inspection: pages 1-4 have no clipping, overlap, malformed glyphs, or
  incoherent table cells. The first render split the public-code branch after
  three rows without repeating its branch label; the continuation header was
  repaired in the same report.

## Source And Claim Audit

- The report identifies the public model as third-party code, not author code.
- The paper's theoretical moments and the local HP-filtered finite simulations
  remain separate numerical objects in the headline, method, table discussion,
  verdict, and falsifier.
- Both fitted moments are labeled calibration checks in prose and every table
  occurrence.
- All 20 displayed rows are machine-checked against both the frozen JSON and
  CSV, not transcribed as reviewer assertions.
- The report separates engineering correctness, numerical validity, and
  scientific interpretation.
- The strongest alternative explanation is object mismatch; the falsifier is
  authoritative analytical, author-code, or matched empirical/GMM evidence.

Independent material review is preserved separately and is evidence, not
authority. The primary Claude Opus max-effort review returned `AGREE`; no
fallback was used and no material finding remained. This readback file is not a
scientific gate by itself.
