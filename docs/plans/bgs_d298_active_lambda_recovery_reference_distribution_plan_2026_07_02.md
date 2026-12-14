# BGS D298 Active-Lambda Recovery Reference Distribution Plan

Date: 2026-07-02

## Objective

D297 showed that, on the two D296 active-lambda nonzero synthetic paths,
bounded lower-variance profile points beat the scale-consistent generating
vector. D298 asks whether this is a two-path finite-sample curiosity or a
repeatable local recovery/profile feature of the active-lambda selected
surface.

Endpoint:

```text
D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_NO_SYSTEMATIC_WINNER
D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_SYSTEMATIC_PROFILE_WINNERS
D298_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Across a bounded reference set of newly generated active-lambda paths, how often do local profile points beat the scale-consistent generating vector, and along which dimensions? |
| baseline/comparator | D296 same-surface synthetic parity pass and D297 two-path recovery/profile geometry-open result. |
| primary criterion | Generate up to 8 additional active-lambda nonzero paths at the D296 accepted scale \(0.15\). For each accepted path, compare scale-consistent truth with the same bounded one-dimensional profile grid. If more than half of accepted paths have a best profile gain above 0.5 log units, classify systematic profile winners. |
| veto diagnostics | D296 or D297 precondition missing, active-lambda setup not 46 parameters, fewer than 4 finite accepted generated paths, nonfinite scale-consistent truth, all profile rows nonfinite for any accepted path, or selected Dynare spot replay fails. |
| explanatory diagnostics | Per-path winner table, gain distribution, winner-frequency by dimension, boundary-winner frequency, selected Dynare replay residuals, and per-observation gains. |
| not concluded | No publication-grade known-truth recovery, no posterior convergence, no exact OBC validation, no structural QE/CBL effect-size validation, no final full-BGS validation, and no paper-error claim. |
| artifact | D298 result JSON, generated-path table, profile grid/winner/frequency TSVs, selected Dynare replay TSV, phase result, gap ledger update, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D296 active-lambda generated-data parity and D297 active-lambda recovery/profile result, not the older D246 surface. |
| proxy promotion | PASS: reference-distribution frequency is a blocker classifier only; it cannot certify publication-grade recovery. |
| unfair comparison | PASS: uses the same D297 profile grid and reports when winners sit on the grid boundary, which is evidence for further expansion rather than victory. |
| hidden object mismatch | PASS: selected truth/winner points receive lower-level Dynare spot replay as in D296/D297. |
| stale scale confusion | PASS: evaluates scale-consistent truth for synthetic shocks drawn at \(0.15\sigma\), not the full-sigma mode vector. |
| stop condition | PASS: close as no-systematic-winner, systematic-winner, or exact blocker; do not call D293 overall complete. |

Audit verdict:

```text
D298_PLAN_AUDIT_PASS_ACTIVE_LAMBDA_REFERENCE_DISTRIBUTION
```

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| 8 new seeds | bounded extension of D296/D297 | enough to distinguish two-path coincidence from repeated signal without turning into a long posterior run | too small for publication-grade inference | report as reference distribution only | baseline |
| shock scale \(0.15\) | D296 accepted nonzero scale | keeps comparability with D296/D297 | scale-specific geometry | nonclaim and next frontier across scales if needed | reviewed default |
| D297 profile grid | D297 localizer | comparable local geometry classifier | winner at boundary implies grid too narrow | boundary-winner frequency | reviewed default |
| 0.5 log-unit materiality | D297/D250 localizer convention | avoids overreading tiny numerical differences | not sufficient for publication-grade recovery | classification only, not final validation | convenience threshold |
| selected Dynare spot replay | D296/D297 lower-level accounting | checks object parity on truth and representative winners under bounded runtime | misses replay mismatch on unselected grid points | selected replay residual and nonclaim | reviewed default |

## Work Order

1. Reuse package-local active-lambda YAML/data/mode/mod inputs from D296.
2. Generate up to 8 additional nonzero paths at shock scale \(0.15\), accepting
   only finite unflagged paths.
3. Evaluate scale-consistent truth and the D297 profile grid in pydsge for each
   accepted path.
4. Summarize winner dimensions, gains, boundary-winner frequency, and
   per-observation gains.
5. Replay selected truth/winner points in Dynare with the D296/D297 lower-level
   objective route.
6. Write result artifacts and integrate only if the evidence changes the D293
   selected-surface validation boundary.

## Boundary

Allowed: package-local copies, bounded pydsge likelihood evaluations, bounded
Dynare selected-point replay, result tables, and report integration.

Forbidden: source YAML/data/model edits, unbounded posterior/MCMC, final
known-truth recovery claims, exact-OBC claims, structural effect-size claims,
or paper-error claims.
