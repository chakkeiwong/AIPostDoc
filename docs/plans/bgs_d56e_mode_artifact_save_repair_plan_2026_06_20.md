# BGS D56E Mode Artifact Save Repair Plan

Date: 2026-06-20

Master row: `0.859ET-E` partial diagnostic

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56e_mode_artifact_save_repair_2026_06_20/`

## Objective

Fix or classify the narrow D56D problem that diagnostic variants reached
optimizer final objective text but did not write a completed `_mode.mat` before
timeout.

This is not a posterior repair. This is a mode-artifact save diagnostic.

Revision after the first diagnostic: the direct `cova_compute=0` mode-save
variant also timed out with no completed mode file. The repair path is therefore
expanded to a reduced-surface diagnostic: project the existing D56-C mode and
Hessian onto the D56D `freeze_both` surface by removing `rho_g` and
`lamb_cbl`, then run one tiny bounded Dynare mechanics confirmation that only
tests whether Dynare can consume the projected `_mode.mat`.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a package-local D56D diagnostic surface write a completed Dynare `_mode.mat` if the expensive post-optimizer covariance recomputation is disabled? |
| baseline/comparator | Baseline is D56D `freeze_rho_g`, which reached final objective `1102.964293` but timed out with no mode file. Comparator is D56-C, which wrote a mode file with unusable `hh`. |
| primary criterion | PASS_NARROW if parser passes, bounded runtime exits 0, and `_mode.mat` exists with finite `xparam1` and parameter names. |
| covariance criterion | If the mode file contains `hh`, inspect finiteness/PD; if `hh` is absent because `cova_compute=0`, classify as mode-save fixed but covariance still unresolved. |
| veto diagnostics | Source edits, MCMC, shock extraction, counterfactuals, final BGS claim, treating no-covariance mode file as posterior-ready, parser failure, timeout/no mode file. |
| explanatory diagnostics | Runtime stdout/stderr, `_mode.mat` variable inventory, `xparam1` finiteness, parameter count, final objective text, and whether `hh` exists. |
| not concluded | no usable covariance, posterior validity, convergence, parameter estimate, pydsge-Dynare equivalence, final BGS model, shock extraction, counterfactual, or QE/CBL headline. |

## Revised Evidence Contract For Projected Reduced Mode

| field | contract |
| --- | --- |
| question | Can the D56-C real mode artifact be converted into a usable package-local reduced-surface `_mode.mat` after removing the two localized boundary contributors `rho_g` and `lamb_cbl`? |
| baseline/comparator | Baseline is D56-C 52-parameter `_mode.mat`, with finite `xparam1` but `hh` only `2500/2704` finite and no Cholesky-positive usable covariance. Comparator is D56D `freeze_both`, which timed out with no completed `_mode.mat`. |
| primary criterion | PASS_WITH_LIMITS if projected `_mode.mat` has 50 finite parameters, 50x50 fully finite `hh`, Cholesky-positive covariance/Hessian artifact, and a package-local Dynare `mode_compute=0`/tiny-MH mechanics confirmation exits 0. |
| veto diagnostics | Any source YAML/data/model edit, mismatch between removed parameters and D56-C localized boundary rows, nonfinite projected `hh`, failed Cholesky, parser failure, runtime timeout, unbounded posterior/MCMC, or treating the reduced mode as the full 52-parameter posterior mode. |
| explanatory diagnostics | Removed parameter names/values, projected `xparam1`/`hh` finite counts, Cholesky result, confirmation-chain finite counts, acceptance count, log posterior finiteness, Dynare stdout/stderr warnings. |
| not concluded | Full 52-parameter covariance repair, posterior validity, convergence, parameter estimates, marginal data density validity, pydsge-Dynare equivalence, dynamic `parafunc` recomputation, final BGS model, shock extraction, counterfactual, or QE/CBL headline. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong target | The target is only missing mode-file save after D56D timeout, not the D56-C covariance failure. |
| proxy promotion | A mode file without `hh` cannot support MH or posterior claims. |
| hidden assumption | Dynare saves `_mode.mat` immediately after optimizer and optional covariance computation; disabling `cova_compute` should skip the slow Hessian path. This comes from `dynare_estimation_1.m` inspection. |
| artifact mismatch | The artifact answers whether file emission can be fixed, not whether covariance is usable. |
| stop condition | Stop after one bounded `cova_compute=0` proof run; do not run MCMC. |

Verdict: execute one package-local parser/runtime diagnostic.

Revised verdict: after the direct mode-save diagnostic failed by timeout, execute
one package-local projected reduced-surface mode construction and one tiny
bounded mechanics confirmation. This revised path is acceptable because it tests
the localized boundary diagnosis directly and keeps all claims limited to the
50-parameter reduced surface.

Second revision after confirmation inspection: the `cova_compute=1` tiny
confirmation consumed the projected mode and produced finite 40-draw mechanics,
but Dynare wrote a separate `_mh_mode.mat` whose recomputed `hh` was not
Cholesky-positive. Run one no-covariance tiny confirmation (`mode_compute=0`,
`mh_replic=40`, `cova_compute=0`) to test whether the projected input `_mode.mat`
can be used without producing a misleading recomputed covariance artifact. The
usable artifact remains the projected input mode unless a Dynare-emitted
no-covariance mode file also passes finite/Cholesky checks.

## Allowed Work

- Create a package-local D56E variant from D56D `freeze_rho_g`.
- Change only model name, data file name, and `cova_compute=0`.
- Run bounded parser and bounded Dynare `mh_replic=0` mode diagnostic.
- Inspect mode file variables.

## Forbidden Work

- No source YAML/data/model edits.
- No MCMC, shock extraction, counterfactual, or branch truth claim.
- No posterior readiness claim from a no-covariance mode file.

## Stop Conditions

```text
D56E_MODE_SAVE_FIXED_COVARIANCE_UNRESOLVED
D56E_MODE_SAVE_STILL_BLOCKED
D56E_MODE_SAVE_WITH_USABLE_COVARIANCE_UNEXPECTED_PASS
D56E_REDUCED_SURFACE_MODE_ARTIFACT_FIXED_WITH_LIMITS
FULL_52_PARAMETER_MODE_COVARIANCE_STILL_BLOCKED
```
