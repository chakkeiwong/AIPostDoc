# D436 Appendix J Rho-G Source Boundary Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_LANE_CONTINUATION`

## Phase Objective

Close or sharpen the Appendix J lane after D431 by testing whether the single
remaining positive-curvature direction, `rho_g`, is a local numerical nuisance
or a source-boundary problem. Appendix J can only move toward a covariance or
posterior route if both strict endpoint candidates stop improving in the
government-spending persistence direction inside the source/prior boundary.

## Entry Conditions

- D431 replayed both D351 strict Appendix J endpoint candidates.
- Both endpoint candidates have finite base probability and `45/45` finite
  diagonal-curvature directions.
- Both endpoint candidates have exactly one positive-curvature direction:
  `rho_g`.
- The strict Appendix J YAML law of motion is
  `g = rho_g*g(-1) + e_g + rho_gz*e_z`.
- The strict Appendix J YAML initializes `rho_g` at `0.8` and estimates it with
  the prior row `[beta,0.5,0.20]`.
- The D351/D431 candidates place `rho_g` around `0.77` for 1983Q1--2008Q2 and
  `0.79` for 1983Q1--2008Q3.

## Required Artifacts

- D436 source-boundary script.
- D436 `rho_g` profile table for both strict Appendix J endpoints.
- D436 local cloud at the best inside-boundary value for each endpoint.
- D436 route matrix, node card, phase result, and senior-PI readout.
- Committee-report patch and PDF rebuild if the Appendix J diagnosis changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the D431 `rho_g` positive-curvature pressure close inside the source/prior support, or does Appendix J remain boundary/tension blocked? |
| Baseline/comparator | D351/D431 endpoint candidates; strict Appendix J YAML source law `g = rho_g*g(-1) + e_g + rho_gz*e_z`; source calibration `rho_g=0.8`; estimated prior `[beta,0.5,0.20]`; pydsge prior bounds. |
| Primary criterion | If the best finite source/prior-support value has no positive-curvature `rho_g` pressure and final cloud best gain is below `0.5`, nominate a bounded covariance-route preflight. If the profile keeps improving toward the upper support or outside the source calibration region, classify Appendix J as boundary/tension blocked. |
| Veto diagnostics | Nonfinite endpoint replay; parameter-name mismatch; profile values outside prior support without explicit outside label; endpoint ambiguity hidden; unbounded optimizer; posterior/covariance/table/figure claims. |
| Explanatory diagnostics | Profile lprior/llike/lprob, gain versus D431 center, one-dimensional shape, local cloud at best source/prior-support value, and endpoint comparison. |
| Not concluded | No Appendix J posterior mode, covariance matrix, MCMC convergence, Tables J.4--J.5, Figures J.11--J.12, paper-error claim, final BGS truth claim, or overall committee-submission completion. |
| Preserving artifact | D436 TSV/JSON result plus node card and phase result. |

## Skeptical Plan Audit

This plan is allowed because it follows the exact D431 residual direction rather
than launching a blind optimizer. It controls proxy-metric risk by refusing to
promote finite profiles or local curvature to Appendix J replication. It also
keeps the two Appendix J endpoints separate, because the published appendix
route has a 2008Q2/2008Q3 ambiguity.

Audit verdict:

```text
D436_PLAN_AUDIT_PASS_RHOG_SOURCE_BOUNDARY
```

## Work Order

1. Load D351 Appendix J endpoint candidates and the D309 strict Appendix J
   setup machinery.
2. Replay both endpoint candidates.
3. Profile `rho_g` at candidate value, source calibration `0.8`, prior mean
   `0.5`, and bounded upper-support probes.
4. Run a small local cloud at each endpoint's best finite in-support value.
5. Classify each endpoint as covariance-frontier nominated, improved but
   blocked, or source/prior-boundary tension.
6. Patch the committee report if the Appendix J status changes.

## Allowed

- Package-local scripts, outputs, manifests, and candidate records.
- Bounded pydsge likelihood/prior/objective evaluations.
- Bounded deterministic local-cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, posterior, MCMC, covariance, counterfactual, or Appendix
  output replication.
- Appendix J same-object replication claims.

## Stop Conditions

Stop this D436 phase after both endpoints have source-boundary profiles and
local-cloud diagnostics, or a shared setup blocker prevents D431 replay. Do not
stop the D435 Appendix I--L campaign merely because D436 closes.
