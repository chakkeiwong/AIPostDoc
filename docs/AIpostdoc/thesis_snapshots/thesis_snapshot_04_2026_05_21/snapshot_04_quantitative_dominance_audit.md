# Snapshot 04 Quantitative Dominance Audit

Date: 2026-05-21

## Compared Artifacts

- v1: `docs/FullRealLifeCaseStudy/10_final_latex/partial_thesis_candidate_v1.tex`
- Snapshot 03: `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_03_2026_05_20/thesis_snapshot_03.tex`
- Snapshot 04: `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_04_2026_05_21/thesis_snapshot_04.tex`

## Crude Quantitative Measures

| Measure | v1 | Snapshot 03 | Snapshot 04 | S04 - v1 | S04 - S03 |
| --- | ---: | ---: | ---: | ---: | ---: |
| PDF pages | 35 | 38 | 37 | +2 | -1 |
| TeX lines | 726 | 1337 | 1335 | +609 | -2 |
| Chapters | 15 | 17 | 17 | +2 | 0 |
| Sections | 36 | 52 | 58 | +22 | +6 |
| Display math block openings | 23 | 26 | 36 | +13 | +10 |
| Display math lines, opens/closes | 46 | 52 | 72 | +26 | +20 |
| Longtables | 9 | 21 | 15 | +6 | -6 |
| Formal proposition units | 5 | 6 | 8 | +3 | +2 |
| Broad proof/derivation markers | 21 | 46 | 58 | +37 | +12 |
| Status label occurrences | 17 | 37 | 38 | +21 | +1 |
| Targeted research-term hits | 33 | 82 | 123 | +90 | +41 |

## Interpretation

The quantitative signal is mixed.

Against v1, Snapshot 04 is visibly larger in mathematical surface area:

- +2 pages;
- +13 displayed math block openings;
- +3 formal proposition units;
- +37 broad proof/derivation markers.

Against Snapshot 03, however, Snapshot 04 is not a large quantitative expansion:

- -1 page;
- -2 TeX lines;
- same chapter count;
- +6 sections;
- +10 displayed math block openings;
- +2 formal proposition units;
- -6 longtables;
- only +1 status-label occurrence.

This supports the concern that Snapshot 04 is at best a modest reauthorship and
mathematical-surface improvement over Snapshot 03, not a large substantive
dominance result.

## New Derivations Or Mathematical Corrections

Crude manual classification:

| Item | In v1? | In Snapshot 03? | In Snapshot 04? | New in Snapshot 04? |
| --- | --- | --- | --- | --- |
| C.75 deposit-return sign from `X_t R^d_t = 1` | Partly/ranked, less explicit | Present as Stopguard300 integration | Present as explicit proposition | No, mostly reauthored |
| C.77 aggregate-minus-bank-held residual | No/weak | Present as Stopguard300 integration | Present as explicit negative result | No, mostly reauthored |
| C.56 portfolio FOC YAML mapping | Present as local route | Present | Present as explicit proposition | No |
| C.57 `h gamma` vs `h/gamma` non-equivalence | Present | Present | Present | No |
| OBC max/complementarity and product-zero rejection | Present | Present | Present | No |
| Real-side C.58/C.67/C.68 coefficient-world framing | Weak/present as proof debt | Present as Stopguard300 integration | Present as proof/blocker ladder | Mostly framing, not new derivation |
| State-space/TFP readiness boundary | Present | Present | Present as separate chapter | Mostly restored/reframed |

Estimated genuinely new mathematical corrections in Snapshot 04 relative to
Snapshot 03: `0`.

Estimated newly explicit derivation/proposition presentations in Snapshot 04
relative to Snapshot 03: `2` to `3`, depending on whether re-presenting C.75,
C.77, and C.56 as formal proposition environments is counted as new
presentation rather than new mathematics.

## Failure Diagnosis From Quantitative Audit

Snapshot 04 passed a qualitative Claude review because it is cleaner and more
authored than Snapshot 03. But on crude dominance metrics it does not show a
large increase in thesis substance over Snapshot 03.

The governance failure is that `substantial_thesis_chapter_improvement_review`
did not require a quantitative dominance panel before acceptance. In future,
Claude and Codex should be required to inspect this type of table before
accepting a thesis snapshot as progress.

## Proposed Future Gate

Future snapshots should include a `quantitative_substance_delta_gate` with:

- page delta;
- display-equation delta;
- formal proposition delta;
- derivation/proof delta;
- new mathematical correction count;
- new reader-facing theorem/negative-result count;
- chapter-by-chapter new-substance table.

If a snapshot has no new mathematical corrections, no new derivations, and only
small page/equation/proposition deltas against the previous snapshot, it should
be labeled:

`failed_substantive_thesis_dominance_or_only_marginal_reauthorship`

unless the review explains why a small quantitative delta still creates a large
reader-facing scholarly improvement.
