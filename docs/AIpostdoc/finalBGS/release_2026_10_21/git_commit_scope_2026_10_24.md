# Git checkpoint through v105

The user explicitly requested this local commit on October 24, 2026. No push,
publication, release acceptance, manuscript edit or scientific rerun is included.

## Scope and skeptical preflight

Commit the release directory's active manuscript inputs, frozen source history,
current v105 PDF, packaged historical deliveries, captured sources, build and
review tools, verification evidence and four BGS plans. Preserve unrelated
changes to `scripts/scholarly_whole_document_audit.py` and
`tests/scholarly_harness/test_whole_document_audit.py` outside the commit.

Preflight found that the repository-wide ignore rule hides all directories
named `source`, including this manuscript's active TeX. The local ignore rules
explicitly include active and frozen sources and the manuscript's two figures.
All external project inputs used by v105 are already tracked. The current
candidate remains v105; the protected v15 package is not its source bundle.

The scope passes review after correcting those omissions: retain exact
hash-bound evidence bytes; exclude only repeated build PDFs and generated
page-image copies; do not treat a successful commit as mathematical correctness
or whole-book acceptance. Stop if required compiled inputs are missing, the
current hashes differ, or unrelated changes enter the index. No new model,
parameter, source or scientific conclusion is introduced.

## Retention

Historical build PDFs, LaTeX byproducts and rendered page images remain on disk
but are not added to Git. Their manifests, review records and frozen TeX remain
available for provenance and reconstruction. Root-level packaged historical
PDFs and source archives remain tracked, as does the latest working v105 PDF.
This follows the repository's existing treatment of repeated authoring builds.
No files are deleted.

Existing v105 build, algebra, preservation and navigation checks are recorded
in `revisions/recurrence_2026_10_22/ch6_reference_ch7_firms_v105_result_and_reading.md`.
The commit check verifies source/PDF hashes, required compiled-input inclusion,
staged scope and preservation of the unrelated working changes. It does not
repeat a full manuscript or human-comprehension review.
