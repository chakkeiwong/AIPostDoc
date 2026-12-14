# D272 Phase Result: Appendix Historical Decomposition Reconstruction

Date: 2026-07-01

## Verdict

`PASS_D272_BOUNDED_HISTORICAL_DECOMPOSITION_DIAGNOSTIC`

D272 reconstructs a bounded historical-decomposition object from the captured
author sampler and author extraction/decomposition route, and generates
candidate Appendix Figure F.4 and F.5 diagnostics. This is scientific progress
for the appendix-mechanism lane, but it is not exact printed Appendix F
identity and it does not close the remaining full-BGS scientific gates.

## What Closed

- `mod.extract(...)` passed a one-draw smoke test and a bounded 12-draw extraction.
- A reconstructed `rdict` was saved locally.
- `mod.nhd(...)` and `sort_nhd(...)` ran on the reconstructed object.
- Candidate historical-decomposition figures were generated:
  - `generated_figures/d272_F.4_candidate_positive.png`
  - `generated_figures/d272_F.5_candidate_negative.png`
- The committee-report monograph was patched to describe the bounded
  Appendix F reconstruction instead of treating F.4--F.5 as only source-blocked.

## What Remains Open

- exact Appendix F printed-figure identity;
- the Figure G.6 expected-duration / lower-bound object;
- exact OBC validation or accepted approximation standard;
- final full-BGS candidate-surface choice;
- matched final pydsge/Dynare code on the selected surface.

## Nonclaims

D272 does not claim:

- exact printed Appendix F identity;
- full independent published-paper replication;
- final BGS truth;
- exact lower-bound validation;
- matched pydsge/Dynare final code;
- that the paper is wrong.

## Evidence

- Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d272_appendix_historical_decomposition_reconstruction_2026_07_01/run/d272_appendix_historical_decomposition_reconstruction_result.json`
- Status TSV: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d272_appendix_historical_decomposition_reconstruction_2026_07_01/run/d272_historical_decomposition_status.tsv`
- Monograph PDF: `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`
- Monograph TeX: `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex`

## Next Justified Action

The next scientific frontier is the remaining exact-OBC / final-surface /
matched-code block, not another Appendix F rerun.
