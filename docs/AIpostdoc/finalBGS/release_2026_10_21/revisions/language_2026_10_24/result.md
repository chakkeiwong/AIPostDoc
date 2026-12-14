# Language and exposition repair: execution record

Updated 2026-10-25. User-designated final release: v166, 636 pages.
PDF SHA256: f87371ee7588f64d0ae30270b89e4b035af3f10031b1d0c742dd1e3ab732bf1c.
Protected comparison: v114 at commit 79d54778436059d084270bb5eb6dcba69f70f0f7.

The user subsequently instructed us to mark this PDF as the final release,
replace the previous edition in `finalBGS`, update the records, commit and
push. The final copy is [bgs_final_2026_10_25.pdf](../../../bgs_final_2026_10_25.pdf),
identical to the frozen v166 PDF committed at
`b0a7415923ed5a3f87051e176cc9f1e2c64ab95b`. The
[release record](../../../bgs_final_release_record_2026_10_25.md) distinguishes
that approval from the unfinished reader and scientific checks below.

## Manuscript changes

Phases99–100 repair Chapters 18–19 and 16 related mask/layout passages. Read-only inspection of the historical code caught a substantive terminology error: the supplied masks remove selected shocks; they do not impose binding/slack dates. The correction is documented in phase100_mask_source_review.json. All 52 changed v160 pages were individually viewed; 582 aligned equal-text body rasters are unchanged. v159 is retained as an intermediate draft requiring this correction.

Phase111 repairs 16 sentence openings in which a local research-record identifier had replaced the name of the calculation. The revised sentences now identify the replay, comparison, sampling continuation or source inspection first, while retaining the record reference and its explanatory footnote. The same pass clarifies the investment first-order-condition exposition, the one-point likelihood comparison, source-compressed algebra, and the additional evidence required for stronger conclusions. All 29 changed v166 pages were individually viewed; 607 aligned equal-text body rasters are unchanged. The page review is recorded in v166_rendered_review.json and the raster result in v166_equal_text_raster_check.json.

A current-PDF sentence-opening screen finds no sentence beginning directly with `local record D...`. That search does not detect every sentence in which a record identifier acts as the grammatical subject. The remaining uses of `interface`, `pipeline`, `canonical`, and `object` occur in software or substantive model contexts identified by the surrounding prose; lexical counts remain diagnostics rather than a readability verdict.


Phases96–98 repair69 manuscript passages and diagrams, plus one exact layout-digit checker exception. Chapters15–17 explain the economic comparisons and their dates, remove false diagram sequences, identify omitted model definitions, and distinguish three numerical tests. A semantic correction prevents a fixed liquidity coefficient from implying a fixed stock. The sparse capital-return page is resolved without deletion. The immediate semantic review is recorded in v158_prebuild_semantic_review.json.

Phases93–95 make54 contextual repairs, including14 diagrams. Chapter14 now explains code names, capital normalization, measurement units and the distinction between joint equilibrium conditions and causal sequences. The zero-liquidity passage states that its logarithm is undefined and explains why formal zero-prefactor substitution would wrongly erase the channel. No mathematical expression or numerical finding changes. The prebuild semantic review is saved in v157_prebuild_semantic_review.json.

Phases82–83 repair38 confirmed opening and Part I defects. Source versions are
explained in a footnote; diagrams distinguish logically separate tests;
ownership language names the transaction correctly; comparisons use the same
purchase amount without assuming the same seller. The expanded (1.23)–(1.24)
derivation and the useful purchase, portfolio and payoff examples remain.
All24 changed v152 pages and both v153 pages2/5 received individual rendered
review. Page5 is a layout-only change that the text comparator does not detect.


The language revision now extends through the bibliography. Chapters 29–30
explain missing variant-specific inputs, mode-search limitations, stored
posterior draws and the different calculations required for tables, impulse
responses and historical decompositions. Phase 80 replaces compressed
research-record language with the calculation and its meaning. Phase 81
corrects misleading logical connections and grammar found while reading all
343 source-change hunks since v142. Sampler execution no longer appears to
follow from likelihood agreement, and local variation is no longer described
as movement away from the starting region.

Seven raster presentation copies replace unexplained internal titles. The
historical originals remain intact; every pixel outside the reviewed title
rectangles is unchanged. The reviewed_figure_edits.json manifest records
original and presentation hashes, rectangles, reasons and exact input changes.
The build freezes these image copies alongside its source.

## Verification and review scope

