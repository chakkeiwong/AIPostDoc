# BGS document revisions and final release

## Final release — October 25, v166

[Read the final monograph](../bgs_final_2026_10_25.pdf) — 636 pages. The user designated v166 as the final release and authorized its Git commit and push on October 25. The [release record](../bgs_final_release_record_2026_10_25.md) and [manifest](../bgs_final_release_manifest_2026_10_25.json) bind this copy to the exact [frozen v166 PDF](build_evidence/recurrence_exec_v166/bgs_release_candidate_2026_10_21.pdf) and source checkpoint. It supersedes the August 12 final edition.

Chapters 18–19 now explain the equations, local software problems and corresponding remedies more directly. The corrected counterfactual descriptions distinguish shock-removal instructions from the resulting binding and slack regimes. The latest language pass names each calculation before its local research-record reference and preserves useful derivations, examples and recurrence.

The [language and exposition plan](../../../plans/bgs_whole_document_language_repair_2026_10_24.md) and [execution record](revisions/language_2026_10_24/result.md) distinguish repairs from remaining review. The [v166 preservation check](revisions/language_2026_10_24/v166_verification.json) passes against protected v114: 826 valid internal links, 367 outline entries, no LaTeX warnings or overfull boxes, and 24 underfull diagnostics. These checks cannot certify comprehension or scientific truth.

All 29 changed v166 pages received individual rendered inspection; 607 aligned equal-text pages have unchanged body rasters. The [changed-page review](revisions/language_2026_10_24/v166_rendered_review.json) and [raster check](revisions/language_2026_10_24/v166_equal_text_raster_check.json) record the scope. This is not a complete continuous read of v166. Complete-Part, cumulative, independent and human comprehension reviews remain unfinished. The user has approved release of the existing PDF; that decision does not mark these reviews complete. The frozen source, figures and review records are committed at `b0a7415923ed5a3f87051e176cc9f1e2c64ab95b`. The release copies the same PDF bytes without a rebuild or new economic-model run.

