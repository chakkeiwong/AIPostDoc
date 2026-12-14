# BGS D412 Appendix L Proposal/Covariance Preflight Plan

Date: 2026-07-04 HKT

## Objective

Continue from D411. D411 produced a proposal-feasible Appendix L candidate by
the predeclared diagonal-curvature screen:

```text
constructed_lprob = -11192.523839860285
finite_curvature_count = 56/56
negative_curvature_count = 52/56
nonfinite_or_nonsymmetric_count = 0
appendix_l_curvature = ppremium:negative; chi:negative
```

D412 tests whether a bounded proposal/covariance preflight artifact can be
constructed from the D411 candidate. This is a pre-sampler diagnostic. It does
not run MCMC or claim a posterior mode/covariance.

## Evidence Contract

Question: Does the D411 Appendix L candidate support a finite, bounded
proposal/covariance preflight artifact suitable for a later explicitly planned
sampler smoke test?

Baseline/comparator:

- D411 candidate and D411 curvature table.
- D362 Appendix K regularized SVD proposal-preflight precedent.

Primary criterion:

- D411 candidate reloads and evaluates finite;
- full diagonal curvature finite rate is at least 0.95;
- selected active-dimension Hessian/proposal construction is finite enough to
  create either a raw positive-definite covariance or a labeled regularized SVD
  proposal;
- deterministic proposal cloud passes:

```text
finite_rate >= 0.95
improving_rate < 0.25
best_gain < 1.0
```

Certificate classification:

```text
raw_pd_covariance_preflight_pass
regularized_svd_proposal_preflight_pass
curvature_or_proposal_blocker
```

Veto diagnostics:

- D411 candidate or curvature artifacts missing;
- source YAML/data/model edits occur;
- proposal cloud not run;
- optimizer, MCMC, posterior sampler, counterfactual, or shock extraction is
  invoked;
- regularized SVD proposal is described as an exact Hessian/posterior
  covariance;
- the result is described as posterior convergence, a true posterior mode,
  Table L.8 replication, Figure L.16--L.17 replication, exact author code,
  paper error, or final BGS completion.

Explanatory diagnostics: diagonal curvature table, selected Hessian/eigen
diagnostics, proposal cloud, selected-parameter list, regularization status,
remaining positive curvature rows, and Appendix L parameter status.

Nonclaims: D412 cannot establish posterior convergence, a true posterior mode,
posterior covariance, MCMC readiness beyond a later sampler-smoke nomination,
Table L.8 replication, Figure L.16--L.17 replication, exact author code, paper
error, or final BGS committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Selected active Hessian | D362 precedent and D411 residual rows | bounded first proposal preflight | omitted dimensions may break full sampler | diagonal full table plus selected nonclaim | diagnostic |
| Regularized SVD fallback | D362 precedent and user-suggested SVD handling | handles non-PD local precision without pretending exact covariance | may hide non-identification | route label weaker than raw covariance | reviewed |
| Deterministic proposal cloud | D362 precedent | checks proposal artifact before sampler | cloud is not posterior convergence | finite/improve/best-gain gates only nominate D413 | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D411 proposal-feasible candidate. |
| proxy promotion | PASS: proposal cloud can nominate sampler smoke only; it cannot certify posterior/covariance. |
| missing stop conditions | PASS: no optimizer/MCMC; deterministic proposal preflight only. |
| hidden assumptions | PASS: selected Hessian and SVD fallback are explicit. |
| artifact relevance | PASS: D412 is the required pre-sampler proposal/covariance artifact after D411. |

Audit verdict:

```text
D412_PLAN_AUDIT_PASS_APPENDIX_L_PROPOSAL_COVARIANCE_PREFLIGHT
```

## Work Order

1. Verify D411 candidate and curvature artifacts exist.
2. Reload candidate through D404 setup/evaluation path.
3. Recompute full diagonal curvature.
4. Build selected Hessian over active and residual dimensions.
5. Attempt raw covariance; if not PD, build labeled regularized SVD proposal.
6. Run deterministic proposal cloud.
7. Save proposal JSON/NPZ if a proposal artifact is produced.
8. Write result, route matrix, stop audit, phase result, and senior-PI readout.
9. If pass/weak-pass, nominate D413 bounded sampler smoke. If blocked, write
   exact proposal blocker.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- Proposal JSON/NPZ under the D412 package.
- Next-subplan patch if D412 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  counterfactuals, shock extraction, branch deletion, or destructive cleanup.
- Claims of certified posterior mode, Hessian, covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
