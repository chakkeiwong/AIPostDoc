# BGS D415 Appendix L Boundary/Plateau Classifier Plan

Date: 2026-07-04 HKT

## Objective

Continue after D414. D414 improved the Appendix L candidate again
(`lprob -11005.59 -> -10956.81`) but still failed proposal readiness:

```text
best_scale = 0.025
finite_rate = 1.0
improving_rate = 0.5
best_gain = 7.054465578949021
top offender = theta plus
```

D415 must not blindly repeat coordinate ascent. It classifies whether the
remaining uphill proposal directions, especially `theta plus`, are an interior
plateau still reachable by bounded local repair or a support/prior-boundary
problem that should block sampler work and be documented.

## Evidence Contract

Question: After D414, are the remaining Appendix L proposal-cloud failures
compatible with a nearby usable local plateau, or do they indicate persistent
boundary/monotone profile geometry?

Baseline/comparator:

- D414 repaired candidate.
- D414 smallest-scale proposal cloud.
- D412 proposal steps.

Primary criteria:

1. Profile the top D414 uphill directions over a bounded one-sided ladder.
2. Run at most one bounded coordinate-continuation pass if profiles show finite
   nearby improvement.
3. Retest scaled proposal clouds.

Route classification:

```text
nearby_plateau_proposal_pass
interior_continuation_still_progressing
boundary_monotone_geometry_blocker
implementation_or_artifact_blocker
```

Veto diagnostics:

- missing D414/D412 artifacts;
- source YAML/data/model edits;
- unbounded optimizer, MCMC, posterior sampler, shock extraction, or
  counterfactual is invoked;
- coordinate/profile repair is called a posterior mode;
- scaled proposal is called exact covariance;
- final BGS, Table L.8, Figure L.16--L.17, exact author-code, or paper-error
  claims are made.

Explanatory diagnostics: offender table, one-sided profile ladder, accepted
continuation trace, post-continuation cloud, route matrix, and stop audit.

Nonclaims: D415 cannot establish posterior convergence, posterior mode,
posterior covariance, Appendix L replication, exact author code, paper error,
or final BGS committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| profile before repair | D414 still uphill after two repair passes | distinguishes true progress from boundary chasing | profile too short misses plateau | bounded ladder plus nonclaim | reviewed |
| top offender cap | D414 cloud | focuses on material failures | may miss smaller dimensions | post-cloud retest over all selected proposal rows | diagnostic |
| no sampler until proposal pass | D412-D414 | avoids sampling from a moving center | may delay empirical work | explicit route gate | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D414 repaired candidate and D414 cloud. |
| proxy promotion | PASS: D415 can nominate sampler smoke only if proposal cloud passes; otherwise it classifies geometry. |
| missing stop conditions | PASS: bounded profile/coordinate diagnostics only. |
| hidden assumptions | PASS: profile ladder and continuation cap are explicit. |
| artifact relevance | PASS: directly tests the D414 reason sampler work remains blocked. |

Audit verdict:

```text
D415_PLAN_AUDIT_PASS_BOUNDARY_PLATEAU_CLASSIFIER
```

## Work Order

1. Verify D414 candidate/cloud and D412 proposal artifacts.
2. Reload D414 candidate through D404 setup/evaluation path.
3. Select top finite uphill rows from the smallest D414 cloud.
4. Run bounded one-sided profile ladders for the top offenders.
5. Run one bounded coordinate continuation only if finite improvement exists.
6. Retest scaled proposal clouds.
7. Write route matrix, stop audit, phase result, senior-PI readout, and node
   card.
8. If proposal passes, nominate D416 sampler smoke. If monotone boundary
   geometry remains, nominate source/boundary blocker integration. If progress
   remains but no plateau, nominate a finite continuation only with explicit
   boundary caveat.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic posterior-kernel evaluations.
- Candidate JSON/NPZ under the D415 package.
- Next-subplan patch if D415 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  counterfactuals, shock extraction, branch deletion, or destructive cleanup.
- Claims of certified posterior mode, posterior covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
