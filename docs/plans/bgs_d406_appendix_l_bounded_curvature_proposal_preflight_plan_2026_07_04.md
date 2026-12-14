# BGS D406 Appendix L Bounded Curvature/Proposal Preflight Plan

Date: 2026-07-04 HKT

## Objective

Continue from D405 without treating the bounded candidate as overall BGS
completion. D405 produced an improved Appendix L candidate vector:

```text
base_lprob = -31145.325070330906
candidate_lprob = -13426.715052880134
candidate_lprob_gain = 17718.610017450774
```

D406 tests whether this candidate is locally mode-like enough, in a bounded
diagonal finite-difference sense, to justify a later reviewed covariance,
proposal, or posterior frontier. D406 does not produce a covariance matrix,
MCMC result, or replication result.

## Evidence Contract

Question: Around the D405 Appendix L candidate vector, are the pydsge
posterior-kernel evaluations finite under bounded symmetric finite differences,
and is local diagonal curvature negative enough to nominate a later
proposal/covariance plan?

Baseline/comparator:

- D405 candidate vector JSON/NPZ and recorded `candidate_lprob`.
- D405 trace and nonfinite proposal count.

Primary criterion:

- D405 candidate reloads and evaluates with finite posterior-kernel components;
- re-evaluated `lprob` matches the D405 record within `1e-5`;
- symmetric finite-difference evaluations are finite in at least 95 percent of
  dimensions;
- at least 80 percent of dimensions have negative diagonal curvature at the
  declared local step size;
- Appendix L parameters `ppremium` and `chi` are separately reported.

Veto diagnostics:

- D405 did not pass or candidate files are missing;
- candidate vector cannot be reloaded or parameter names mismatch;
- source YAML/data/model edits occur;
- optimizer, MCMC, posterior sampler, counterfactual, or shock extraction is
  invoked;
- diagonal curvature is described as a certified Hessian, covariance, posterior
  mode, Table L.8 replication, Figure L.16--L.17 replication, exact author code,
  paper error, or final BGS completion.

Explanatory diagnostics: finite curvature count, negative/positive/near-flat
counts, worst positive parameters, most negative parameters, flattest
parameters, Appendix L parameter slice, candidate lprob residual, and clipping
flags.

Nonclaims: D406 cannot establish a true posterior mode, Hessian matrix,
positive-definite covariance, MCMC readiness, posterior convergence, Table L.8
replication, Figure L.16--L.17 replication, exact author code, paper error, or
final BGS committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D405 candidate as center | D405 improved candidate artifact | needed before any curvature/proposal frontier | candidate may not be stationary | positive/flat curvature counts prevent promotion | diagnostic center |
| Diagonal finite differences only | D311 precedent | bounded, transparent preflight | misses off-diagonal ridges/indefiniteness | nonclaim forbids Hessian/covariance certificate | bounded diagnostic |
| Step scale 0.25 of local-step | D311 precedent | keeps checks local around candidate | too large or too small may misclassify | preserve per-dimension rows and step sizes | reviewed |
| 95% finite / 80% negative thresholds | D311 screen | simple feasibility threshold | could pass while full Hessian fails | only nominates a later plan | hypothesis screen |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the comparator is the D405 candidate vector and recorded lprob. |
| proxy promotion | PASS: diagonal curvature only nominates, never certifies, proposal/posterior work. |
| missing stop conditions | PASS: no optimizer/MCMC; exactly bounded symmetric finite differences. |
| hidden assumptions | PASS: center, diagonal-only scope, step scale, and thresholds are explicit. |
| stale context | PASS: D406 starts from the just-executed D405 candidate and stop audit. |
| artifact irrelevance | PASS: curvature/proposal feasibility is the next mechanical barrier after candidate construction. |

Audit verdict:

```text
D406_PLAN_AUDIT_PASS_APPENDIX_L_CURVATURE_PROPOSAL_PREFLIGHT
```

## Work Order

1. Verify D405 pass and candidate JSON/NPZ existence.
2. Reload the D405 candidate through the D404 setup/evaluation path.
3. Re-evaluate candidate components and compare to the D405 record.
4. Run symmetric diagonal finite-difference curvature checks.
5. Write summary, curvature table, Appendix L slice, stop audit, phase result,
   and senior-PI readout.
6. Apply the no phase-final stop audit. If a safe D407 frontier is named, patch
   and continue rather than stopping.

## Allowed

- Package-local scripts and artifacts.
- Bounded pydsge posterior-kernel evaluations.
- Next-subplan patch if D406 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  covariance promotion, counterfactuals, shock extraction, branch deletion, or
  destructive cleanup.
- Claims of certified posterior mode, Hessian, covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
