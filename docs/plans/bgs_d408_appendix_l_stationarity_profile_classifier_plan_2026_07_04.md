# BGS D408 Appendix L Stationarity Profile Classifier Plan

Date: 2026-07-04 HKT

## Objective

Continue from D407. D407 improved the Appendix L candidate's posterior-kernel
value but did not improve the curvature blocker:

```text
repaired_lprob_gain = 168.20235103388586
d406_negative_curvature_count = 42
post_negative_curvature_count = 41
d406_nonfinite_or_nonsymmetric_count = 4
post_nonfinite_or_nonsymmetric_count = 5
```

D408 classifies the persistent stationarity/curvature blocker before any
proposal, covariance, sampler, or further repair frontier. The goal is to decide
whether the D407 candidate is still materially below a local peak along named
directions, whether the warning is a boundary/nonfinite issue, whether it is a
scale artifact, or whether a persistent hard blocker should be recorded.

## Evidence Contract

Question: What is the shape of the persistent post-D407 Appendix L
stationarity/curvature blocker?

Baseline/comparator:

- D407 repaired candidate and post-repair curvature table.
- D406 curvature status counts as the pre-repair comparator.

Primary criterion:

- D407 candidate reloads and evaluates finite;
- top problematic post-D407 dimensions are selected from the D407 curvature
  table, not by ad hoc choice;
- bounded one-dimensional full-scale and half-scale profiles are run;
- bounded pair profiles are run for the strongest profile directions;
- the classifier returns one of:

```text
candidate_repair_insufficiency
boundary_or_nonfinite_frontier
scale_artifact
ridge_or_profile_geometry
persistent_stationarity_blocker
mixed_geometry
```

Veto diagnostics:

- D407 artifacts missing;
- target dimensions are not derived from D407 curvature table;
- source YAML/data/model edits occur;
- evaluation cap is not enforced;
- optimizer, MCMC, posterior sampler, Hessian/covariance promotion,
  counterfactual, or shock extraction is invoked;
- the classifier is described as a posterior mode, covariance certificate,
  Table L.8 replication, Figure L.16--L.17 replication, exact author code,
  paper error, or final BGS completion.

Explanatory diagnostics: target profile dimensions, full/half profile gains,
profile shape labels, boundary clipping/nonfinite rates, pair-profile gains,
Appendix L `chi` classification, and next-frontier recommendation.

Nonclaims: D408 cannot establish posterior convergence, a true posterior mode,
positive-definite covariance, MCMC readiness, Table L.8 replication, Figure
L.16--L.17 replication, exact author code, paper error, or final BGS committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use D407 repaired candidate | D407 is the latest finite improved candidate | live center after targeted repair | may still be far from mode | profile gains quantify insufficiency | baseline |
| Top 10 bad D407 curvature dimensions | D407 bad-row table | keeps classifier bounded and targets material blockers | may miss weaker joint directions | preserve target table and nonclaim | diagnostic |
| 1D multipliers `[-2,-1,-0.5,0,0.5,1,2]` | D314 precedent | distinguishes outer-grid climbs from center peaks | grid can be too narrow/wide | half-scale rerun and clipping rates | reviewed |
| Pair profiles for top adjacent/coupled directions | D314 precedent | checks whether two-dimensional movement explains warning | may omit true joint direction | label as explanatory, not proof | diagnostic |
| Classifier priority: one-dimensional climb before ridge | D314 repair lesson | prevents pair gains from masking candidate insufficiency | may understate ridge structure | report pair gains separately | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D407 repaired candidate and D407 post-repair curvature table. |
| proxy promotion | PASS: classification selects next debugging frontier only; it cannot certify posterior/covariance. |
| missing stop conditions | PASS: fixed top-direction count, fixed grids, fixed cap, no optimizer/MCMC. |
| hidden assumptions | PASS: profile grids, target selection, and classifier priority are explicit. |
| stale context | PASS: D408 starts from the just-executed D407 result and stop audit. |
| artifact relevance | PASS: D408 directly answers why D407 did not clear curvature/proposal readiness. |

Audit verdict:

```text
D408_PLAN_AUDIT_PASS_APPENDIX_L_PROFILE_CLASSIFIER
```

## Work Order

1. Verify D407 repaired candidate and curvature table exist.
2. Select top post-D407 problematic dimensions from the curvature table.
3. Run bounded 1D full-scale and half-scale profiles.
4. Run bounded pair profiles for top/natural pairs.
5. Classify the persistent warning and write route matrix.
6. Write result, stop audit, phase result, and senior-PI readout.
7. Apply the no phase-final stop audit. If a safe D409 frontier is named,
   patch and continue rather than stopping.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- Next-subplan patch if D408 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  covariance promotion, counterfactuals, shock extraction, branch deletion, or
  destructive cleanup.
- Claims of certified posterior mode, Hessian, covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
