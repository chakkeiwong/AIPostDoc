# BGS One-Volume Full Narrative Repair

Date: 2026-08-09

Status: `one_volume_candidate_pending_independent_human_reading`

## Candidate

- PDF: `docs/AIpostdoc/finalBGS/bgs_reader_journey_full_narrative_repair_2026_08_09.pdf`
- TeX wrapper: `docs/AIpostdoc/finalBGS/bgs_reader_journey_full_narrative_repair_2026_08_09.tex`
- PDF pages: 523
- PDF SHA-256: `2752c193f8cd486574d027b46e4dd59a4c50fae28eaa6ce74bc34383ca9bdb79`
- Build directory: `/tmp/bgs_reader_journey_full_narrative_repair_2026_08_09_r13`

## Protected Comparators

The original latest baseline remains untouched:

- `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07.pdf`
- 523 pages
- SHA-256: `d7476108aa741d65b0dfc17e9165f8fcff072a0f6df464848fd6c2fad573220b`

The failed architectural predecessor also remains untouched:

- `docs/AIpostdoc/finalBGS/bgs_reader_journey_linear_repair_2026_08_08.pdf`
- 517 pages
- SHA-256: `d2cb89bdfbafa781f774163d18dbbc080726217a456289c4efdbb0a6475354d8`

## Actual Reader-Facing Delta

This is a full-volume prose repair, not the earlier bridge-only change. After
namespace normalization, 19 of 48 TeX source files have substantive deltas:
581 added lines and 273 removed lines. Repairs add causal handoffs within the
live route, including:

- bank capacity -> market clearing -> yields;
- financial wedge -> resource constraint -> consumption;
- capital clock -> marginal cost/inflation;
- OccBin -> efficient OBC;
- GK/SW/OccBin/efficient-OBC source derivations;
- filtering -> rate roles -> lower-bound transmission -> Appendix C;
- BGS level rows -> linear rows -> shocks and endogenous QE;
- candidate branches -> coherence tests -> experiments -> evidence;
- mathematical issues -> runtime issues -> computational tests -> replay -> exact regime validation -> committee conclusion.

The document remains one volume. No companion or second technical route is
needed to follow a premise, equation, qualification, or conclusion.

## Preservation Checks

Source inventories match the protected baseline exactly:

| Inventory | Baseline | Candidate |
|---|---:|---:|
| `\\label` occurrences | 1,352 | 1,352 |
| `\\ref` occurrences | 12 | 12 |
| `\\eqref` occurrences | 403 | 403 |
| citation commands | 35 | 35 |
| `equation` environments | 1,020 | 1,020 |
| `align` environments | 282 | 282 |
| `\\includegraphics` occurrences | 84 | 84 |
| `\\BGSVisualPlacement` occurrences | 364 | 364 |

The audit initializer reports 1,357 displayed-equation nodes and 534 visible
TOC units in the current candidate. It accepts the structural inventory. Its
validator correctly remains incomplete because no author-side ledger can claim
continuous independent human reading.

An exact normalized source-tree comparison across all 48 shared TeX files also
finds identical multisets for 1,352 labels, 35 citations, 84 image paths, 436
visual IDs, and 1,337 displayed-equation bodies.

## Build And Render Evidence

The r13 build completed with `latexmk -pdf -interaction=nonstopmode
-halt-on-error`. No fatal LaTeX errors, undefined references/citations, or
multiply-defined labels appeared. Remaining diagnostics are five overfull-box,
16 underfull-box, and nine hyperref warnings; inspected pages showed no clipping.

Rendered windows were inspected across pages 1--18, 53--68, 88--123,
124--154, 155--178, 180--205, 213--228, 230--307, 308--346, 348--369, and
371--505, with additional readable-resolution checks at representative
Chapter 13--23 pages and page 523. The checks focused on section openings,
page breaks, equation readback, caption hierarchy, and whether each section
ending makes the next section necessary.

A visible-route navigation issue found during audit was repaired rather than
suppressed: chapter short titles now match active source headings, and Chapter
17 uses `\\chaptermark{Alternative BGS Specifications}` to prevent running-head
overflow while retaining the full title in the TOC and chapter opener.

## Non-Claims

- This is not independent human acceptance or evidence of pleasure in reading.
- Compilation, inventories, page count, and model self-review do not certify readability.
- Mathematical/source preservation does not independently rederive every BGS equation.
- The candidate does not claim exact full-path BGS replication or posterior convergence.

The next action is an independent reader's complete-volume verdict, with exact
page/section interruption points if the document still starts or stops.
