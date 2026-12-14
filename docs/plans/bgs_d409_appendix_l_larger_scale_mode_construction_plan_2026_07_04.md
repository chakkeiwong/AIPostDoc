# BGS D409 Appendix L Larger-Scale Bounded Mode-Construction Plan

Date: 2026-07-04 HKT

## Objective

Continue from D408. D408 classified the persistent Appendix L warning as
`candidate_repair_insufficiency`: the D407 candidate remains below better
posterior-kernel values along several one-dimensional profile directions,
especially:

```text
theta plus
chi plus
rho_lk plus
rho_z plus
rho_g plus
phi_y plus
```

D409 runs a bounded larger-scale, source-aware candidate-construction attempt
using the persistent profile directions. It is a deterministic warm-start
construction step only. It does not invoke an optimizer, MCMC, posterior
sampling, covariance construction, or Appendix L replication.

## Evidence Contract

Question: Can the D408 candidate-repair-insufficiency diagnosis be advanced by
a bounded larger-scale mode-construction pass along the persistent profile
directions, producing a finite candidate with improved posterior-kernel value
and improved stationarity/curvature diagnostics?

Baseline/comparator:

- D407 repaired candidate and D408 classifier result.
- D406/D407 curvature counts.

Primary criterion:

- D407 candidate reloads and evaluates finite;
- target directions are read from D408 profile classifier artifacts;
- bounded larger-scale proposals terminate within fixed round/evaluation caps;
- accepted revised candidate has finite `lprior`, `llike`, and `lprob`;
- full diagonal curvature is recomputed after candidate construction;
- result compares lprob, finite curvature, negative curvature, and nonfinite
  curvature counts to D407.

Improvement criterion:

```text
lprob_improved if d409_lprob - d407_lprob > 1e-6
curvature_improved if negative_count rises or nonfinite_count falls vs D407
proposal_feasible if finite_rate >= 0.95 and negative_rate >= 0.80
```

Veto diagnostics:

- D407/D408 artifacts missing;
- target directions are not derived from D408 profiles;
- source YAML/data/model edits occur;
- fixed evaluation cap is not enforced;
- optimizer, MCMC, posterior sampler, Hessian/covariance promotion,
  counterfactual, or shock extraction is invoked;
- the result is described as a posterior mode, covariance certificate, Table
  L.8 replication, Figure L.16--L.17 replication, exact author code, paper
  error, or final BGS completion.

Explanatory diagnostics: target directions, proposal trace, accepted moves,
candidate lprob gain, Appendix L `chi` movement, post-D409 curvature counts,
remaining positive/nonfinite rows, and next frontier.

Nonclaims: D409 cannot establish posterior convergence, a true posterior mode,
positive-definite covariance, MCMC readiness, Table L.8 replication, Figure
L.16--L.17 replication, exact author code, paper error, or final BGS committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use D408 persistent profile directions | D408 classifier | targets the diagnosed insufficiency rather than blind search | may miss coupled directions | rerun full curvature after construction | reviewed |
| Larger but bounded multipliers `[2, 4, 8]` times local step | D408 full profiles still climb at outer grid | tests whether the center is simply too early along the profile | may hit nonfinite/boundary areas | preserve all rejected/nonfinite rows | hypothesis |
| Directional only, no optimizer | phase boundary | transparent and reproducible | may remain far from true mode | classify remaining blocker honestly | reviewed |
| Hard evaluation cap `220` | stop-condition discipline | prevents accidental optimizer behavior | may stop before repair completes | hit_eval_cap recorded | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D407 repaired candidate and D408 classifier. |
| proxy promotion | PASS: improvement only creates a better candidate or blocker classification; no posterior/covariance claim. |
| missing stop conditions | PASS: fixed target directions, fixed multipliers, fixed cap, no optimizer/MCMC. |
| hidden assumptions | PASS: target source, multipliers, and phase boundary are explicit. |
| stale context | PASS: D409 starts from the just-executed D408 result and stop audit. |
| artifact relevance | PASS: D409 directly acts on the D408 candidate-repair-insufficiency finding. |

Audit verdict:

```text
D409_PLAN_AUDIT_PASS_LARGER_SCALE_MODE_CONSTRUCTION
```

## Work Order

1. Verify D407 repaired candidate and D408 profile classifier artifacts.
2. Read persistent profile directions from D408 summary/profile table.
3. Reload the D407 candidate through the D404 setup/evaluation path.
4. Run bounded larger-scale directional construction along D408 directions.
5. Save revised candidate and trace.
6. Rerun full diagonal curvature checks on the revised candidate.
7. Write result, stop audit, phase result, and senior-PI readout.
8. Apply the no phase-final stop audit. If a safe D410 frontier is named,
   patch and continue rather than stopping.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- Candidate vector files under the D409 package.
- Next-subplan patch if D409 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  covariance promotion, counterfactuals, shock extraction, branch deletion, or
  destructive cleanup.
- Claims of certified posterior mode, Hessian, covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