The [remaining-work assessment](revisions/language_2026_10_24/result.md#remaining-work) also identifies unfinished source/equation verification, reconciliation of earlier content removals, and a standalone source package rebuilt and compared with v166. The protected v15 package below reproduces v15. All earlier release statuses below describe those historical versions; they do not supersede the user's October 25 decision for v166.

## Protected packaged candidate — October 23, v15

The v15 draft restores useful reminders and examples where later arguments
depend on them. It expands the household, bank, capital-timing, shock-memory
and inference explanations while retaining the corrected algebra. Chapters
18–19 distinguish each problem, the required change, and what was actually
tested. The latest correction makes the numerical history distinguish a failed
shock-name lookup from a later mismatch between generating and evaluation
scales, before interpreting the recorded results.

- [Read the protected v15 monograph](bgs_monograph_candidate_2026_10_23_v15.pdf) — 531 pages, frozen `recurrence_exec_v15`.
- [Download its matching source](bgs_monograph_source_recurrence_2026_10_23_v15.tar.gz).
- [Refreshed execution plan](../../../plans/bgs_monograph_recurrence_execution_plan_2026_10_22.md) and [restoration decisions](../../../plans/bgs_monograph_restoration_and_recurrence_plan_2026_10_22.md).
- [Changes, review coverage and remaining work](revisions/recurrence_2026_10_22/execution_result_2026_10_23.md).
- [Latest changed-page review](revisions/recurrence_2026_10_22/v15_changed_page_review.md), [clean rebuild verification](build_evidence/recurrence_exec_v15_package_verification/verification.json), [delivery manifest](recurrence_manifest_2026_10_23_v15.json), and [checksums](recurrence_checksums_2026_10_23_v15.sha256).

The source archive was extracted into a fresh directory and rebuilt. All 531
page texts and full-page renderings at 72 dpi match the frozen candidate, as do
navigation and all 58 compiled project inputs. There are no overfull boxes or
LaTeX warnings; 16 underfull-box diagnostics remain. The archive contains 73
inputs, including inherited inactive TeX. It reproduces the manuscript and
figures, without rerunning the economic experiments.

```bash
tar -xzf bgs_monograph_source_recurrence_2026_10_23_v15.tar.gz
cd bgs_release_source
sh build.sh
```

Use a working TeX Live installation with pdfLaTeX and latexmk; verification
used TeX Live 2026. The built filename remains
`build/bgs_release_candidate_2026_10_21.pdf` to preserve the source layout.
Chapters 18–19 are physical pages 325–351 (printed 310–336) in this version.

**v15 remains a historical provisional candidate.** Its recorded
review combines earlier bounded reviews, exact unchanged-page comparisons and
new changed-page inspection; it is not a fresh continuous whole-book read.
The complete deletion reconciliation, universal equation/source audit,
successor/version/errata technical reading, independent whole-book acceptance
and human acceptance remain open. Dense numerical history, frequent schematic
openings and some sparse endings remain pacing concerns. Earlier PDFs,
archives and manifests below retain their historical identities.

## Previous v7 monograph revision — October 22

The revised monograph expands the reasoning between equations, repeats
necessary earlier results locally, and consolidates repeated source tours
into a more continuous argument. The full revised book received ordered
rendered review, followed by checks of the final corrections, and was
reviewed against the policies in `~/python/claudecodex/policies`.

- [Read the revised monograph](bgs_monograph_candidate_2026_10_22.pdf) — 529 pages, frozen monograph_v7.
- [Download its matching source](bgs_monograph_source_2026_10_22_v7.tar.gz).
- [Read the changes, review and remaining limits](revisions/monograph_2026_10_22/result_and_review.md).
- [Policy review](revisions/monograph_2026_10_22/policy_review.md), [content preservation](revisions/monograph_2026_10_22/content_preservation.md), and [delivery manifest](monograph_manifest_2026_10_22.json).

The source package rebuilds all 529 page texts and renderings at 72 dpi,
with matching navigation and compiled dependencies. Chapters 18–19 occupy
physical PDF pages 325–350 (printed pages 310–335). The earlier chapter
excerpt below belongs to the previous version.

```bash
tar -xzf bgs_monograph_source_2026_10_22_v7.tar.gz
cd bgs_release_source
sh build.sh
```

This is a reviewed candidate, not a claim that every error has been removed.
Human acceptance, the exhaustive equation/source audit and comprehensive
successor/version literature review remain open. Repeated diagrams and the
lengthy technical chronology remain pacing limitations. The bundle reproduces
the manuscript; it does not rerun the economic experiments. Earlier deliveries
and the provisional v6 monograph source archive are retained.

## Earlier Chapters 18–19 revision

The earlier October 22 revision makes Chapters 18–19 explicit about each problem,
the required change, and what has actually been tested. The document and
reproducible manuscript sources are ready for review.
Status: `release_candidate_agent_reviewed_human_acceptance_pending`.
The August 12 original and October 21 delivery are preserved.

- [Read Chapters 18–19](bgs_chapters_18_19_2026_10_22.pdf) — 27 pages, including the Part V opening; printed pages 331–357.
- [Read the updated full PDF](bgs_release_candidate_2026_10_22.pdf) — 554 pages, frozen integrated_v16.
- [Download the matching source bundle](bgs_release_source_2026_10_22.tar.gz).
- [Read the revision and verification record](revisions/chapters_18_19_2026_10_22/plan_and_result.md) and [independent follow-up](revisions/chapters_18_19_2026_10_22/independent_review_followup.md).
- [Current revision manifest](revision_manifest_2026_10_22.json) and [frozen build manifest](build_evidence/integrated_v16/manifest.json).
- [Master program](../../../plans/bgs_document_release_master_program_2026_10_21.md) and [program review](program_review.md).
- [October 21 result](release_result.md), [historical build manifest](build_manifest.json), [issue dispositions](reviews/consolidated_issue_dispositions.md), and [v11 review coverage](reviews/final_review_index.md).

The three reported defects are repaired: equation 7.5 uses `exp(epsilon)`;
the resource derivation defines its deviation variables before use; and
1.23–1.24 now shows the demand derivative, product rule and discounted
first-order condition.

Chapter 18 now shows faulty and replacement equations, derives the corrections,
and identifies unresolved source/code differences. Chapter 19 names the actual
local compatibility repairs and gives specific posterior, covariance,
parameter-update and lower-bound checks. A dependent bond-return paragraph in
Part IV now distinguishes today's realized return from the next expected return.
Historical computations retain their original equations; the proposed economic
changes have not been executed as a complete corrected model.

The new source archive was extracted outside the repository and built from an
empty output directory. All 554 page texts and full-page renderings match the
frozen candidate at 72 dpi; bookmarks, page labels and page links also match.
To build it yourself:

```bash
tar -xzf bgs_release_source_2026_10_22.tar.gz
cd bgs_release_source
sh build.sh
```

A working TeX Live installation with pdfLaTeX and latexmk is required. The
verified environment used TeX Live 2026. Output is
`build/bgs_release_candidate_2026_10_21.pdf`; this internal filename is retained
to preserve the frozen source layout. This archive reproduces the
manuscript and its figures; it does not rerun the economic experiments.

The chapter excerpt preserves the full document's printed page numbers and
remaps its bookmarks and internal links. Its one reference outside the excerpt
links to the full PDF's matching named destination when both files are kept
in the same directory.

The prior review covered the rendered v9 manuscript and later changed pages.
This revision adds ordered reading of the revised Part V and its boundaries,
the dependent Part IV paragraph and updated contents, followed by inspection
of every final changed page. Exact text/raster comparisons carry previously
read unchanged pages; they do not constitute a new full-book reading.
The original exhaustive per-equation and exact-source audit remains incomplete.
Human acceptance of comprehension, pacing and final release remains pending.
