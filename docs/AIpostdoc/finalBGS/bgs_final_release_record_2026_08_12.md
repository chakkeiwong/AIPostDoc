# BGS Final Release Record

Date: 2026-08-12

Superseded on 2026-10-25 by the user-approved final edition,
[bgs_final_2026_10_25.pdf](bgs_final_2026_10_25.pdf). See the
[October release record](bgs_final_release_record_2026_10_25.md).
The August PDF, its original manifest and the dated evidence below remain
unchanged historical records.

## Promotion

The repaired 526-page volume
`bgs_reader_journey_transition_repair_2026_08_09.pdf` is promoted under the
stable name `bgs_final_2026_08_12.pdf`. Its wrapper source is promoted under
`bgs_final_2026_08_12.tex`; the dated wrapper and included source tree remain
the hash-bound canonical source artifact.

## Acceptance Boundary

The release records the author-side state
`author_side_whole_document_repair_complete; independent_reader_pending`.
Compilation, ledgers, source preservation, and repository promotion do not
certify human readability, mathematical truth, exact full-BGS replication,
publication readiness, or PI acceptance.

## Evidence

- PDF: 526 pages; SHA-256 is recorded in the JSON manifest.
- Dated wrapper and active source tree: hashes are recorded in the JSON manifest.
- Frozen pre-edit TeX/PDF/SyncTeX and 526 rendered pages: retained in the final audit package.
- Final whole-document ledger and hierarchy manifest: rebound to durable local evidence paths.
- Regression and scholarly harness evidence: referenced by the existing result note.

The exact dated wrapper was rebuilt from `docs/AIpostdoc/finalBGS` into an
isolated output directory. The rebuild produced 526 pages with no fatal,
undefined-control-sequence, undefined-reference, undefined-citation, or
multiply-defined-label errors. Its extracted-text SHA-256 matched the
promoted PDF, and rendered pages 1--3 matched byte-for-byte. The PDF byte hash
changed only because pdfTeX regenerated creation/modification timestamps; the
stored promoted PDF remains the hash-bound artifact recorded above.

## Archive

All other top-level BGS versions present before this release were moved to
`archive/2026_08_12/`. Generated build and rendered-page material remains
available locally there but is not promoted as a reader-facing claim artifact.
The machine-readable archive map is in `bgs_final_release_manifest_2026_08_12.json`.
