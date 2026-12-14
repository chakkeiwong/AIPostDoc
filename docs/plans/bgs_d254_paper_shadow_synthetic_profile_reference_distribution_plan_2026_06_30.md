# BGS D254 Paper-Shadow Synthetic Profile Reference Distribution Plan

Date: 2026-06-30

## Objective

Run a bounded known-truth reference-distribution profile gate for the D246
paper-shadow candidate after D253. D254 asks whether the lower-`sig_i`/lower-
`sig_r` profile gains seen in D251-D253 are ordinary under repeated synthetic
samples from the same declared DGP, or whether they remain anomalous enough to
keep independent known-truth validation blocked.

This is not posterior/MCMC, not final BGS, and not a final committee report.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: baseline is D253 mixed geometry on D246 paper-shadow, with D252 longer-sample evidence. |
| proxy metric | PASS: a reference distribution can support an accepted-equivalent validation standard, but cannot replace posterior validity or final truth. |
| blind runtime expansion | PASS: D254 uses a finite seed ladder and the existing `sig_i`/`sig_r` profile grid only. |
| measurement-covariance mismatch | PASS: reuse D248/D252 fixed Dynare measurement-covariance setup for all pydsge evaluations. |
| source/model edits | PASS: package-local copies only; no source YAML/data/model edits. |
| stop condition | PASS: stop on missing D253, repeated sample-generation failure, nonfinite profile evaluations, or evidence that the reference distribution cannot be compared to D251-D253. |

Audit verdict: proceed.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Are D251-D253 lower-shock-sigma profile gains typical under repeated D246 same-scale generated samples? |
| baseline/comparator | D251-D253 winner-gain distribution; especially D253 `9/9` lower-sigma likelihood-driven winners and D252 mean ratio `0.9406` versus D251 baseline. |
| primary diagnostic | Distribution of best lower-`sig_i`/`sig_r` profile gains per observation over additional generated samples, plus the fraction of lower-sigma likelihood-driven winners. |
| pass/narrow criterion | D251-D253 gains are inside the bounded reference distribution and lower-sigma likelihood-driven winners are common, supporting a posterior-equivalent or accepted-equivalent validation standard rather than a code-parity repair. |
| veto diagnostics | fewer than six accepted reference samples, nonfinite truth/profile evaluations, incompatible profile grid, or sample generation failures dominating the ladder. |
| explanatory diagnostics | reference sample manifest, profile grid, winner table, reference quantiles, D251-D253 position in reference distribution, nonclaim boundary. |
| nonclaims | no posterior/MCMC validity, no publication-grade recovery by itself, no final candidate decision, no exact OBC, no QE/CBL effect-size validation, no independent regeneration, no paper-error accusation, no committee-ready final report. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d254_paper_shadow_synthetic_profile_reference_distribution_2026_06_30/` |

## Closure Rule

D254 closes as one of:

- `D254_REFERENCE_DISTRIBUTION_SUPPORTS_ACCEPTED_EQUIVALENT_GATE`;
- `D254_REFERENCE_DISTRIBUTION_MIXED_SYNTHETIC_BLOCKER_OPEN`;
- `D254_REFERENCE_DISTRIBUTION_ANOMALOUS_VALIDATION_BLOCKER`;
- `D254_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D254_BLOCKED_SAMPLE_GENERATION`;
- `D254_BLOCKED_PROFILE_EVALUATION`;
- `D254_OVERCLAIM_VETO_FAILED`.
