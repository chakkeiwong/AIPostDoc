# Chapter Delta Report

Date: 2026-06-15

Baseline: `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex`

Derivative TeX: `thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex`

Derivative PDF: `thesis_snapshot_08_sw_occbin_boehl_bgs_delta.pdf`

## Reader-Facing Delta

| chapter | status |
| --- | --- |
| GK2013 study copy | Kept as the foundation chapter; visible process language was reduced in the derivative. |
| SW2007 backbone | Added source-led primitive problems, FOCs, log-linear equations, price/wage Phillips substitute-and-collect derivations, and SW-to-GK interface. |
| OccBin | Added two-regime system, backward path recursion, NK ZLB example, and matrix mapping. |
| Boehl OBC | Added generic max system, state-control form, spell solution, preprocessing, and failure cases. |
| Boehl-Strobel/BGS bridge | Added applied spell conditions, EnKF boundary, BGS bank/policy/QE/linearized block. |
| BGS delta | Added notation harmonization, delta equations, ambiguity branches, L64/L68/EQ8 branch-consequence equations, and candidate preservation tests. |

## Self-Containment Repairs

| round | reader-facing repair |
| --- | --- |
| Round 1 | Repaired SW habit Euler, initial SW price/wage Phillips scaffolding, Boehl spell recursion, BGS direct-holding FOC, and BGS bank-linearization notes. |
| Round 2 | Added explicit SW price collection, SW wage collection, BGS L64/L68/EQ8 branch equations, and finite branch-board consequences. |
| Round 2R | Replaced schematic wage closure with nominal-to-real wage-index derivation, made wage collection render with visible separators, and demoted L64-A from overclaimed support to non-certified planning-leading branch. |
| Round 3 partial | Began the first-year PhD paper-closed expansion by adding SW investment FOC collection, Tobin's `q` level Euler linearization, utilization-cost derivation, and capital-law/investment-shock normalization that explains the EQ8 branch. |
| Round 3 source-comparison repair | Added a source-derivation comparison matrix, then patched the BGS bank block from Appendix C.3/C.5: Lagrangian and C.29-C.31 FOCs, C.33 reduced banker value, C.34-C.38 Bellman coefficient verification, C.72-C.75 product-rule linearization, and C.76-C.77 net-worth decomposition. |

## Page-Scale Verdict

Compiled PDF page count: 74 pages.

Plan sanity floor: about 70 mathematical pages.

Verdict: `DERIVATION_PAGE_SCALE_SANITY_CHECK_LEAN_FLOOR_MET_BUT_FIRST_YEAR_PHD_STANDARD_NOT_YET_MET`

The PDF is now a serious source-led derivation draft above the lean lower bound. Under the upgraded
first-year PhD paper-closed standard, it still needs more derivation expansion, especially a scalar
OccBin/Boehl example, cleaner source/textbook cross-checks, and Appendix C row coverage beyond the
bank block, L64/L68/EQ8. It does not certify a final BGS model or executable readiness.