The v166 check passes against v114 for mathematics, citations, labels,
numerical tokens, reference numbering, source/build binding and figure inputs
subject only to the explicit reviewed presentation changes. There are 826 valid
internal links and 367 outline entries, no LaTeX warnings or overfull boxes,
and 24 underfull diagnostics. These are preservation and layout checks, not
proofs of scientific correctness or readability.

All 141 candidates from the v135 lexical screen have contextual dispositions:
59 retained, 65 repaired in preceding phases and 17 repaired in phase 79.
All 23 changed v149 pages, all 13 changed v150 pages and all 23 changed v151
pages were individually viewed at 110 dpi. Ordered earlier-version reading
reaches the bibliography, but the complete current-PDF read remains separate
and unfinished.

The 343-hunk semantic comparison is recorded in
v150_since_v142_semantic_review.json; the resulting six corrections are in
phase81_semantic_corrections.json. Historical reading and earlier semantic
records are preserved, rather than relabelled as a read of the current PDF.

Commands from the repository root:

~~~bash
python3 docs/AIpostdoc/finalBGS/release_2026_10_21/review_tools/build_candidate.py --tag recurrence_exec_v166
python3 docs/AIpostdoc/finalBGS/release_2026_10_21/revisions/language_2026_10_24/check_revision.py --version 166
~~~

The build's actual invocation, source hashes, environment, elapsed time and
output paths are in build_evidence/recurrence_exec_v166/manifest.json. No
statistical or economic model run occurred; seeds, GPU and economic-data
version are not applicable.

## Four distinct assessments

| Assessment | Result and remaining work |
| --- | --- |
| Reader comprehension | Specific explanations and definitions repaired; full-current-document and independent/human reading unfinished. |
| Mathematical integrity | Expressions and numbers preserved against v114; no new universal equation/source audit claimed. |
| Source fidelity | Saved-output, local-model, appendix-variant and statistical qualifications preserved in reviewed edits. |
| Rendering | Changed pages inspected; no observed clipping. 24 underfull diagnostics remain. |

## Remaining work

The v166 changed-page regression is complete, and its 607-page equal-text raster comparison found no body-raster differences. The user has approved release of this PDF with the following verification work still recorded as unfinished. This assessment distinguishes unfinished verification from a demonstrated mathematical defect; release authorization does not complete these checks.

| Remaining gap | Evidence and next work |
| --- | --- |
| Complete reading of the frozen candidate | The ordered reading records cover successive versions v151–v161; later passes inspect changed pages. Read all 636 v166 pages in order, including complete Parts and cumulative transitions. Historical reads and unchanged-page comparisons cannot substitute for this. |
| Whole-book coherence and reader judgment | The technical chapters retain dense calculation histories. Reassess their contribution to the economic argument, repeated schematic openings, terminology and useful recurrence. Obtain a fresh independent reading and the target reader's judgment; preserve examples and derivations when repairing confirmed problems. |
| Equation and source verification | The original universal per-equation exposition, source-location and substitution checks remain incomplete. The initialized diagnosis ledger has no completed unit or equation review rows. Preservation against v114 checks for damage; it cannot establish that inherited equations or interpretations are correct. Complete the substantive source checks and record their dependent equations. |
| Earlier content removals and source versions | The master program still lists full deletion reconciliation and comprehensive source-version/errata work as open. Compare substantive removed material with the protected earlier manuscripts and record restoration or a specific reason to omit it. Check relevant source versions before making a final correctness claim. |
| Reproducible current delivery | v166 has frozen inputs, a build manifest and a PDF. The protected standalone package and clean extraction test belong to v15. Produce a matching v166 source package and verify its rebuilt pages and navigation before calling it the current release package. |

The corrected complete economic model has not been executed by this editorial work. Exact BGS replication, reliable posterior convergence and structural validation of all lower-bound counterfactuals remain scientific limitations stated in the manuscript. They must remain clear in a release; resolving them would require separate scientific work. Twenty-four underfull layout diagnostics remain, with no clipping observed in the changed-page review.

The earlier October 25 Git checkpoint, `b0a74159`, includes the document sources, historical comparison inputs, figures, plan, review records and the v166 PDF. That instruction authorized a commit only; no model execution, push or publication was included in that checkpoint. The subsequent explicit final-release instruction now authorizes release, a new commit and push. The two unrelated scholarly-audit harness edits remain outside the release commit. No additional model computation or scientific validation follows from the release designation.
