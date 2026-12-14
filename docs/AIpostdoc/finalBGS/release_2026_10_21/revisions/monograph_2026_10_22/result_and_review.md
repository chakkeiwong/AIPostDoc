# Monograph revision and review — 2026-10-22

The manuscript now supplies more of the argument between equations, repeats
the results needed at later transitions, and gives the successive chapters
distinct roles. Chapters 18–19 derive or specify the correction before
explaining its implementation and evidentiary consequences. This is a
substantive revision of the book, with a whole-book review against the three
requested policy files. It remains a candidate for human reading and release
acceptance; the outstanding equation and literature obligations are listed
below.

- [Revised full monograph](../../bgs_monograph_candidate_2026_10_22.pdf)
- [Matching manuscript source](../../bgs_monograph_source_2026_10_22_v7.tar.gz)
- [Delivery manifest](../../monograph_manifest_2026_10_22.json)
- [Policy review](policy_review.md)
- [Content-preservation dispositions](content_preservation.md)

## What changed for the reader

Locations below use physical PDF pages, followed by chapter numbers where
useful. The baseline is integrated_v16, the 554-page October 22 delivery.
The new monograph_v7 has 529 pages. It adds intermediate reasoning while
combining duplicate full lessons; neither page count nor shortening is
evidence of improved comprehension.

| Location in the new PDF | Reader-facing change |
|---|---|
| Introduction and Chapters 1–3, pp. 2–55 | The asset-purchase mechanism precedes the software/evidence taxonomy. Household valuation, production cost, the Calvo product rule and discounted tail, and the price-index differential are expanded. Bank balance-sheet shares and a scalar posterior update are derived. The opening's actual BGS result replaces a generic example at the transition to reconstruction. |
| Chapters 4–7, pp. 58–157 | Consol valuation, bank conditions, capital installation and the SW consumption/wage equations have more local reminders and substitutions. Reference dictionaries follow the derivations. Hats, growth conventions, units and gross/net-output distinctions appear beside their use. |
| Chapters 8–11, pp. 160–191 | The lower-bound explanation moves from an explicitly conditional scalar example to state/control matrices, rank, control normalization and the binding-branch recursion. The imposed terminal target is distinguished from an ordinary-regime equilibrium. |
| Chapters 12–16, pp. 194–315 | Ensemble centering and Gaussian conditioning are explained; toy conventions are distinguished from BGS. Chapter 14 follows each source-equation family continuously instead of restarting several full tours. Chapter 16 recalls those results to calculate joint dated effects on valuation, wealth and bank capacity before presenting reference tables. |
| Chapters 18–19, pp. 325–350 | The capital clock, discount-factor product, conditional Euler restriction, entrant assets, bond differential, liquidity units and observation maps are unpacked. The computational chapter explains likelihood, prior, Jacobian, covariance/Hessian and regime checks through local examples, with completed repairs distinguished from unexecuted economic changes. |
| Chapters 20–22, pp. 353–395 | Inference builds from scalar updating to vector conditioning, likelihood and prior, then coordinate transformations. Chapter 21 places each example beside its consequence instead of restarting the classification scheme. The conclusion returns to the purchase and the dated reported extrema. |
| Technical record and references, pp. 397–529 | Corrected synthetic comparisons precede the interpretation of invalid historical attempts. Nominal amplitudes, correlated interval counts and historical candidate choices are clarified. Figure 5 correctly varies consumption curvature, with the household Euler/hours mechanism recalled. |

## What was actually reviewed

The complete baseline was read in ordered, overlapping ranges: root 1–54,
foundations 49–191, central 186–372, tail 367–554. The complete revised v3
was then read as individual rendered pages in the ranges below. Later
corrections received focused source/math review and actual rendered checks.
Final-version content mapping carries only unchanged content; similarity
scores and page extraction are not counted as reading.

| Review | Actual rendered scope and record |
|---|---|
| Opening | Revised v3 pp. 1–54: `root_revised_review.md`. Forty-one later v4 pages, all eleven v4-to-v6 changed pages, 26 completion pages and the two final v7 changed pages: `root_final_regression.md`. |
| Foundations | Revised v3 pp. 50–198: `foundations_revised_review.md`; 79 final v4 changes and boundaries: `foundations_final_regression.md`. The v6 carry map identifies unchanged bodies in this region. |
| Central chapters | Revised v3 pp. 191–340: `central_revised_review.md`; 54 v4 pages: `central_final_regression.md`. Root inspected the final toy-bond and transition wording in v6. |
| Later chapters and technical record | Revised v3 pp. 335–531: `tail_revised_review.md`; 44 v4 pages: `tail_final_regression.md`. Root inspected final output notation, B16 tense, Figure 5 prose/caption and the Boehl heading in v6. |
| Added mathematics | `added_math_review.md`, `ch16_post_consolidation_review.md`, and `final_added_math_review.md`. The final scoped review checked eleven post-v3 additions and found one printed-reference defect, now repaired and verified in `root_final_regression.md`. |

