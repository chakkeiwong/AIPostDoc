# BGS D252 Paper-Shadow Longer Synthetic Recovery Protocol Plan

Date: 2026-06-30

## Objective

Run the next bounded D246 synthetic validation rung after D251. D251 localized
the D250 lower-shock-sigma recovery gap as likelihood-driven finite-sample
shock-variance pressure on six 186-observation samples. D252 tests whether the
same profile pressure shrinks per observation on longer same-scale synthetic
samples.

This is a longer-sample deterministic recovery protocol, not posterior/MCMC
and not a final committee submission report.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: baseline is D251 repaired classification on D246 paper-shadow at scale `0.15`. |
| unbounded runtime | PASS: D252 uses a small seed/length ladder and fixed `sig_i`/`sig_r` profile grid only. |
| proxy metric | PASS: profile gain shrinkage can support finite-sample interpretation, not posterior validity or final truth. |
| stale DGP bug | PASS: D252 reuses the corrected D249 shock-name-to-`sig_*` mapping. |
| measurement-covariance mismatch | PASS: fixed Dynare measurement covariance remains mandatory for pydsge evaluation. |
| Dynare cost | PASS: Dynare replay is optional selected-point confirmation on a small subset only if pydsge profile evidence is finite. |
| stop condition | PASS: stop on D251 not localized, sample-generation failure, nonfinite pydsge evaluation, or selected replay parity failure if replay is attempted. |

Audit verdict: proceed.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Does the D251 lower-`sig_i`/lower-`sig_r` profile gain shrink per observation on longer D246 same-scale synthetic samples? |
| baseline/comparator | D251 mean positive gain about `5.079` log posterior units, about `0.0273` per observation on 186-observation samples. |
| primary diagnostic | Compare best lower-`sig_i`/`sig_r` profile gain per observation for `372` and `744` observation samples against the D251 186-observation baseline. |
| pass/narrow criterion | Longer-sample per-observation gains shrink materially relative to D251 while selected pydsge evaluations remain finite. |
| veto diagnostics | D251 not localized, all longer samples fail, nonfinite profile evaluations, optional selected Dynare residual above `1.0`, source YAML/data/model edit, posterior/MCMC. |
| explanatory diagnostics | sample manifest, profile grid, winner table, per-observation shrink ratios, optional selected Dynare replay. |
| nonclaims | no publication-grade synthetic recovery, no posterior/MCMC validity, no final candidate decision, no exact OBC, no effect-size validation, no independent regeneration pipeline, no paper-error accusation, no committee-ready final report. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d252_paper_shadow_longer_synthetic_recovery_protocol_2026_06_30/` |

## Closure Rule

D252 closes as one of:

- `D252_LONGER_SYNTHETIC_RECOVERY_PRESSURE_SHRINKS_PER_OBS`;
- `D252_LONGER_SYNTHETIC_RECOVERY_PRESSURE_PERSISTS`;
- `D252_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D252_BLOCKED_SAMPLE_GENERATION`;
- `D252_BLOCKED_PROFILE_EVALUATION`;
- `D252_BLOCKED_SELECTED_POINT_PARITY`;
- `D252_OVERCLAIM_VETO_FAILED`.
