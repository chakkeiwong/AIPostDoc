# D264 Official RES Source-Integrity Audit Note

Date: 2026-06-30

## Official Source Witnesses

The committee report patch used the two PI-supplied official RES PDF files as
the controlling published-source witnesses.

| source | pages | sha256 |
| --- | ---: | --- |
| `docs/A Structural Investigation of Quantitative Easing RES Boehl(24).pdf` | 17 | `bb3f727858d9134064235753a783947756e32f7dbc65a7a177886cab5dc5fd29` |
| `docs/A Structural Investigation of Quantitative Easing RES Appendix Boehl(24).pdf` | 60 | `c02de9858a64ddc39d7499ed8a83bae28442941041894082f16bca44cabe4052` |

Extracted text copies are in `run/official_res_main_boehl24_text.txt` and
`run/official_res_appendix_boehl24_text.txt`.

## Appendix Anchors Rechecked

- The official appendix contains the Appendix C source sequence used by the
  monograph.
- The official appendix states that, except for direct household holding rows
  and the return-on-capital row, C.52-C.68 are the Smets-Wouters-style block.
- The official appendix prints C.52, C.53, C.54, C.55, C.56, C.57, C.58,
  C.59, C.60, C.61, C.62, C.63, C.64, C.65, C.66, C.67, and C.68 in the
  source order described in the monograph.
- The official appendix prints C.69-C.77 in the financial sector block.
- The official appendix states the deposit-pricing normalization before C.75
  and prints C.75 with a positive lagged deposit-return term. This supports
  the monograph's conservative branch language for C.75 rather than a blunt
  author-error accusation.
- The official appendix prints C.77 using bank-held asset bases `Kb` and
  `Bb` with `Qb Bb`; this supports the monograph's bank-held entrant-base
  reading and preserves total-asset variants only as comparator branches.
- The official appendix notes that central-bank liquidity has zero steady
  state and is therefore an absolute deviation in C.71. This supports the
  monograph's warning against treating that object as an ordinary log
  deviation.

## Runtime Timing Inputs

The report now records the following timing inputs as diagnostic runtime
evidence, not as a formal benchmark:

- D213 clean Dynare selected-point likelihood replay: 12 rows, median
  `0.8355`s, range `0.785`-`1.218`s, mean `0.8838`s.
- D139A Dynare prior probe: two rows, `0.131`s and `0.149`s, median `0.140`s.
- D199 pydsge/OBC official-mask quantity-regeneration rows: 20 rows, median
  `0.1769`s, range `0.1581`-`0.8725`s, mean `0.2176`s.
- D257 pydsge posterior smoke: 96 walkers, 96 steps, two processes,
  `720.78`s.
- D258 restricted-D246 posterior diagnostic: two seeds, 96 walkers, 384 steps
  per seed, two processes, total `4319.09`s; per-replicate elapsed times
  `2213.90`s and `2078.79`s.
- D261 official-mask timing-shift OBC probe: `41.50`s.
- D225 generated-data posterior ladder: `1083.61`s.
- D140 author-output counterfactual replay: `409.69`s.

## Conservative Claim Boundary

D264 does not add a new paper-error accusation. It adds a source-integrity
certificate and makes the report's existing ambiguity language more explicit.
Any future stronger accusation must cite the official published PDF anchor,
show the derivation in the monograph notation, rule out the relevant code/YAML
or notation alternative, and preserve nonclaims about exact-OBC validation and
full-BGS truth unless those gates separately pass.
