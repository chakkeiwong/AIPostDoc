# D273 Phase Result: Appendix G.6 Expected-Duration Reconstruction

Date: 2026-07-01

## Verdict

`PASS_D273_BOUNDED_G6_EXPECTED_DURATION_DIAGNOSTIC`

D273 reconstructs a bounded candidate Appendix G.6 expected-ZLB-duration
object from the D272 reconstructed state/shock extraction and pydsge's OBC
`l,k` duration machinery. This narrows the previous missing-object blocker,
but it is not exact Appendix G.6 identity.

## What Closed

- A smoke probe confirmed that D272 `init` states can feed pydsge `k_map`.
- A bounded 12-draw state/replay diagnostic generated a candidate G.6-style
  duration series and selected-date cross-sectional distributions.
- The monograph now embeds the candidate G.6 diagnostic and removes stale text
  treating G.6 as plain source-blocked.

## Important Caveats

- Official Appendix G.6 says the means use 2,000 posterior simulations; D273
  uses 12 D272 reconstructed draws.
- D273 reports both direct state-duration and transition-duration timing
  conventions because no dedicated author G.6 plotting script was captured.
- Some state-duration cases hit pydsge's `k_max` boundary, so the diagnostic
  remains tied to the open lower-bound/OBC validation boundary.

## Evidence

- Script: `run/d273_appendix_g6_expected_duration_reconstruction.py`
- Result JSON: `run/d273_appendix_g6_expected_duration_reconstruction_result.json`
- Candidate figure: `generated_figures/d273_G.6_candidate_expected_zlb_durations.png`
- Arrays: `run/d273_g6_expected_duration_arrays.npz`
- Selected-date summary: `run/d273_g6_selected_date_distribution_summary.tsv`
- Monograph PDF: `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`

## Nonclaims

D273 does not claim exact Appendix G.6 reproduction, exact OBC validation,
final full-BGS surface selection, independent Dynare validation, or that the
published paper is wrong.

## Remaining Scientific Blockers

1. Exact OBC validation or accepted approximation standard for the official
   policy masks.
2. Final full-BGS candidate-surface choice.
3. Matched final pydsge/Dynare implementation for that selected surface.
4. Robustness/model-extension appendix objects: I--L remain largely open.
5. Publication-grade full-draw or coordinate-level identity for bounded figure
   diagnostics if the committee requires exact published-figure reproduction.
