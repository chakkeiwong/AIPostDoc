# BGS D302 Actual-Data Active-Lambda Posterior Ridge Alignment Plan

Date: 2026-07-02

## Objective

D301 validated, with limits, that the active-lambda
\(\theta\)-shock-variance ridge transfers from the first half to the holdout
half of generated active-lambda samples. D302 asks whether the same ridge
directions are also visible on the actual-data active-lambda posterior surface
around the current bridged posterior anchors.

Endpoint:

```text
D302_ACTUAL_DATA_POSTERIOR_RIDGE_ALIGNED_WITH_SYNTHETIC
D302_ACTUAL_DATA_POSTERIOR_RIDGE_NOT_ALIGNED
D302_ACTUAL_DATA_POSTERIOR_RIDGE_ALIGNMENT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | On actual BGS data under the restricted active-lambda surface, does a bounded \(\theta,\sigma_i,\sigma_r\) grid improve posterior or likelihood around current posterior anchors in the same direction as the D299-D301 synthetic ridge? |
| baseline/comparator | Four active-lambda actual-data anchors: D279/D281 mode, the two D282 replicate best-log-probability points, and the D282 pooled coordinate median. Comparator for each anchor is the anchor itself. |
| primary criterion | Evaluate the D299 grid around each anchor on actual data. Classify aligned if at least 3 of 4 anchors have a finite grid winner with posterior gain above 0.5 log units, the winner activates both \(\theta\) and at least one of \(\sigma_i,\sigma_r\), and the mean winning direction lowers shock variance. |
| veto diagnostics | Missing D279-D282/D301 inputs, active-lambda setup not 46 parameters, no `lamb_cbl`, fewer than four anchors, nonfinite anchor posterior for any anchor, or all finite grid rows missing for any anchor. |
| explanatory diagnostics | Anchor table, bounded grid table, winner table, ridge-direction summary, comparison to D301 transfer winners, and prior/likelihood decomposition. |
| not concluded | No publication-grade posterior convergence, no final surface authority, no exact OBC validation, no structural QE/CBL effect-size validation, no final BGS truth, and no paper-error claim. |
| artifact | D302 result JSON, anchor/grid/winner/classification TSVs, phase result, gap ledger update, senior-PI readout, and node card. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| D279-D282 active-lambda anchors | Current active-lambda actual-data posterior mechanics and bridge packages | These are the current restricted surface anchors already bridged in D285 | Short D282 chains are not publication-grade posterior evidence | Label anchors as diagnostic, not converged draws | baseline |
| D299 ridge grid | Current synthetic ridge classifier | Tests whether the same implicated directions appear on actual data without widening search after seeing D301 | Grid may miss a rotated ridge or boundary outside the grid | Preserve nonclaim and direction summary | hypothesis test |
| 0.5 log-unit threshold | D297-D301 localizer threshold | Maintains continuity across selected-surface diagnostics | Not a Bayes-factor or convergence criterion | Report raw gains and likelihood/prior components | diagnostic threshold |
| Posterior and likelihood decomposition | pydsge active-lambda setup with fixed Dynare measurement covariance | Separates prior preference from data fit in the ridge direction | Measurement covariance choice may drive the surface | Record as restricted-surface evidence only | reviewed diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: evaluates around D279-D282 actual-data active-lambda anchors, not old D246 or limited-B16 surfaces. |
| proxy metric promoted | PASS: posterior grid alignment can guide the posterior blocker but cannot certify convergence or final BGS truth. |
| hidden sampler overclaim | PASS: D282 anchors are diagnostic anchors only; D302 does not claim they are converged posterior draws. |
| stale context | PASS: follows D301 and D293 after the gate matrix was refreshed through D301. |
| environment mismatch | PASS: reuses D281 active-lambda setup and package-local inputs. |
| command artifact mismatch | PASS: TSVs directly answer whether actual-data ridge geometry aligns with D301 synthetic geometry. |
| missing stop conditions | PASS: stop with aligned, not aligned, or blocked; do not call D293 overall complete. |

Audit verdict:

```text
D302_PLAN_AUDIT_PASS_ACTUAL_DATA_POSTERIOR_RIDGE_ALIGNMENT
```

## Work Order

1. Copy D279 active-lambda YAML/data/mode into the D302 package through the
   existing D281 setup path.
2. Load four actual-data anchors: D279/D281 mode, the best point from each D282
   replicate, and the D282 pooled coordinate median.
3. Evaluate anchor posterior, likelihood, and prior on the active-lambda actual
   data.
4. Evaluate the bounded D299 \(\theta,\sigma_i,\sigma_r\) grid around each
   anchor.
5. Classify whether actual-data posterior geometry aligns with D301 synthetic
   ridge geometry.
6. Update D293 and the monograph if the posterior/validation boundary changes.

## Boundary

Allowed: package-local copies, bounded pydsge likelihood/posterior grid
evaluation, result tables, report integration, and D293 gate-matrix update.

Forbidden: source YAML/data/model edits, unbounded posterior/MCMC, Dynare source
edits outside the package, final BGS truth claims, paper-error claims, exact-OBC
claims, or structural QE/CBL effect-size claims.
