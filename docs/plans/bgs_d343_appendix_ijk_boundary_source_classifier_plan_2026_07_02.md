# BGS D343 Appendix I/J/K Boundary-Source Classifier Plan

Date: 2026-07-02

## Objective

Classify why the Appendix I/J/K D341 candidates remain locally improvable.
D341 showed that a longer honest-budget deterministic continuation improves
all four centers substantially, yet final clouds still show large one-step
gains. D343 stops treating this as merely "more search" and asks whether the
remaining directions are concentrated in boundary-seeking parameters,
source/model-specification-sensitive parameters, duplicated root parameters,
or ordinary interior curvature.

Endpoint:

```text
D343_APPENDIX_IJK_BOUNDARY_SOURCE_CLASSIFIER_ACCEPTED
D343_APPENDIX_IJK_BOUNDARY_SOURCE_CLASSIFIER_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Do the D341 remaining local-improvement directions indicate ordinary incomplete mode search, prior-boundary pressure, duplicated-root degeneracy, or source/model-specification ambiguity that should block posterior work? |
| baseline/comparator | D341 final candidates and final cloud table, D309 setup/YAML/data path, source-side prior blocks in package-local Appendix I/J/K YAML copies. |
| primary criterion | For every top D341 improving direction, report parameter value, prior bound, distance-to-bound fraction, source-prior row, source/model role, cloud gain, and classification. Then classify each seed as ordinary-search, boundary-pressure, duplicated-root, source-ambiguous, or mixed. |
| diagnostics that can veto | Missing D341 artifacts, parameter-name mismatch, inability to recover prior bounds or YAML prior rows, nonfinite candidate recomputation, or any claim that this classifier certifies posterior modes or paper errors. |
| explanatory diagnostics | Top-direction tables, bound-distance summary, parameter-family counts, source-prior excerpts as short structured rows, seed-level classifier, and next justified action. |
| not concluded | No certified posterior mode, no covariance, no sampler convergence, no Appendix I/J/K table/figure replication, no final BGS replication, and no paper-error claim. |
| artifact | D343 package with classifier script, top-direction table, seed summary, route matrix, phase result, senior-PI readout, and manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Use D341 final cloud top directions | D341 is the current best honest-budget local diagnostic | Directly targets the still-live pre-sampler blocker | One-scale directions may miss joint curvature | Classify as diagnostic only | live comparator |
| Boundary pressure threshold at 10 percent of prior support | Standard local diagnostic threshold, conservative | Flags parameters near support edges without claiming boundary mode | Wide/artificial bounds can make fraction misleading | Also report raw value/lower/upper | heuristic |
| Duplicated-root family labels | D341 top directions repeatedly include rootb/rootk pairs | Detects degeneracy from paired root parameterization | Labels may be descriptive, not causal | Compare both members and gains | hypothesis classifier |
| Source-prior row extraction from local YAML | Package-local variant YAMLs are the actual evaluated objects | Keeps classification tied to executable object | YAML rows may already be repaired variants, not original paper text | Report local YAML path and nonclaim | source-code witness |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D343 starts from D341, the current honest-budget result, not earlier D310-D316 candidates. |
| proxy promotion | PASS: classification cannot certify a posterior mode or sampler readiness. |
| missing stop conditions | PASS: bounded file inspection and deterministic recomputation only; no optimizer/MCMC/runtime ladder. |
| hidden assumptions | PASS: classification thresholds and source rows are explicit and non-authoritative. |
| artifact relevance | PASS: D341's next action is exactly to inspect whether top directions imply source/model-boundary issues. |
| stale context | PASS: OBC D338-D340 is independent and unchanged; Appendix I/J/K remains the live selected frontier. |

Audit verdict:

```text
D343_PLAN_AUDIT_PASS_APPENDIX_IJK_BOUNDARY_SOURCE_CLASSIFIER
```

## Execution Steps

1. Verify D341 result, D341 final cloud table, D341 final candidates, and D309
   setup helper exist.
2. Load D341 final cloud top improving directions for each seed.
3. Load the package-local Appendix I/J/K YAMLs and parse estimation prior rows.
4. Reconstruct pydsge prior bounds for each seed via D309 setup.
5. Classify top directions by bound distance, family, duplicated-root status,
   source-prior availability, and recurring cross-seed pattern.
6. Write seed summary, top-direction table, route matrix, phase result, and
   senior-PI readout.

## Allowed

- Package-local classifier script and artifacts.
- Bounded pydsge setup only to read prior names/bounds and recompute finite
  candidate status.
- Source/YAML inspection.

## Forbidden

- Source YAML/data/model edits.
- Optimizers, MCMC, posterior sampling, covariance construction,
  counterfactuals, shock extraction, branch deletion, or broad refactors.
- Claims of certified posterior mode, Hessian, covariance, sampler
  convergence, Appendix I/J/K table/figure replication, final BGS replication,
  or paper error.
