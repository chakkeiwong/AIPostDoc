# BGS D314 Appendix I/J/K Stationarity Profile-Ridge Classifier Plan

Date: 2026-07-02

## Objective

Classify the persistent post-D313 Appendix I/J/K stationarity warnings before
any sampler or additional repair frontier. D313 produced large finite
candidate improvements for Appendix I, strict Appendix J, and Appendix K, but
the post-repair deterministic proposal clouds still have roughly half of local
points improving on the candidate centers. D314 asks whether those warnings
look like:

```text
one_dimensional_climb
ridge_or_profile_geometry
boundary_artifact
scale_artifact
candidate_repair_insufficiency
mixed_geometry
```

Endpoint:

```text
D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_PASS
D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_PARTIAL
D314_APPENDIX_I_J_K_PROFILE_RIDGE_CLASSIFIER_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | What is the shape of the persistent post-D313 local stationarity warning for the Appendix I/J/K warm starts? |
| baseline/comparator | D313 repaired candidate vectors and D313 post-repair cloud table, with D312 proposal scales as the declared local scale source. |
| primary criterion | For each seed, setup succeeds, the D313 repaired center is finite, bounded 1D profiles around the top post-D313 improving directions are finite enough to classify, and bounded 2D pair profiles classify whether the warning is mainly repeated local climb, ridge/profile geometry, boundary, scale, or unresolved candidate repair. |
| diagnostics that can veto | Missing D313 artifacts, parameter-name mismatch, nonfinite D313 center, source YAML/data/model edits, unbounded optimizer, MCMC/sampler launch, evaluation cap violation, or describing D314 as posterior/mode/covariance/table/figure evidence. |
| explanatory diagnostics | Top post-D313 improving parameters, 1D profile best gain and location, monotonicity/two-sided profile shape, boundary clipping rate, half-scale persistence, 2D pair synergy, total bounded evaluation count, and route classification. |
| not concluded | No posterior mode, no Hessian/covariance matrix, no MCMC, no sampler convergence, no Appendix table/figure/counterfactual replication, no exact OBC validation, no final full-BGS truth claim, and no paper-error claim. |
| artifact | D314 package with classifier script, 1D profile table, half-scale profile table, 2D pair table, seed summary, route matrix, result JSON, phase result, node card, senior-PI readout, and manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Use D313 repaired candidates as centers | D313 is the current best bounded warm-start layer | Directly diagnoses the live blocker | If D313 center is still far from a mode, classification may report candidate insufficiency rather than posterior geometry | Record center lprob and profile best gains | live warm-start baseline |
| Use top 8 post-D313 improving directions per seed | D313 warning table names the strongest remaining local directions | Keeps evaluation bounded while targeting the material warning | May miss weaker joint directions | Preserve top-direction coverage and nonclaim | bounded diagnostic default |
| 1D grid at multipliers -2,-1,-0.5,0,0.5,1,2 times D312 scale | D312/D313 local scale contract | Distinguishes one-sided climb, center peak, and two-sided ridge-like flatness without optimizing | Grid may be too narrow or too wide | Rerun half-scale grid and record clipping/scale artifact flags | diagnostic heuristic |
| Pair grid for top adjacent/coupled directions | D313 top warnings often appear in natural pairs such as root pairs and shock/process pairs | Tests whether two-dimensional movement gives gains not visible in 1D profiles | Pair list can omit the true ridge direction | Record pair-source rule and best pair synergy | bounded classifier default |
| No MCMC or optimizer | D312/D313 explicitly block sampler launch | Prevents proxy diagnostics from becoming posterior claims | May leave final code/report unresolved | D314 route matrix states next allowed frontier | hard stop condition |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D314 starts from D313 repaired candidates because those are the live warm starts that still trigger stationarity warnings. |
| proxy promotion | PASS: profile/ridge classification can only choose the next debugging frontier; it cannot certify a posterior mode or replication. |
| missing stop conditions | PASS: fixed top-direction count, fixed 1D/2D grids, hard evaluation caps, no optimizer, no MCMC. |
| unfair comparison | PASS: comparisons use the same D312/D313 proposal-scale layer and D313 center lprob. |
| hidden assumptions | PASS: scale, direction selection, pair selection, and classification thresholds are recorded as diagnostic heuristics. |
| artifact relevance | PASS: the artifacts answer why D313 warnings persist and whether the next action is more repair, ridge-aware mode work, or an accepted blocker. |

Audit verdict:

```text
D314_PLAN_AUDIT_PASS_BOUNDED_PROFILE_RIDGE_CLASSIFIER
```

## Post-Run Classifier-Semantics Audit

The first bounded run exposed a fixable classifier-semantics issue: when all
top one-dimensional profiles were still climbing at the outer grid point, the
script allowed two-dimensional pair gains to label the seed as
`ridge_or_profile_geometry`. That is too strong. A pair gain can be ridge
evidence only after ruling out the simpler interpretation that the candidate
center is still materially below a local peak along the individual directions.
If persistent one-dimensional climbs dominate and half-scale profiles still
improve, the correct pre-sampler classification is
`candidate_repair_insufficiency`, with any pair gains treated as explanatory
evidence about coupled movement rather than as a ridge certificate.

Repair decision:

```text
D314_CLASSIFIER_SEMANTICS_REPAIR_REQUIRED_AND_ALLOWED
```

The repaired classifier must prioritize persistent one-dimensional outer-grid
climbs over pair-profile labels, and must distinguish joint synergy from
plain two-dimensional climb.

## Execution Steps

1. Verify D313 result, repaired candidate JSON files, and post-repair cloud
   table exist.
2. Load the D309 pydsge setup/evaluation path and D313 repaired vectors.
3. For each seed, profile the top post-D313 improving directions with the
   declared bounded grids and record shape classifications.
4. Run half-scale profiles to distinguish persistent geometry from scale
   artifacts.
5. Run bounded 2D pair profiles for natural/top pairs.
6. Classify each seed and write result artifacts.
7. Patch D293/report only if D314 materially changes the Appendix I--L route.

## Allowed

- Package-local D314 scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- D293/report patch if material.

## Forbidden

- Source YAML/data/model edits.
- Random posterior sampling, MCMC, pydsge `pmdm`, `cmaes`, unbounded optimizer,
  counterfactuals, shock extraction, branch deletion, or source tree edits.
- Claims of certified posterior mode, Hessian, covariance, sampler convergence,
  appendix table, appendix figure, structural effect-size validation, final
  full-BGS replication, or paper error.
