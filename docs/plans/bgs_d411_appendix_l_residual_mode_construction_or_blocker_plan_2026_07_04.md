# BGS D411 Appendix L Residual Mode Construction Or Blocker Plan

Date: 2026-07-04 HKT

## Objective

Continue from D410. D410 classified the post-D409 residual warning as
`residual_candidate_repair_insufficiency`, but the residuals are no longer
primarily Appendix-L-borrower parameters:

```text
ppremium: negative curvature
chi: negative curvature
residual climb/frontier rows: sig_l, alpha, rho_g, rho_w, pac, LEV, theta,
mean_term_spread, mean_spread
```

D411 runs one final bounded residual construction pass on the repairable
residual climb/interior directions and writes a blocker certificate if
proposal/covariance readiness still fails. This phase is designed to avoid
endless local repair loops.

## Evidence Contract

Question: Can the D410 residual candidate-repair-insufficiency be reduced to a
proposal-feasible candidate with one bounded residual construction pass, or
should the remaining issue be recorded as a stationarity/support-boundary
blocker?

Baseline/comparator:

- D409 candidate and D410 residual classifier.
- D409/D410 residual target classes.

Primary criterion:

- D409 candidate reloads and evaluates finite;
- target directions are derived from D410 target classes;
- one bounded residual construction pass terminates within fixed evaluation
  caps;
- full diagonal curvature is recomputed;
- a route decision is written:

```text
proposal_feasible_candidate
bounded_construction_improved_but_not_ready
persistent_stationarity_support_blocker
blocked_runtime_or_input_failure
```

Veto diagnostics:

- D409/D410 artifacts missing;
- target directions are not derived from D410 classifier output;
- source YAML/data/model edits occur;
- evaluation cap is not enforced;
- optimizer, MCMC, posterior sampler, Hessian/covariance promotion,
  counterfactual, or shock extraction is invoked;
- the result is described as posterior convergence, a true posterior mode,
  covariance readiness, Table L.8 replication, Figure L.16--L.17 replication,
  exact author code, paper error, or final BGS completion.

Explanatory diagnostics: accepted moves, lprob gain, post-D411 curvature
counts, remaining positive/nonfinite rows, Appendix L parameter status, and the
blocker/nonclaim text if readiness does not pass.

Nonclaims: D411 cannot establish posterior convergence, a true posterior mode,
positive-definite covariance, MCMC readiness, Table L.8 replication, Figure
L.16--L.17 replication, exact author code, paper error, or final BGS committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| One final bounded construction pass | D410 still has residual repair insufficiency | gives safe work a chance without endless loop | may stop before true mode | blocker certificate if not ready | reviewed |
| Target only repairable D410 classes | D410 target-class table | separates repairable climbs from boundary/support rows | may miss joint boundary repair | preserve boundary rows as nonclaims | reviewed |
| Multipliers `[1,2,4,8]` in the indicated direction | D410 residual profiles | acts on remaining climbs | can hit support/nonfinite walls | trace all rejected proposals | diagnostic |
| Stop after this phase if not ready | anti-fake-work and no phase-final stop guard | prevents infinite tiny phases | may leave project unfinished | write true blocker certificate and next human-readable path | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D409 candidate and D410 residual classifier. |
| proxy promotion | PASS: readiness requires curvature gates; lprob improvement alone is not promotion. |
| missing stop conditions | PASS: single pass, fixed target rules, fixed eval cap, no optimizer/MCMC. |
| hidden assumptions | PASS: target classes and stop rule are explicit. |
| artifact relevance | PASS: D411 either clears the residual blocker or writes the blocker certificate needed for report integration. |

Audit verdict:

```text
D411_PLAN_AUDIT_PASS_RESIDUAL_CONSTRUCTION_OR_BLOCKER
```

## Work Order

1. Verify D409 candidate and D410 classifier artifacts exist.
2. Select D410 repairable residual directions:
   `one_dimensional_climb_continues` and `interior_improvement`.
3. Reload the D409 candidate through the D404 setup/evaluation path.
4. Run one bounded construction pass.
5. Recompute full diagonal curvature and Appendix L slice.
6. If readiness passes, nominate D412 proposal/covariance preflight.
7. If readiness does not pass, write a stationarity/support-boundary blocker
   certificate and nominate report integration rather than another blind repair.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- Blocker certificate under the D411 package.
- Next-subplan patch if D411 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  covariance promotion, counterfactuals, shock extraction, branch deletion, or
  destructive cleanup.
- Claims of certified posterior mode, Hessian, covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
