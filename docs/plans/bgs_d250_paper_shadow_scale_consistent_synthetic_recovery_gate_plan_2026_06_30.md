# BGS D250 Paper-Shadow Scale-Consistent Synthetic Recovery Gate Plan

Date: 2026-06-30

## Objective

Test whether the D249 nonzero-shock synthetic paths for the D246 paper-shadow
candidate pass the next known-truth validation rung: scale-consistent recovery
or an honest recovery blocker. D249 proved that pydsge and Dynare evaluate the
same nonzero synthetic likelihood object. D250 asks whether the declared
data-generating vector is the right comparison point once shock standard
deviations are scaled consistently with the D249 synthetic amplitude.

This is a deterministic recovery/equivalent-validation gate. It is not MCMC,
not posterior evidence, and not a final committee report.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: D250 starts from D249 D246 paper-shadow synthetic paths, not older limited-B16 D173 paths. |
| stale DGP interpretation | PASS: D250 explicitly compares full-sigma truth with scale-consistent shock-sigma truth, following the D198 lesson. |
| proxy metric | PASS: deterministic local profiles can classify recovery geometry but cannot certify publication-grade posterior validity. |
| measurement-covariance mismatch | PASS: fixed Dynare measurement covariance from D246 remains mandatory. |
| blind optimizer branching | PASS: D250 runs bounded profiles and selected-point Dynare replay, not unbounded optimization or MCMC. |
| hidden assumption | PASS: fixed `lamb_cbl=0.149`, `NU_CBL=0`, and D249 scale `0.15` are candidate/DGP assumptions, not final BGS truth. |
| stop condition | PASS: stop on missing D249 pass, nonfinite scale-consistent truth, selected-point Dynare parity failure, or profile evidence that a nearby point materially beats scale-consistent truth. |

Audit verdict: proceed with bounded deterministic recovery diagnostics.

## Fixable Harness Repair Patch

D250's first runtime attempt exposed a repairable harness issue, not a
scientific verdict. The Dynare objective replay used the point-specific
`mode_file`, but the inherited D248 prior probe loaded the package default
`SYNTH_MODE`, which is the unscaled truth. This makes the implied likelihood
wrong for scale-consistent and profile-best points because the objective and
the subtracted prior density refer to different parameter vectors.

Repair: D250 must use its own selected-point Dynare replay helper whose prior
probe receives the same point-specific `mode_path` named in the `.mod` file.
After the repair, rerun the same D250 gate and interpret only the repaired
result.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | On D249 D246 synthetic data, does the scale-consistent declared truth dominate the full-sigma truth and nearby recovery alternatives, with selected points agreeing across pydsge and Dynare? |
| baseline/comparator | D249 nonzero parity pass and D198 scale-consistent truth repair pattern. |
| primary criterion | Scale-consistent truth finite for both D249 samples; selected-point pydsge/Dynare likelihood residual below `1.0`; no profile point in the active recovery family beats scale-consistent truth by more than `0.50` posterior units. |
| veto diagnostics | D249 not passed, missing synthetic arrays/CSVs, nonfinite pydsge point, Dynare replay/prior failure, likelihood residual above tolerance, source YAML/data/model edit, posterior/MCMC. |
| explanatory diagnostics | full-vs-scale truth gap, profile tables for shock sigmas and policy-recovery parameters, selected-point Dynare replay, profile winner table, hashes. |
| nonclaims | no publication-grade synthetic recovery, no posterior/MCMC validity, no final candidate decision, no exact OBC, no effect-size validation, no independent regeneration pipeline, no paper-error accusation, no committee-ready final report. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d250_paper_shadow_scale_consistent_synthetic_recovery_gate_2026_06_30/` |

## Closure Rule

D250 closes as one of:

- `D250_SCALE_CONSISTENT_TRUTH_DOMINATES_D249_RECOVERY_POINTS`;
- `D250_SCALE_CONSISTENT_RECOVERY_GAP_PERSISTS`;
- `D250_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D250_BLOCKED_D249_GATE_NOT_PASSED`;
- `D250_BLOCKED_NONFINITE_SCALE_TRUTH`;
- `D250_BLOCKED_DYNARE_SELECTED_POINT_PARITY`;
- `D250_OVERCLAIM_VETO_FAILED`.