The v4-to-v6 map has 518 identical page bodies and eleven changed/reflowed pages,
all read in the final PDF. The preceding v3-to-v4 map and regression reports
identify the earlier changes; the final coverage union includes all 190 v4
changed/reflowed pages. The last v6-to-v7 edit affects only pages 201–202,
both inspected individually; the other 527 pages match exactly in text and
full-page raster at 72 dpi. This is a full revised-book reading followed
by correction checks; it is not a claim that one reader continuously reread
every final-v7 page. Reviewers did not edit the manuscript. Root integrated
their findings and owns the remaining author judgments.

## Evidence kept separate

| Evidence class | Result | Limit |
|---|---|---|
| Manuscript engineering | Clean build; exact frozen/live source match; separate source-package rebuild; all 529 texts and 72-dpi page rasters, navigation and compiled dependencies match. | Build reproducibility does not establish correct economics or good teaching. |
| Mathematics and source preservation | Scoped new-algebra checks passed; the reference defect was repaired. All 61 removed equation labels have explicit single or grouped dispositions; citation and bibliography key sets match the baseline. Source/YAML/comparator distinctions were checked in the consolidated chapters. | The original universal per-equation/exact-source rubric is incomplete. Label accounting alone is not semantic preservation. |
| Teaching and coherence | Complete baseline and revised-book readings led to actual intermediate derivations, prerequisite reminders, reordered source lessons and a conclusion tied to the opening question. | Generic diagrams, some repeated verdicts and a long technical chronology remain. Human continuous-reading acceptance is pending. |
| Literature currency | Durable technical sources were used; the requested policies were read; fresh BGS metadata and 30 citing-work triage rows were captured with provenance. | Successor/competing technical reading and whole-corpus forward/version/errata coverage remain incomplete. Metadata silence proves no absence of errata. |

The content comparison is in `body_delta.patch`, `body_delta.json`,
`preservation_checks.json` and `content_preservation.md`. The original
812-unit / 1,462-equation baseline ledger has not been retrospectively marked
passed. Those rows require their own evidence if the exhaustive audit is
resumed.

## Verification and run record

This was a deterministic local CPU manuscript build and review. No economic
model, data, posterior or counterfactual was rerun. Seeds and data versions
for a new scientific experiment are not applicable; historical figures retain
their existing provenance. HEAD was
`f26063c22d56eeb128bb7552ab9dfa402d75b22a`. Unrelated dirty audit-tool and
test changes were preserved. The plan and skeptical audit are
`plan_and_review.md`; the master program remains
`docs/plans/bgs_document_release_master_program_2026_10_21.md`.

The final manuscript build exited 0 in 27.86 seconds. The independent
extracted-package build exited 0 in 27.82 seconds, using Python 3.11.15,
PyMuPDF 1.27.2.2 and pdfTeX / TeX Live 2026. It used 58 compiled project
inputs; the bundle retains 73 total manuscript inputs, including inactive
inherited TeX. There are no warnings or overfull boxes. Sixteen underfull
boxes remain; inspected affected pages showed no clipping. The rebuilt
PDF's byte hash differs from the frozen PDF, while every page's extracted
text, full-page raster at the recorded resolution and navigation match.

Commands actually used for packaging and independent verification:

```bash
python3 docs/AIpostdoc/finalBGS/release_2026_10_21/review_tools/package_source.py \
  --tag monograph_v7 \
  --staging /tmp/bgs_monograph_source_v7_2026_10_22 \
  --archive docs/AIpostdoc/finalBGS/release_2026_10_21/bgs_monograph_source_2026_10_22_v7.tar.gz
python3 docs/AIpostdoc/finalBGS/release_2026_10_21/review_tools/verify_source_package.py \
  --tag monograph_v7 \
  --archive docs/AIpostdoc/finalBGS/release_2026_10_21/bgs_monograph_source_2026_10_22_v7.tar.gz \
  --extract-to /tmp/bgs_monograph_verify_v7_2026_10_22
```

The complete commands, hashes and diagnostics are in
`../../build_evidence/monograph_v7/manifest.json` and
`../../build_evidence/monograph_v7_package_verification/verification.json`.
All earlier delivered PDFs, excerpts, source archives and manifests remain.

## Decision and remaining work

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
|---|---|---|---|---|---|
| Deliver this distinct monograph candidate and its matching source | Material body changes address observed reader interruptions, supported by ordered reading and focused correction review. | No outstanding concrete defect in the scoped final checks; exhaustive mathematics and human acceptance remain open. | Whether the full sequence feels cumulative and natural to a human reader, especially in the technical record. | Human continuous reading of this candidate, plus targeted repair of any new confusion; retain the exact-source/equation and literature obligations for final release. | Error-free text, blanket policy compliance, completed scientific replication, or final publication acceptance. |

The strongest alternative explanation for apparent improvement is that local
decompression has made individual passages clearer while familiar diagrams
and technical chronology still obstruct whole-book flow. The weakest part of
the evidence is human-reader judgment, not the TeX build. A reader who cannot
explain the next step without searching earlier chapters would overturn the
local-comprehension judgment at that passage and trigger a further same-page
repair. A source or algebra discrepancy would trigger mathematical correction
regardless of favorable readability comments. No new experiment ranking or
default-policy promotion is made by this document revision.
