# BGS D251 Paper-Shadow Recovery Profile Localizer Plan

Date: 2026-06-30

## Objective

Localize the D250 recovery/identification geometry that remains after D249
nonzero pydsge/Dynare parity and D250 scale-consistent truth repair. D250
showed that nearby lower shock-standard-deviation points, especially `sig_i`
and `sig_r`, beat scale-consistent truth by about `3.8` to `5.0` posterior
units on two D249 samples. D251 asks whether this is expected finite-sample
variance-estimation pressure, prior/log-transform geometry, or a model-surface
problem requiring repair before posterior/MCMC.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: baseline is the repaired D250 result on the D246 paper-shadow candidate. |
| overreacting to two seeds | PASS: D251 adds a bounded same-scale seed panel before interpreting the profile pattern. |
| blind optimizer branching | PASS: D251 runs fixed profiles for `sig_i`/`sig_r` and selected Dynare replays only; no unbounded optimization. |
| proxy metric | PASS: profile winners classify geometry but cannot certify publication-grade validation or posterior validity. |
| stale DGP bug | PASS: additional samples must use the corrected D249 shock-name-to-`sig_*` mapping. |
| measurement-covariance mismatch | PASS: fixed Dynare measurement covariance remains mandatory. |
| stop condition | PASS: stop on D250 not repaired, sample-generation failure, nonfinite fixed-R evaluation, selected-point parity failure, or clear classification. |

Audit verdict: proceed.

## Fixable Harness Repair Patch

D251's first runtime attempt localized a strong profile pattern, but the
selected Dynare replay gate was invalid because the imported D250 replay helper
still pointed at D250's `LOCAL`, `RUN`, and `LOGS` directories. As a result,
the parser ran from the wrong package-local directory and the D251 `.mod` files
were not found.

Repair: after importing D250, D251 must explicitly set `d250.LOCAL`,
`d250.RUN`, and `d250.LOGS` to the D251 package directories before calling
`d250.run_dynare_selected`. Only the repaired D251 replay result is
authoritative.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Is the D250 lower-`sig_i`/lower-`sig_r` profile winner pattern expected finite-sample shock-variance pressure, prior/log-transform geometry, or evidence of a deeper candidate-surface problem? |
| baseline/comparator | D250 repaired result: scale-consistent truth dominates full-sigma truth but profile winners beat scale truth by up to `5.01246`; selected-point parity passes. |
| primary diagnostic | Across D249 plus additional bounded same-scale samples, identify whether profile winners are consistently lower shock sigmas and whether gains are mostly likelihood-driven, prior-driven, or mixed. |
| veto diagnostics | D250 not repaired, all added samples fail, nonfinite pydsge fixed-R profile, selected-point Dynare parity residual above `1.0`, source YAML/data/model edit, posterior/MCMC. |
| explanatory diagnostics | realized shock draw standard deviations, profile curves for `sig_i`/`sig_r`, winner decomposition into likelihood/prior, selected Dynare replay for added-sample winners, classification table. |
| nonclaims | no publication-grade synthetic recovery, no posterior/MCMC validity, no final candidate decision, no exact OBC, no effect-size validation, no independent regeneration pipeline, no paper-error accusation, no committee-ready final report. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d251_paper_shadow_recovery_profile_localizer_2026_06_30/` |

## Closure Rule

D251 closes as one of:

- `D251_RECOVERY_PROFILE_LOCALIZED_AS_FINITE_SAMPLE_VARIANCE_PRESSURE`;
- `D251_RECOVERY_PROFILE_LOCALIZED_AS_PRIOR_GEOMETRY`;
- `D251_RECOVERY_PROFILE_LOCALIZED_AS_MODEL_SURFACE_BLOCKER`;
- `D251_RECOVERY_PROFILE_INCONCLUSIVE_NEEDS_LONGER_OR_MORE_SEEDS`;
- `D251_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D251_BLOCKED_SAMPLE_GENERATION`;
- `D251_BLOCKED_SELECTED_POINT_PARITY`;
- `D251_OVERCLAIM_VETO_FAILED`.
