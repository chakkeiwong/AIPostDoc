# D264 Phase Result: Official RES Source-Integrity And Runtime Report Patch

Date: 2026-06-30

Verdict: `D264_OFFICIAL_SOURCE_AND_RUNTIME_PATCH_COMPILED`

## What Changed

The D176 human derivation monograph was patched and recompiled:

`docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`

Reader-facing additions:

- Preface source-integrity note: the report now states that source-critical
  Appendix C claims were rechecked against the two PI-supplied official RES
  published PDFs, and that older YAML/code witnesses cannot by themselves
  justify an author-error accusation.
- Appendix C.52-C.68 guide: the report now states that the official appendix
  confirms the source order and SW-block status of the nonfinancial rows, so
  the monograph's comments are compression/notation checks rather than a block
  accusation.
- Runtime/software-stack section: the report now records the diagnostic timing
  evidence and states that pydsge is a Python numerical stack using
  NumPy/SciPy/Numba/emcee/pathos/grgrlib rather than PyTorch or TensorFlow.

## Official PDF Witnesses

The official source manifest is:

`run/d264_official_pdf_manifest.tsv`

It records:

- published RES main paper: 17 pages, SHA256
  `bb3f727858d9134064235753a783947756e32f7dbc65a7a177886cab5dc5fd29`;
- published RES online appendix: 60 pages, SHA256
  `c02de9858a64ddc39d7499ed8a83bae28442941041894082f16bca44cabe4052`.

Extracted official text witnesses are:

- `run/official_res_main_boehl24_text.txt`
- `run/official_res_appendix_boehl24_text.txt`

## Appendix Audit Finding

The official appendix supports the report's conservative treatment:

- C.52-C.68 exist in the official appendix and are introduced as the
  Smets-Wouters-style nonfinancial block, except for direct household holding
  rows and the return-on-capital row.
- C.75 is a branch-worthy sign/timing issue: the official appendix states a
  deposit-pricing normalization and then prints a positive lagged deposit
  return term.
- C.77 supports the bank-held entrant asset-base reading because it prints
  bank-held `Kb`, `Bb`, and `Qb Bb` terms.
- C.71 supports the liquidity absolute-deviation warning because the official
  appendix states that central-bank liquidity has zero steady state.

## Runtime Timing Added

The monograph now includes these timing statistics as diagnostic evidence, not
as an apples-to-apples benchmark:

- D213 clean Dynare selected-point replay: 12 rows; median `0.8355`s; range
  `0.785`-`1.218`s.
- D139A Dynare prior probe: `0.131`-`0.149`s.
- D199 pydsge/OBC quantity rows: 20 rows; median `0.1769`s; range
  `0.1581`-`0.8725`s.
- D257 pydsge posterior smoke: 96 walkers x 96 steps, `720.78`s.
- D258 restricted-D246 posterior diagnostic: two 96-walker x 384-step chains,
  total `4319.09`s.
- D261 official-mask timing-shift OBC probe: `41.50`s.
- D225 generated-data posterior ladder: `1083.61`s.
- D140 author-output counterfactual replay: `409.69`s.

## Checks

- `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex`
  passed.
- `pdftotext -layout bgs_human_derivation_monograph_d176.pdf bgs_human_derivation_monograph_d176_pdf_text.txt`
  passed.
- `pdfinfo` reports the refreshed D176 PDF has 230 pages and modification time
  `Tue Jun 30 17:36:54 2026 HKT`.
- Rendered text contains the C.75 source-integrity note and the new runtime
  section.

## Nonclaims

D264 does not claim:

- final BGS truth;
- publication-grade posterior convergence;
- exact-OBC validation of the official masks;
- that published counterfactuals are wrong;
- a formal pydsge-vs-Dynare speed benchmark.
