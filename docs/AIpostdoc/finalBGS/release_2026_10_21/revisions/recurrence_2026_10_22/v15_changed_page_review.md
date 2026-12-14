# Frozen v15 changed-page review

Date: 2026-10-23. Result: the historical-reference contradiction is repaired;
all mapped changed/reflowed pages have been inspected. This is a bounded
author-side regression, not independent or human whole-book acceptance.

Candidate: `recurrence_exec_v15`, 531 pages, PDF SHA256
`429c9fd09e83639dad51c05df90cd80304c1c369cf1463ab4511eb2e868a889f`.
Comparator: `recurrence_exec_v14`, 531 pages, PDF SHA256
`d7b5012b1ef3ddf78c66b4926e2c4535612f9fe038d77b2ee991928b5b8ac95d`.

## What the reader can now distinguish

The history used to describe a wrong evaluation reference as the generating
parameter, then retract that interpretation several paragraphs later. V15
identifies the applicable reference before interpreting the objective gaps.
The same distinction appears in Chapter 27's shorter account and the later
summary; their recurrence saves the reader from retrieving the entire history.

1. The initial shock-name lookup failed and substituted unit standard
   deviations before applying the nominal amplitude. The recorded reference
   therefore did not describe the shocks actually generated.
2. The first repair mapped shock names to the intended parameters. It generated
   shocks with standard deviation `0.15 × sigma`, while the evaluation reference
   still used `sigma`. Repairing the names did not repair the reference scales.
   Adding measurement noise aligned the observation equation but did not
   resolve that separate error.
3. The second repair matched the evaluation scales to generation. Comparisons
   at the corrected vector rule out the earlier particular discrepancy; they
   do not establish general recovery or make the generating parameter the
   necessary maximum of a finite-sample objective.

At each stage, pydsge and Dynare can agree at the same supplied data and
parameter inputs. That agreement checks the evaluated likelihoods. It neither
identifies the true generator nor validates an inference made using a wrong
reference. The retained short-chain and exploration diagnostics concern a
further question, and are not converted into evidence that the full corrected
BGS model has been estimated or validated.

## Actual rendered coverage

The root inspected individual page images at 120 dpi for physical **13–15,
439–444 and 451–470**: 29 pages, including every one of the 23 changed/reflowed
pages in [the frozen comparison](v14_v15_page_map.json). The changes are physical
14, 440–443 and 452–469. Body folios equal physical page minus 15. The images
are retained in `v15_changed_rendered/`. Pages were read in ordered batches of
at most six images; contact sheets did not substitute for individual pages.
The first two ranges were inspected before the session handoff; physical
451–470 completed the same review afterward. The range gaps are explicit and
must not be described as one continuous read of Chapters 27–29.

