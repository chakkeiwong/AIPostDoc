# BGS D253 Shock-Variance Likelihood Geometry Audit Plan

Date: 2026-06-30

## Objective

Audit the persistent D250-D252 lower-`sig_i`/lower-`sig_r` synthetic recovery
winners for the D246 paper-shadow candidate. D253 asks whether the profile
winners are explained by finite-sample realized shock variance and profile
likelihood geometry, or whether they remain a deeper validation bug that keeps
the independent synthetic-data or known-truth committee blocker open.

This is not posterior/MCMC, not a final candidate decision, and not a final
committee report.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: baseline is the D252 result on the D246 paper-shadow candidate, with D249-D251 as supporting evidence. |
| proxy metric | PASS: realized-shock/profile consistency can explain or localize the blocker; it cannot certify posterior validity or final truth. |
| hand-wavy variance story | PASS: D253 explicitly checks realized shock standard deviations and profile likelihood components instead of assuming variance pressure. |
| missing D246 likelihood object | PASS: D253 reads the actual D251/D252 profile grids and saved synthetic innovations. |
| unbounded runtime | PASS: D253 is a local file/TSV/NPZ audit with no new Dynare or pydsge runtime required. |
| stale sample scope | PASS: D253 includes D251 186-observation and D252 longer-sample rows where saved innovations and profile winners exist. |
| stop condition | PASS: stop if required D251/D252 artifacts are missing or if winner rows cannot be linked to saved innovations. |

Audit verdict: proceed.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Are the persistent lower-`sig_i`/lower-`sig_r` recovery winners explained by realized finite-sample shock variance and profile-likelihood components on the generated synthetic paths? |
| baseline/comparator | D252 verdict `D252_LONGER_SYNTHETIC_RECOVERY_PRESSURE_PERSISTS` and D251 six-sample localizer. |
| primary diagnostic | For each D251/D252 winner, compare winner parameter direction with realized innovation standard deviation relative to declared scaled sigma, then decompose winner gains into prior and likelihood components. |
| pass/narrow criterion | The audit may narrow the blocker if all or most winners are likelihood-driven and either match lower realized innovation variance or are explainable as latent/profile-likelihood interactions requiring posterior-equivalent validation rather than code-parity repair. |
| veto diagnostics | missing saved innovations, missing profile winners, unresolved shock-to-sigma mapping, nonfinite profile rows, or evidence that the pydsge/Dynare parity conclusion is being reused without a same-object check. |
| explanatory diagnostics | winner geometry table, realized shock summary, likelihood/prior decomposition, match/mismatch classification, committee-readable interpretation. |
| nonclaims | no posterior/MCMC validity, no publication-grade synthetic recovery, no final candidate decision, no exact OBC, no QE/CBL effect-size validation, no independent regeneration, no paper-error accusation, no committee-ready final report. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d253_shock_variance_likelihood_geometry_audit_2026_06_30/` |

## Closure Rule

D253 closes as one of:

- `D253_VARIANCE_GEOMETRY_NARROWS_SYNTHETIC_BLOCKER`;
- `D253_VARIANCE_GEOMETRY_MIXED_POSTERIOR_EQUIVALENT_GATE_REQUIRED`;
- `D253_VARIANCE_GEOMETRY_UNEXPLAINED_VALIDATION_BUG`;
- `D253_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D253_OVERCLAIM_VETO_FAILED`.
