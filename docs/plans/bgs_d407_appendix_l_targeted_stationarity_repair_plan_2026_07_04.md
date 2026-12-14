# BGS D407 Appendix L Targeted Stationarity/Curvature Repair Plan

Date: 2026-07-04 HKT

## Objective

Continue from D406. D406 showed that the D405 Appendix L bounded candidate
reloads exactly, but is only a partial curvature/proposal candidate:

```text
finite_curvature_count = 52/56
negative_curvature_count = 42/56
positive_curvature_count = 10/56
nonfinite_or_nonsymmetric_count = 4/56
appendix_l_curvature = ppremium:negative; chi:positive
```

D407 runs a targeted bounded stationarity/candidate-improvement repair on the
D406 non-negative or nonfinite curvature rows. The goal is to reduce the D406
curvature blocker and produce a revised candidate if the posterior-kernel value
improves. This is not an optimizer, posterior sampler, or publication-grade
mode claim.

## Evidence Contract

Question: Starting from the D405 candidate, can a bounded focused search over
D406's problematic curvature dimensions improve the candidate and shrink the
curvature blocker without unbounded optimization or source edits?

Baseline/comparator:

- D405 candidate vector and recorded `candidate_lprob`.
- D406 curvature table and status counts.

Target dimensions:

- all D406 rows with `curvature_status != negative`;
- Appendix L parameter `chi` must remain visible because it has positive
  curvature in D406.

Primary criterion:

- D405 candidate reloads and evaluates finite;
- target dimensions are read from D406 rather than chosen ad hoc;
- bounded focused coordinate proposals terminate within fixed round/evaluation
  caps;
- any accepted revised candidate has finite `lprior`, `llike`, and `lprob`;
- post-repair full diagonal curvature is recomputed and compared to D406.

Improvement criterion:

```text
repair_improved if revised_lprob - d405_lprob > 1e-6
curvature_improved if post-repair negative_count rises or nonfinite_count falls
proposal_feasible if post-repair finite_rate >= 0.95 and negative_rate >= 0.80
```

Veto diagnostics:

- D405 or D406 artifacts missing;
- source YAML/data/model edits occur;
- target dimensions are not derived from D406 curvature table;
- fixed evaluation cap is not enforced;
- optimizer, MCMC, posterior sampler, Hessian/covariance promotion,
  counterfactual, or shock extraction is invoked;
- the result is described as a posterior mode, covariance certificate, Table
  L.8 replication, Figure L.16--L.17 replication, exact author code, paper
  error, or final BGS completion.

Explanatory diagnostics: targeted dimensions, proposal trace, accepted moves,
candidate lprob gain, Appendix L moves, post-repair curvature counts,
remaining positive/nonfinite dimensions, and comparison to D406.

Nonclaims: D407 cannot establish posterior convergence, a true posterior mode,
positive-definite covariance, MCMC readiness, Table L.8 replication, Figure
L.16--L.17 replication, exact author code, paper error, or final BGS committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D406 bad rows define target set | D406 curvature table | avoids blind broad search | may miss coupled directions outside target set | rerun full curvature after repair | reviewed |
| Small focused coordinate search | D405/D310 bounded search precedent | transparent repair before proposal work | may miss joint stationary point | save trace and label candidate only | diagnostic |
| Step scales `[0.5, 0.25, 0.1, 0.05]` of local step | D406 used 0.25 curvature step | explores smaller safer directions after nonfinite/positive rows | may still be too coarse/fine | keep all finite/nonfinite proposal rows | hypothesis |
| No optimizer/MCMC | authorization and phase boundary | prevents hidden promotion to posterior work | may stop short of mode | D408 can be a reviewed next frontier | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D405 candidate and D406 curvature table are the explicit comparators. |
| proxy promotion | PASS: lprob/curvature improvement can only nominate proposal readiness; it cannot certify mode/posterior. |
| missing stop conditions | PASS: fixed target set, fixed rounds, fixed evaluation cap, no optimizer/MCMC. |
| hidden assumptions | PASS: target choice, step scales, and thresholds are explicit. |
| stale context | PASS: D407 starts from the just-executed D406 result and bad-row table. |
| artifact irrelevance | PASS: D407 directly addresses D406's named blocker rows. |

Audit verdict:

```text
D407_PLAN_AUDIT_PASS_TARGETED_STATIONARITY_REPAIR
```

## Work Order

1. Verify D405 and D406 artifacts exist.
2. Read target dimensions from D406 where curvature is not negative.
3. Reload the D405 candidate through the D404 setup/evaluation path.
4. Run bounded focused coordinate repair over the target dimensions.
5. Save revised candidate JSON/NPZ when finite, plus full proposal trace.
6. Rerun full diagonal curvature checks on the revised candidate.
7. Write result, stop audit, phase result, and senior-PI readout.
8. Apply the no phase-final stop audit. If a safe D408 frontier is named,
   patch and continue rather than stopping.

## Allowed

- Package-local scripts and artifacts.
- Bounded pydsge posterior-kernel evaluations.
- Candidate vector files under the D407 package.
- Next-subplan patch if D407 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  covariance promotion, counterfactuals, shock extraction, branch deletion, or
  destructive cleanup.
- Claims of certified posterior mode, Hessian, covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
