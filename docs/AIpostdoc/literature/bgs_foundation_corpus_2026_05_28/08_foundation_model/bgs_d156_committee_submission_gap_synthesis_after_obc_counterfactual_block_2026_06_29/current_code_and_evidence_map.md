# D156 Current Code And Evidence Map

## Current Runnable pydsge Evidence

The current best pydsge runtime lane is B16 with source-faithful nonlinear
TEnKF/NPAS extraction:

- D150: default nonlinear TEnKF/NPAS extraction passes for rank 0.
- D151: ranks 0-3 pass source-faithful extraction and baseline corrected
  nonlinear simulation.
- D152: official cumulative counterfactual masks are mechanically runnable under
  package `mod.simulate`; arrays are finite.
- D153: official cumulative masks carry pydsge OBC flag code `1`; baseline rows
  are flag-free.
- D154: source-method audit rejects treating finite flagged paths as
  publication-grade counterfactual effect-size evidence.
- D155: forced closest-regime diagnostics show material path differences, so the
  approximation issue is not harmless.

Key code paths:

| role | path |
| --- | --- |
| D153 runner | `bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29/run/d153_b16_official_mask_obc_flag_localization.py` |
| D154 decision package | `bgs_d154_b16_obc_approximation_flag_source_method_defense_2026_06_29/` |
| D155 runner | `bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_2026_06_29/run/d155_b16_official_mask_exact_regime_approximation_diagnostic.py` |
| D151 accepted extracted paths | `bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29/run/output/d151_rank{0..3}_default_tenkf_npas_epsd.npz` |
| captured author counterfactual script | `03_code_and_replication_sources/projectlib_counterfactuals_raw.py` |
| captured author estimation script | `03_code_and_replication_sources/projectlib_estimation_current_pydsge_raw.py` |

## Current Defensible Claims

1. The B16 pydsge path can be run locally through source-faithful nonlinear
   extraction and author-style official cumulative counterfactual simulation for
   the tested ranks.
2. The author-style counterfactual code behavior is reproducible as finite
   pydsge arrays.
3. The official cumulative counterfactual effect sizes are not validated
   structural counterfactual evidence under the current checks, because pydsge
   reports no-exact-solution OBC flags and D155 shows material approximation
   sensitivity.

## Forbidden Claims

1. Final BGS counterfactual effects replicated.
2. Final BGS paper result is correct.
3. Final BGS paper result is wrong.
4. Committee-submission report is ready.
5. pydsge-Dynare final publication-grade match is complete.