| Physical pages (printed pages) | Reader state, passage-specific judgment and exit | Rendering |
|---|---|---|
| 13–15 (contents xii–xiv) | The contents reflect the reflowed technical-history entries. Titles and their destinations remain legible; this checks navigation, not the substantive argument. | No clipped title, overlapping leader or folio was found. |
| 439–444 (424–429) | The shorter Chapter 27 history distinguishes the name repair from the scale repair. The reader can leave knowing why smaller gaps after the first repair still compare the wrong reference, and why the later scale correction changes that interpretation. | No clipping or collision was found. |
| 451–456 (436–441) | Entry: the stage table separates the initial generator, corrected names, matched scales and later candidate choices. The prose then identifies the wrong reference before the 36.97/36.00 and 79.08 comparisons. Pages 453–454 explain why matching likelihood differences survives the generator error. Page 455 describes `e_i` versus `sig_i` and names the still-unscaled reference immediately after the first repair. Page 456 separately aligns measurement noise and structural-shock scales. Exit: both structural-shock errors are understood, same-input parity survives, and a calibrated recovery exercise is still needed. | Displays, numerical lists and the stage table are legible. The six-page chronology is dense but no new clipping, collision, detached qualifier or unexplained replacement of the reference was found. |
| 457–462 (442–447) | Entry: both structural-shock errors are understood, same-input parity survives, and a calibrated recovery exercise is still needed. The 29-item historical list preserves the distinction between early invalid recovery interpretations and corrected low-amplitude checks. The following text states that 42 parameter/sample rows are correlated, the nominal intervals are 90%, and the generating parameter need not maximize the posterior. Split-chain disagreement and drift remain separate reasons for withholding posterior acceptance. Exit: finite execution and higher visited objectives are distinguished from calibrated recovery and adequate exploration. | The list spans three pages and remains a pacing limitation. No item is clipped; mathematical subscripts and the transition back to prose are legible. |
| 463–468 (448–453) | Entry: finite execution and higher visited objectives are distinguished from calibrated recovery and adequate exploration. The Dynare reporting-tail repair preserves the model and inputs. The old local-dominance screen is explicitly too strong as a general recovery rule. Later candidate choices retain their historical dates and scope. Section 28.6 reproduces author output; Section 28.7 tests local B16 masked paths, with subsequent active-liquidity tests distinguished. Exit: author-output reproduction survives while local regime failures limit those reconstructions' structural interpretation. | Equations, result triplets, headings and the regime schematic are visible without collision. The long blocks of provenance identifiers and numerical history remain demanding. |
| 469–470 (454–455) | Entry: author-output reproduction survives while local regime failures limit those reconstructions' structural interpretation. The 101-period alignment and 185-period failure remain attached to the active-liquidity candidate. The chapter ending does not transfer that verdict to the D140 author path. Chapter 29 then asks which published table or figure is reproduced. Exit: the reader has a reason to move from local numerical validity to the evidence for each published result. | Chapter 28 has a sparse ending. The Chapter 29 opening repeats the same four-box schematic at chapter and section level on one page; this inherited adjacent duplication is a residual composition issue, not newly reviewed as useful recurrence. |

## Preservation and carried evidence

[The source diff](v14_v15_source_delta.patch) changes only
`source/technical_evidence_archive.tex`. Its frozen v15 SHA256 is
`983ba7756491ea7b8e3b98b5b4c59c81b5e15c1027e17554df6070e1fe06f6b7`.
[The preservation check](v14_v15_source_delta.json) finds no added/removed
display body or numerical token and identical citation, label and reference
commands. The active source inputs match the frozen v15 manifest. These
diagnostics support preservation; the semantic finding is the reference
distinction described above, not an inference from token counts.

[The exact-carry check](v14_v15_exact_carry.json) compares all 508 mapped
body-text carries. All 508 also have identical full extracted text and full
page rasters at 72 dpi; all body crops `(0,60,612,730)` agree. There are no
unexpected body-raster differences. These equalities carry earlier evidence
only within its original scope. They are not new visual reading or an
independent review of v15.

In particular, the [v14 Chapter 18–19 review](chapters_18_19_v14_rendered_review.md)
carries to v15 physical 325–351 unchanged, including its sparse endings and
its mathematical-validation limit. The [v14 changed-page review](v14_changed_page_review.md)
remains evidence for its unchanged Chapter 14 and Chapter 30 passages. Its
Chapter 28 contradiction is superseded by this actual TeX/PDF repair.

## Four separate verdicts

| Aspect | Finding | Remaining limit |
|---|---|---|
| Reader comprehension | The three generator/reference stages are now locally reconstructable; purposeful summaries retain that distinction at later entry points. | The lengthy numbered history, administrative vocabulary and repeated diagrams still burden the technical record. A fresh continuous whole-book read and human response remain pending. |
| Mathematical integrity | The repair no longer assumes that truth maximizes a finite-sample objective or that a bounded search found an optimum. Displayed mathematics and reported numbers are preserved. | This is not a rederivation or source audit of all equations, or a new recovery experiment. |
| Source and historical fidelity | Earlier results retain their actual reference, software comparison and subsequent correction. No model, data or historical computation changes. | The universal equation/source audit and full successor/version/errata technical reading are still incomplete. |
| Typography | All 23 changed/reflowed pages plus six context pages were inspected individually. No clipping or collision was found. | Sparse endings and inherited repeated visual scaffolding remain. Build equivalence is documented separately and cannot establish readability. |

The bounded v15 follow-through passes. It does not close the original release
program, exhaustive old/new deletion dispositions, independent whole-book
acceptance or human release acceptance.
