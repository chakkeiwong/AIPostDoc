# Round 3 First-Year PhD Gap Map

Date: 2026-06-15

Standard:
`FIRST_YEAR_PHD_PAPER_CLOSED_SELF_CONTAINMENT_STANDARD`

## Verdict On Current 74-Page Draft

The current PDF is a serious source-led derivation draft, but it is not yet
self-contained at the level of a detailed appendix or textbook chapter. A
first-year macro/finance PhD reader can follow the chapter structure, but still
hits several places where the text jumps from a primitive problem or source row
to a final log-linear equation without enough algebra.

## Missing Derivation Families

| priority | location | missing learner step | same-TeX repair target |
| --- | --- | --- | --- |
| 1 | SW investment and Tobin's `q` | Round 3 now shows the adjustment-cost derivative, lag/lead terms, Tobin's `q` Euler weights, and coefficient collection, but the source appendix extraction is noisy and should still be cross-checked against a cleaner textbook or rendered source. | Later polish against a clean SW/textbook source copy; not the next highest gap. |
| 2 | SW capital law / EQ8 bridge | Round 3 now derives the capital-law investment-shock normalization and explains why the EQ8 branch depends on the shock convention. | Later cross-check the normalization against predecessor code/source variants before model authoring. |
| 3 | SW utilization and rental rate | Round 3 now derives the utilization-cost curvature relation and limiting cases. | Later check whether BGS changes notation or scaling relative to SW. |
| 4 | BGS bank value / shadow-value rows | Repaired in this pass for the level sequence: C.27-C.38 now includes the Lagrangian, FOC derivation, C.33 reduced value, bank SDF definition, and Bellman coefficient matching. C.72-C.75 now includes product-rule derivation for the shadow-value rows and the SDF ambiguity. | Still needs an independent algebra audit and possibly a cleaner side-by-side equation table against BGS Appendix C.3/C.5. |
| 5 | BGS old-bank and new-bank net worth | Repaired in this pass for C.76-C.77: surviving-bank, new-bank, and aggregate net-worth rows are now separated, and return-spread/deposit/liquidity terms are derived from the balance sheet. | Still needs a line-by-line source/code comparison before any `.mod` or candidate-model claim. |
| 6 | OccBin/Boehl learner example | The method chapters have the matrix recursion, but a first-year reader would benefit from one scalar or two-period example showing a guessed binding spell and verification. | Add a scalar ZLB spell example after the OccBin recursion or Boehl spell section. |
| 7 | BGS Appendix C coverage beyond L64/L68/EQ8 | The branch-consequence section covers key known ambiguities, but many Appendix C rows remain copied or summarized rather than derived. | Add row-by-row derivation notes for the BGS policy rule, liquidity law, purchase identities, and fiscal/bond-price rows. |

## Round 3 Execution Choice

The first same-TeX patch targeted priorities 1-3. The follow-up same-TeX patch
after the PI source-comparison objection targeted priorities 4-5, because BGS
Appendix C gives a clear derivation sequence that the chapter had not copied
closely enough.

The next same-TeX patch should target priority 6: a scalar OccBin/Boehl worked
example. That is now the largest remaining learner-comprehension gap before
returning to Appendix C row coverage.

## Non-Claims

This gap map does not certify the current PDF, does not authorize runtime or
model debugging, and does not claim BGS branch truth. It only identifies the
next reader-facing TeX repairs needed for paper-closed learning.
