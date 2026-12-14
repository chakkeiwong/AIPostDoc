# BGS Diagnosis Freeze Reset Memo

Date: 2026-08-06

## Frozen Baseline

The canonical baseline is the 515-page forensic PDF
`bgs_forensic_opening_repaired_2026_08_02.pdf` with SHA-256
`eb386fbe7b0ce6aa60ca32f1b2f00b83a552892d67c6a015a35ed26a792dc2e7` and the
v7 paragraph ledger with SHA-256
`67f95536c985df9b340216050d469450f687be80a912d81972a23eda29a9cda2`.

## Coverage Freeze

The authoritative partition covers all 2,775 ledger IDs exactly once: 1,960
`fine`, 815 `revised`, and zero `unresolved`. The partition spans historical
restart-v3/v4/v5/v6 files for the early pages and canonical restart-v7 files
from physical page 60 onward. Physical pages 9--18, 52, and 81 are intentional
empty structural windows. Legacy one-page files overlapping canonical redo
batches are excluded from authority but retained as historical evidence.

The only ordering exception is the documented PDF-float placement of P02489 and
P02490: their source/ledger order is between P02488 and P02491, while their
captions render on physical pages 459 and 460. Packet order follows rendered
pages; source/ledger order remains the identity key.

## Scientific Findings

The diagnosis preserves the positive restricted candidate, public author-output
replay, exact sampler-backed table arithmetic, bounded appendix reconstructions,
and same-surface pydsge--Dynare likelihood parity. It also preserves the live
theta-shock-variance ridge, adverse separated-start posterior diagnostics,
exact lower-bound/OBC failure, missing full-system/source contracts, and
variant-specific Appendix I--L gaps. The D140 replay repair replaces the wrong
time-average display with the across-draw date series and outcome-specific
extrema. The regime-margin repair restores binding `<= 0` and slack `> 0`.

## Execution Decision

Diagnosis is frozen. Candidate editing may begin only in an isolated successor
source namespace, using revised rows and their meaning-preservation records.
The protected baseline source tree and PDF remain untouched. Build, source-delta,
rendered-page, and equation/citation preservation checks are required after each
chapter-sized slice. Independent-reader and PI acceptance remain pending.

## Why The Previous Process Stalled

The failure was process-induced: overlapping persistent turns wrote the same
namespace, one-page work units repeated packet/render/read/validate overhead,
baseline reconciliation was not enforced before later packets, and no complete
authoritative range map existed across restart versions. This memo and the
manifest make ownership, baseline, source order, float-order exception, and
excluded historical files explicit before successor editing.
