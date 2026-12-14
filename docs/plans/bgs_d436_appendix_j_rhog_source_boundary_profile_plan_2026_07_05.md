# D436 Appendix J Rho-G Source-Boundary Profile Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_RHOG_SOURCE_BOUNDARY_PROFILE`

## Phase Objective

D431 leaves Appendix J finite and mostly mode-like for both strict pre-crisis
endpoints, but each endpoint has exactly one positive-curvature direction:
`rho_g`, the persistence of the government-spending process. D436 asks whether
that direction can be closed as a nearby source-compatible mode, or whether
Appendix J should be certified as posterior/covariance blocked by a
source-boundary or profile-geometry problem.

This is not Appendix J posterior replication. It is a bounded diagnostic for
one named blocker.

## Entry Conditions

- D308 strict Appendix J prior-scope repair passes for both endpoints and
  removes the balance-sheet, CBL, and asset-purchase shock priors from
  estimation.
- D431 endpoint candidates replay finite:
  - `appendix_j_strict_1983q1_2008q2`: base lprob
    `-271.0328019977592`, `45/45` finite curvature directions, one positive
    direction at `rho_g`, worst positive curvature `51.46856391775136`.
  - `appendix_j_strict_1983q1_2008q3`: base lprob
    `-286.7477330841682`, `45/45` finite curvature directions, one positive
    direction at `rho_g`, worst positive curvature `112.65972168985152`.
- D431 final cloud summaries also show `rho_g:plus` improving at both
  endpoints, so the positive curvature is source-relevant and not a random
  inactive row.
- The strict Appendix J YAML rows keep `rho_g : 0.8` in parameters and
  `rho_g : [beta,0.5,0.20]` in priors.

## Required Artifacts

- D436 package-local script.
- D436 `rho_g` profile table for both endpoints.
- D436 local closure/cloud table around the best source-compatible profile
  point.
- D436 route matrix, node card, phase result, and senior-PI readout.
- Committee report patch and rebuild only if the Appendix J status changes or
  becomes clearer for a reader.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Does the D431 Appendix J `rho_g` positive-curvature blocker resolve within a bounded source-compatible profile, or does the objective keep pushing toward the high-persistence boundary? |
| Baseline/comparator | D431 endpoint candidates; D308 strict Appendix J YAML/data; source/prior rows `rho_g : 0.8` and `rho_g : [beta,0.5,0.20]`; both endpoint samples 1983Q1--2008Q2 and 1983Q1--2008Q3. |
| Primary criterion | If a profiled `rho_g` value inside the admissible/source-compatible range has no remaining `rho_g` uphill pressure and the final bounded cloud best gain is below `0.5`, nominate Appendix J for a covariance-frontier preflight. If the profile keeps rising toward the upper bound or remains locally uphill, certify Appendix J as profile/boundary blocked rather than sampler-ready. |
| Veto diagnostics | Nonfinite D431 replay; parameter-name mismatch; hidden endpoint collapse; unbounded optimizer; source YAML/data/model edits; MCMC/posterior/table/figure claims. |
| Explanatory diagnostics | lprior/llike/lprob by `rho_g`; gain versus D431 center; best inside-profile point; final local cloud gains; endpoint comparison. |
| Not concluded | No Appendix J posterior mode, covariance matrix, MCMC convergence, Tables J.4--J.5, Figures J.11--J.12, paper-error claim, or overall BGS completion. |
| Preserving artifact | D436 TSV/JSON result plus node card and phase result. |

## Skeptical Plan Audit

This plan is allowed because it follows a single source/code-backed blocker
from D431. It does not run a blind optimizer, it keeps both Appendix J
endpoints alive, and it treats `rho_g` profiling as a diagnostic rather than
as posterior replication.

Main risks and controls:

- Proxy risk: a one-dimensional profile is not a full posterior mode. Control:
  use it only to nominate or block a covariance-frontier preflight.
- Boundary risk: high persistence can look attractive because of sample-window
  identification, not because the published Appendix J route is recovered.
  Control: classify rising profiles as boundary/profile blockers.
- Endpoint risk: the paper route has endpoint ambiguity. Control: evaluate both
  strict endpoints and report them separately.
- Artifact-answer risk: a finite profile table alone is not a committee
  conclusion. Control: phase result must state the same-object target and
  nonclaims.

Audit verdict:

```text
D436_PLAN_AUDIT_PASS_APPENDIX_J_RHOG_SOURCE_BOUNDARY_PROFILE
```

## Work Order

1. Load D431 endpoint candidates and D309 setup/evaluation machinery.
2. Replay both endpoints.
3. Profile `rho_g` over a bounded grid including the prior mean, source
   calibration, D431 center, local D431 plus direction, high-persistence
   values, and near-upper-bound values allowed by pydsge bounds.
4. For the best finite value per endpoint, run a small bounded local cloud
   using the D431 step convention.
5. Classify each endpoint as covariance-frontier nominated, profile/boundary
   blocked, improved but still partial, or runtime blocked.
6. Patch the committee report if the status becomes clearer.

## Allowed

- Package-local scripts, outputs, manifests, node cards, and readouts.
- Bounded pydsge likelihood/prior/objective evaluations.
- Bounded local-cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, MCMC, posterior sampling, covariance construction,
  table/figure replication claims, or endpoint collapse.

## Handoff Conditions

D436 closes when both Appendix J endpoints have a classification:

- `appendix_j_rhog_covariance_frontier_nominated`;
- `appendix_j_rhog_profile_boundary_blocked`;
- `appendix_j_rhog_improved_but_still_partial`;
- `appendix_j_rhog_runtime_blocked`.

If the result clarifies the report, the next D435 step is to patch and rebuild
the committee report before moving to Appendix K or L.
