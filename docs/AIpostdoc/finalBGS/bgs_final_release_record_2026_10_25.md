# BGS final release record

Date: 2026-10-25 (Asia/Hong_Kong)

## Release decision

The user explicitly designated the v166 monograph as the final release and
authorized its placement in `docs/AIpostdoc/finalBGS`, replacement of the
previous current edition, record updates, a Git commit and a push. The current
release is:

`bgs_final_2026_10_25.pdf`

It is a byte-for-byte copy of the committed v166 PDF
`release_2026_10_21/build_evidence/recurrence_exec_v166/bgs_release_candidate_2026_10_21.pdf`.
The release copy has 636 pages, 8,129,610 bytes, and SHA-256
`f87371ee7588f64d0ae30270b89e4b035af3f10031b1d0c742dd1e3ab732bf1c`.
The v166 source and build checkpoint is commit
`b0a7415923ed5a3f87051e176cc9f1e2c64ab95b`.

The request referred to `bgs_final_2026_06_12.pdf`. No June 12 file exists in
the repository. The existing previous final edition is the August 12 file,
`bgs_final_2026_08_12.pdf`; it remains at its original path and is superseded
as the current final edition. Its 526 pages and SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11` are
unchanged.

## What was released

The release copies the already verified v166 bytes. It does not edit the
manuscript, rebuild the PDF, rerun the economic model, or alter the source
checkpoint. The frozen wrapper, source tree, figures, build manifest and
language review records remain under
`release_2026_10_21/build_evidence/recurrence_exec_v166/` and
`release_2026_10_21/revisions/language_2026_10_24/`.

The release manifest is
`bgs_final_release_manifest_2026_10_25.json`. It records the authorization,
hashes, page counts, source and figure checks, navigation checks, provenance,
superseded edition and remaining work.

## Verification performed for this release

Before copying, the source PDF hash was matched against the frozen build
manifest, the v166 Git blob and the candidate verification record. The 54
frozen source-input hashes and 7 presentation-figure hashes were matched both
to the frozen build directory and the active release source tree. The copied
PDF was then checked byte-for-byte against the source PDF.

The copied PDF has 636 pages, 826 valid internal GoTo or named destinations,
and 367 outline entries whose targets lie within the document. The August PDF
still has 526 pages and its original hash. The v166 preservation record reports
no LaTeX warnings, no overfull boxes, no invalid links or outline targets, and
24 underfull diagnostics. The changed-page review inspected all 29 v166 changed
pages, and the aligned equal-text raster check found 607 unchanged body pages
with identical rasters.

These are preservation and bounded rendered-regression checks. They do not
constitute a fresh continuous read of all 636 pages, a complete-Part or
cumulative read, independent reader acceptance, or an exhaustive mathematical
and source audit.

## Remaining review and scientific work

The release decision does not erase the documented limits. Follow-up work
remains to:

- read the frozen candidate continuously, including Part and cumulative transitions;
- obtain independent reader and target-reader comprehension feedback;
- complete equation, source-location and substitution checks;
- reconcile earlier substantive removals and inspect relevant source versions and errata;
- create and cleanly rebuild a matching standalone v166 source package (the protected v15 package reproduces v15 only).

The corrected complete economic model was not executed by this editorial work.
Exact full-BGS replication, reliable posterior convergence and structural
validation of all lower-bound counterfactuals remain unestablished. Those are
scientific limitations of the report, not reasons to misstate the user's
release decision.

## Git delivery

The release commit contains the October 25 PDF, release manifest and record,
updated current-release pointers, and the existing v166 source and review
evidence. The unrelated working-tree edits in
`scripts/scholarly_whole_document_audit.py` and
`tests/scholarly_harness/test_whole_document_audit.py` remain outside the
release commit.
