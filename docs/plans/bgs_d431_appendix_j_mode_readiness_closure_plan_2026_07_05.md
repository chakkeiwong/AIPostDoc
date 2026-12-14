# D431 Appendix J Mode-Readiness Closure Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_LANE_CONTINUATION`

## Phase Objective

Close or sharpen the Appendix J lane after D430. Appendix J is the remaining
Appendix I--L lane most suited for one bounded diagnostic because it has two
source-consistent pre-crisis endpoints and D351 late-stage candidates, but it
is still pre-sampler.

The D431 question is narrow:

```text
Do the D351 Appendix J candidates look locally mode-like enough to justify a
future bounded covariance/posterior route, or should Appendix J remain blocked
as constructible but not sampler-ready?
```

## Entry Conditions

- D430 classifies Appendix J as
  `same_object_route_constructible_next_pre_sampler`.
- D351 has two endpoint candidates:
  `appendix_j_strict_1983q1_2008q2` and
  `appendix_j_strict_1983q1_2008q3`.
- D351 explicitly did not certify posterior mode, covariance, MCMC, tables, or
  figures.
- Existing D309/D311 mechanics are available for pydsge setup and diagonal
  curvature checks.

## Required Artifacts

- D431 bounded curvature/mode-readiness script.
- D431 endpoint curvature table.
- D431 endpoint classification table.
- D431 Appendix J node card.
- D431 phase result and senior-PI readout.
- Committee-report patch and PDF rebuild only if the scientific status or
  reader-facing explanation changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Are the D351 Appendix J endpoints locally mode-like enough to nominate a future covariance/posterior route? |
| Baseline/comparator | D351 late-stage candidates and D311 diagonal-curvature feasibility contract. |
| Primary criterion | Candidate base likelihood replays finite; at least 95% diagonal finite curvature; at least 80% negative diagonal curvature; no large positive-curvature directions above the D431 threshold. |
| Veto diagnostics | Parameter-name mismatch; nonfinite base; replay residual not finite; positive-curvature directions dominate; endpoint ambiguity hidden; using baseline rather than Appendix J strict YAML/data. |
| Explanatory diagnostics | Worst positive curvature parameters, most negative parameters, endpoint rows, candidate lineage, D351 remaining cloud gains. |
| Not concluded | No Appendix J posterior mode, covariance, sampler, Table J.4--J.5, Figure J.11--J.12, paper-error claim, or final BGS replication. |
| Preserving artifact | D431 TSV/JSON result plus node card and phase result. |

## Skeptical Plan Audit

This plan is allowed because it does not run a blind sampler. It uses the same
D309/D311 setup and posterior-kernel evaluation pattern that earlier phases
accepted. It answers a specific D430 handoff question: whether D351 can move
from pre-sampler to a justified covariance/posterior frontier. The plan is not
allowed to promote Appendix J to same-object replication, because the required
same-endpoint posterior/output route is still absent.

Key risks:

- Proxy risk: diagonal curvature is not a full Hessian. Control: classify only
  as covariance-frontier nominated or blocked, never as posterior evidence.
- Endpoint risk: the published text/table endpoint ambiguity remains. Control:
  evaluate both 2008Q2 and 2008Q3.
- Runtime drift risk: use D309 strict Appendix J YAML/data definitions.
- Early-stop risk: both endpoints must be evaluated before the phase closes.

## Forbidden Claims/Actions

- No unbounded optimizer, posterior, or MCMC.
- No source YAML/data/model edits.
- No Appendix J same-object replication claim.
- No endpoint collapse unless both endpoints are evaluated and the source
  ambiguity is still stated.

## Exact Handoff Conditions

D431 closes when both endpoints have a classification:

- `covariance_frontier_nominated`;
- `curvature_partial_not_sampler_ready`;
- `nonmode_geometry_true_blocker_candidate`; or
- `runtime_blocked_with_exact_error`.

Only if the D431 evidence changes the committee-facing explanation should the
report be patched and rebuilt.

## Stop Conditions

Stop only after both endpoints are evaluated or a shared setup blocker prevents
both from running. If one endpoint fails and the other can still run, continue
to the other endpoint.

