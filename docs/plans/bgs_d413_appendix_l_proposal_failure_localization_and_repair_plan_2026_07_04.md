# BGS D413 Appendix L Proposal-Failure Localization And Repair Plan

Date: 2026-07-04 HKT

## Objective

Continue after D412 without treating the D412 proposal-preflight blocker as
overall BGS completion. D412 loaded the D411 candidate and built a regularized
SVD proposal, but the proposal cloud failed:

```text
proposal_finite_rate = 0.9285714285714286
proposal_improving_rate = 0.4358974358974359
proposal_best_gain = 34.20045658329764
nonfinite proposal rows = theta minus, theta plus, chi plus
largest improvers = sig_lk plus, rho_w plus, rho_u plus, rho_lk minus
```

D413 localizes the failure and runs a bounded source-scoped deterministic repair
before any sampler work. It may either produce a D414-nominated proposal-ready
candidate or a precise blocker certificate.

## Evidence Contract

Question: Is the D412 proposal failure caused by an overlarge/ill-conditioned
proposal around an otherwise usable candidate, or by the fact that the D411
candidate is still not locally mode-like in the selected subspace?

Baseline/comparator:

- D411 candidate and D412 regularized proposal cloud.
- D412 selected Hessian/eigen diagnostics.

Primary criterion:

- Reload D411 candidate and D412 cloud artifacts;
- identify nonfinite and uphill proposal directions;
- run a bounded deterministic coordinate-repair pass only on D412-supported
  failure directions;
- recompute full diagonal curvature and a scaled proposal cloud;
- pass only if:

```text
candidate finite = true
diag_finite_rate >= 0.95
scaled_proposal_finite_rate >= 0.95
scaled_proposal_improving_rate < 0.25
scaled_proposal_best_gain < 1.0
theta and chi nonfinite rows are either repaired or explicitly excluded with a
  source/boundary reason
```

Veto diagnostics:

- missing D412 artifacts;
- source YAML/data/model edits;
- unbounded optimizer, MCMC, posterior sampler, shock extraction, or
  counterfactual is invoked;
- coordinate repair is described as a posterior mode;
- regularized or scaled proposal is described as exact covariance;
- final BGS, Table L.8, Figure L.16--L.17, exact author-code, or paper-error
  claims are made.

Explanatory diagnostics: D412 failure table, accepted/rejected repair trace,
post-repair curvature, post-repair scaled cloud, nonfinite-row analysis,
eigen/scale comments, and route matrix.

Nonclaims: D413 cannot establish posterior convergence, posterior mode,
posterior covariance, Appendix L replication, exact author code, paper error,
or final BGS committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D412 cloud offenders as repair target | D412 proposal cloud | focuses on observed failure instead of blind search | may chase local numeric artifacts | accepted/rejected trace plus post-repair cloud | reviewed |
| bounded coordinate repair | D411 precedent | deterministic small repair without optimizer/MCMC | may not find a true mode | nonclaim and route blocker if cloud still uphill | diagnostic |
| scaled proposal cloud after repair | D412 failure | tests if smaller safe proposal can nominate sampler smoke | shrinkage may hide non-mode gradient | improving-rate and best-gain veto | diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D411/D412 artifacts, not older D406/D405 candidate. |
| proxy promotion | PASS: D413 can nominate D414 only; it cannot certify posterior validity. |
| missing stop conditions | PASS: no optimizer/MCMC; bounded deterministic repair and cloud only. |
| hidden assumptions | PASS: repair target and scaled proposal are explicitly diagnostic. |
| artifact relevance | PASS: directly answers why D412 cannot yet move to sampler smoke. |

Audit verdict:

```text
D413_PLAN_AUDIT_PASS_APPENDIX_L_PROPOSAL_FAILURE_LOCALIZATION_REPAIR
```

## Work Order

1. Verify D412 artifacts exist.
2. Reload the D411 candidate through the D404 setup/evaluation path.
3. Parse D412 proposal cloud and eigen diagnostics.
4. Build a failure table for nonfinite and uphill proposal rows.
5. Run bounded coordinate repair over D412-supported uphill directions only.
6. Recompute diagonal curvature.
7. Run scaled proposal clouds on the repaired candidate.
8. Save candidate/proposal artifacts if produced.
9. Write route matrix, stop audit, phase result, senior-PI readout, and node
   card.
10. If pass/weak-pass, nominate D414 bounded sampler smoke. If still blocked,
    name the exact next source-backed proposal/mode repair frontier.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic posterior-kernel evaluations.
- Candidate/proposal JSON/NPZ under the D413 package.
- Next-subplan patch if D413 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  counterfactuals, shock extraction, branch deletion, or destructive cleanup.
- Claims of certified posterior mode, posterior covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
