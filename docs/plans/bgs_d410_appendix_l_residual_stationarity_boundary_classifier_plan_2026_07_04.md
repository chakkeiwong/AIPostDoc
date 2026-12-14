# BGS D410 Appendix L Residual Stationarity/Boundary Classifier Plan

Date: 2026-07-04 HKT

## Objective

Continue from D409. D409 materially improved the Appendix L candidate:

```text
constructed_lprob_gain = 1590.5582407808124
negative_curvature_count = 47/56
appendix_l_curvature = ppremium:negative; chi:negative
```

The remaining non-ready rows are narrower:

```text
positive curvature: sig_l, rho_g, rho_w, pac
nonfinite plus-side curvature: alpha, LEV, theta, mean_term_spread, mean_spread
```

D410 classifies these residual rows before any covariance/proposal/posterior
frontier. The goal is to decide whether another bounded construction pass is
justified, or whether the remaining issue is a boundary/support/stationarity
blocker that should be integrated as a nonclaim.

## Evidence Contract

Question: Around the D409 candidate, do the remaining non-negative/nonfinite
curvature rows look like repairable local climbs, boundary/support frontiers,
scale artifacts, or persistent stationarity blockers?

Baseline/comparator:

- D409 constructed candidate and D409 post-construction curvature table.
- D409 lprob and curvature counts.

Primary criterion:

- D409 candidate reloads and evaluates finite;
- target dimensions are derived only from D409 curvature rows with
  `curvature_status != negative`;
- bounded one-dimensional profiles are run over the target dimensions;
- each target is classified as one-dimensional climb, boundary/nonfinite
  frontier, center peak/flat, or mixed;
- a route recommendation is written before any posterior or proposal work.

Veto diagnostics:

- D409 artifacts missing;
- target dimensions are not derived from D409 curvature table;
- source YAML/data/model edits occur;
- evaluation cap is not enforced;
- optimizer, MCMC, posterior sampler, Hessian/covariance promotion,
  counterfactual, or shock extraction is invoked;
- the result is described as posterior convergence, a true posterior mode,
  covariance readiness, Table L.8 replication, Figure L.16--L.17 replication,
  exact author code, paper error, or final BGS completion.

Explanatory diagnostics: per-target full profile gains, best direction,
nonfinite side counts, whether profiles continue to the outer grid, and exact
remaining target classes.

Nonclaims: D410 cannot establish posterior convergence, a true posterior mode,
positive-definite covariance, MCMC readiness, Table L.8 replication, Figure
L.16--L.17 replication, exact author code, paper error, or final BGS committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use D409 residual bad rows | D409 post-construction curvature table | targets the actual remaining blocker | may miss joint directions outside bad rows | route is classifier-only | reviewed |
| Multipliers `[-8,-4,-2,-1,-0.5,0,0.5,1,2,4,8]` | D409 larger-step evidence | distinguishes boundary climbs from local curvature noise | may hit nonfinite support | preserve nonfinite rows and nonclaims | diagnostic |
| No new candidate construction | D410 is classifier frontier | avoids chasing another repair before classifying residuals | may defer a useful move | D411 can use classification if justified | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D409 candidate and D409 curvature residuals. |
| proxy promotion | PASS: classification only selects next work; it cannot certify mode/proposal/posterior. |
| missing stop conditions | PASS: fixed targets, fixed grid, fixed cap, no optimizer/MCMC. |
| hidden assumptions | PASS: target rule and grid are explicit. |
| artifact relevance | PASS: D410 directly answers whether the D409 residuals justify more construction or a blocker certificate. |

Audit verdict:

```text
D410_PLAN_AUDIT_PASS_RESIDUAL_STATIONARITY_BOUNDARY_CLASSIFIER
```

## Work Order

1. Verify D409 result, candidate, and curvature table exist.
2. Read residual target dimensions from D409 curvature rows where status is not
   negative.
3. Reload the D409 candidate through the D404 setup/evaluation path.
4. Run bounded one-dimensional profiles for residual targets.
5. Classify each residual target and the overall route.
6. Write result, stop audit, phase result, and senior-PI readout.
7. Apply the no phase-final stop audit. If a safe D411 frontier is named,
   patch and continue rather than stopping.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- Next-subplan patch if D410 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  covariance promotion, counterfactuals, shock extraction, branch deletion, or
  destructive cleanup.
- Claims of certified posterior mode, Hessian, covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
