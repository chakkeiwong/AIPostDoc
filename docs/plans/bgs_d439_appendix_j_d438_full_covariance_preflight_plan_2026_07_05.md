# D439 Appendix J D438 Full-Covariance Preflight Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_FULL_COVARIANCE_PREFLIGHT`

## Phase Objective

Test the next source-backed Appendix J node after D438. D438 produces locally
quiet package-local diagnostic centers for both strict Appendix J endpoints.
D439 asks whether those centers support a full 45-parameter local covariance
preflight, or whether Appendix J still remains blocked at the covariance
mechanics stage before any posterior/draw/output route can be attempted.

This phase is not MCMC, not posterior convergence, not table/figure
replication, and not Appendix J same-object replication.

## Entry Conditions

- D438 candidate vectors exist for both strict Appendix J endpoints.
- D438 final watched-direction clouds have best gains about `0.045` and
  `0.057`, below the declared quieting threshold.
- D437 selected-Hessian preflight was positive-definite but not full-surface.

## Required Artifacts

- D439 package-local script.
- Full 45-parameter Hessian/precision diagnostic for both endpoints.
- Full-SVD proposal cloud at any finite positive-definite precision.
- Endpoint summary, route matrix, node card, phase result, senior-PI readout,
  and artifact manifest.
- Committee report patch and PDF rebuild if Appendix J status changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Do the D438 locally quiet Appendix J centers support a full 45-parameter local covariance preflight? |
| Baseline/comparator | D438 endpoint candidates and D437 selected-Hessian/SVD preflight. |
| Primary criterion | A diagnostic covariance candidate requires finite replay, finite full Hessian, positive-definite full precision matrix, and bounded full-SVD proposal cloud with best gain below `0.25`. |
| Veto diagnostics | Nonfinite replay, nonfinite Hessian entries, non-positive precision eigenvalue, large full-cloud best gain, treating the diagnostic covariance as a same-object posterior/draw route. |
| Explanatory diagnostics | Full precision eigenvalues/condition, full proposal finite/improvement rates, top remaining directions. |
| Not concluded | No Appendix J posterior mode, no MCMC convergence, no Tables J.4--J.5, no Figures J.11--J.12, no paper-error claim, no overall BGS completion. |
| Preserving artifact | D439 TSV/JSON outputs and report patch/PDF if status changes. |

## Skeptical Plan Audit

Audit verdict:

```text
D439_PLAN_AUDIT_PASS_APPENDIX_J_FULL_COVARIANCE_PREFLIGHT
```

The plan follows the D438 quieting result and asks a narrow mechanics question.
It does not promote local covariance geometry to posterior convergence or
same-object replication. It preserves both Appendix J endpoints separately.

## Work Order

1. Load both D438 Appendix J candidate vectors.
2. Replay finite lprior/llike/lprob for each endpoint.
3. Compute a full 45-parameter finite-difference Hessian and local precision.
4. If the full precision is positive definite, run a bounded full-SVD proposal
   cloud.
5. Classify each endpoint as diagnostic covariance candidate, partial, or
   blocked.
6. Patch the committee report if status changes.

## Allowed

- Package-local scripts and bounded pydsge objective evaluations.
- Report patch/PDF rebuild if needed.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, posterior/MCMC, counterfactuals, or table/figure
  replication.
- Same-object Appendix J replication claims.

## Stop Conditions

Stop D439 after both endpoints have route rows or a shared setup blocker
prevents replay. Continue the Appendix I-L campaign only if a concrete safe
source-backed next node remains.
