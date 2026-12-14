# BGS final release

Updated: 2026-10-25 HKT

## Current final edition — October 25, 2026

[Read the final monograph: bgs_final_2026_10_25.pdf](bgs_final_2026_10_25.pdf)
— 636 pages. The user designated this edition as the final release and
authorized its Git commit and push on October 25. It supersedes the August 12
edition as the document to read.

| File | Role |
| --- | --- |
| [Final PDF](bgs_final_2026_10_25.pdf) | Current final edition; identical to the approved v166 PDF. |
| [Release record](bgs_final_release_record_2026_10_25.md) | User authorization, verification and remaining review work. |
| [Release manifest](bgs_final_release_manifest_2026_10_25.json) | PDF and evidence hashes, source checkpoint and superseded edition. |
| [Frozen source and build](release_2026_10_21/build_evidence/recurrence_exec_v166/) | v166 wrapper, source, figures and build evidence. |
| [Preservation check](release_2026_10_21/revisions/language_2026_10_24/v166_verification.json) | Equation, reference, source and navigation preservation checks. |

The final PDF has SHA-256
`f87371ee7588f64d0ae30270b89e4b035af3f10031b1d0c742dd1e3ab732bf1c`.
Its title-page revision date is October 24; the release date is October 25.
Release approval is recorded separately from the unfinished continuous and
independent reading, exhaustive equation/source checks and matching standalone
source-package rebuild. Their scope is explained in the release record.

## Purpose

This folder contains the current final monograph and its release records,
alongside earlier editions and the evidence used to develop them.

## Superseded August 12 edition

The 526-page [August PDF](bgs_final_2026_08_12.pdf) remains at its original
path to preserve historical comparisons. Its SHA-256 remains
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
The [August release record](bgs_final_release_record_2026_08_12.md),
`bgs_final_release_manifest_2026_08_12.json`, wrapper and original build
evidence retain their historical scope. The July domain-reader rewrite remains
under `archive/2026_08_12/`.

## Historical Restart Candidate (Archived)

| File | Role |
| --- | --- |
| `archive/2026_08_12/bgs_domain_reader_rewrite.pdf` | Historical reader-facing PDF. |
| `archive/2026_08_12/bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex` | Historical master LaTeX source. |
| `archive/2026_08_12/bgs_domain_reader_rewrite_2026_07_28/` | Historical included source fragments and audits. |
| `archive/2026_08_12/bgs_domain_reader_rewrite_baseline_2026_07_28/` | Historical frozen source and PDF used for preservation comparison. |
| `../reset_memos/bgs_domain_reader_rewrite_repository_reset_memo_2026_07_29.md` | Restart state, evidence boundary, and repository hygiene policy. |

The historical report can be rebuilt from the local archive with:

```bash
cd docs/AIpostdoc/finalBGS
latexmk -g -pdf -interaction=nonstopmode -halt-on-error \
  -outdir=/tmp/bgs_domain_reader_rewrite_build \
  archive/2026_08_12/bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex
```

Its build record is
`archive/2026_08_12/bgs_domain_reader_rewrite_2026_07_28/final_build_and_hash_manifest_r11.md`.
The deletion and suppression decision is recorded in
`bgs_domain_reader_rewrite_2026_07_28/deletion_and_suppression_audit_2026_07_29.md`.

## Historical D446 document set

| File | Role |
| --- | --- |
| `bgs_final_committee_report_d446.pdf` | Historical committee report, superseded by the current final monograph above. |
| `bgs_final_committee_report_d446.tex` | LaTeX source for the main report. Image paths are adjusted so this file compiles from this folder. |
| `bgs_final_committee_report_d446_pdf_text.txt` | Text extract of the PDF for search, review, and no-overclaim checks. |
| `bgs_final_gap_closure_audit_d446.tsv` | Row-level mapping from the five D445 gaps to the D446 closure or true-blocker status. |
| `bgs_final_senior_pi_readout_d446.md` | Short senior-PI readout of what changed and what is still not claimed. |
| `bgs_final_build_and_review_record_d446.md` | Build, objective-delta, local-check, and Codex fallback-review record for the D446 report. |

## Historical D446 build

From this folder:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_final_committee_report_d446.tex
```

The TeX source uses figures stored in the project literature tree under:

```text
../literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/
```

The report has an inline bibliography environment, so no separate `.bib` file
is required.

## Historical D446 scope and scientific limits

The historical D446 package closes a restricted committee-report objective. It
does not claim final full-BGS publication-grade replication. The current
final edition retains the scientific limitations below. Its release approval
does not establish independent reader comprehension or new scientific results.

The report does not claim:

- final full-BGS model recovery;
- publication-grade posterior convergence;
- exact structural OBC/QE/CBL effect-size validation;
- exact Appendix I--L same-object posterior/table/figure replication;
- proof that the published paper is wrong;
- pixel-identical figure identity.

## Historical D446 source snapshot

The packaged report is copied from the D446 snapshot:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d446_remaining_gap_closure_2026_07_06/
```

The final-package TeX differs only in filename and relative figure paths needed
to compile from `docs/AIpostdoc/finalBGS`.
