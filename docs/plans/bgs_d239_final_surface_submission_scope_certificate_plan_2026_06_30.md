# BGS D239 Final Surface Submission Scope Certificate Plan

Date: 2026-06-30

## Objective

Certify the current submission scope after D235 and D238. The purpose is to
decide whether the current committee report can legitimately target a full
final-BGS submission or only a limited-surface-only reconstruction report.

## Entry Conditions

- D65/D66 report active `lamb_cbl` and finite-family boundaries.
- D120/D131 identify the five-object CBL contract and block ordinary active
  `lamb_cbl` restoration.
- D215/D219/D235 select limited B16 as the surface of record but not the final
  BGS model.
- D238 bounds the independent synthetic-data / known-truth blocker.

## Skeptical Plan Audit

- Wrong-target risk: a readable report could still imply full BGS submission
  while the evidence supports only limited B16. Mitigation: write an explicit
  submission-scope certificate.
- Proxy-risk: code existence or posterior interpretation could be mistaken for
  final-surface selection. Mitigation: separate surface of record from final
  model.
- Runtime-drift risk: active CBL could invite another blind debug branch.
  Mitigation: D239 is an evidence certificate; runtime requires a new
  boundary-aware prior/likelihood or model-change contract.
- Hidden-decision risk: no-CBL robustness changes the empirical target.
  Mitigation: classify it as robustness unless the PI explicitly changes the
  scientific target.

Audit verdict: proceed. Existing evidence is enough to certify submission
scope, but not enough to promote final BGS.

## Evidence Contract

- Question: what is the strongest defensible committee-submission target?
- Baseline: D65, D66, D120, D131, D215, D219, D235, and D238.
- Pass criterion: produce a clear submission-scope certificate with allowed
  claims, forbidden claims, and the next action required for each target.
- Veto diagnostics: any promotion of limited B16 to final BGS, any active-CBL
  runtime recommendation without five-object contract, or any claim that
  synthetic/OBC/effect-size blockers are closed.
- Nonclaims: no final BGS truth, no active-CBL repair, no full-54 model, no
  final committee readiness, and no paper-error claim.

## Closure Rule

D239 closes as either:

- `D239_LIMITED_SURFACE_ONLY_SUBMISSION_SCOPE_CERTIFIED`, or
- `D239_FINAL_BGS_SCOPE_READY`, or
- `D239_SCOPE_BLOCKED_NEEDS_PI_DECISION`.
