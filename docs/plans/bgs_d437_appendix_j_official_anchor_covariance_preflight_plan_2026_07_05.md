# D437 Appendix J Official-Anchor Covariance Preflight Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_OFFICIAL_ANCHOR_COVARIANCE_PREFLIGHT`

## Phase Objective

D435 discovered that the official Appendix J Table J.5 \(\rho_g\) region
dominates the D431 endpoint candidates for both strict pre-crisis endpoints.
The official mode \(\rho_g=0.976\) raises the local posterior kernel by about
`6.835` log units for the 1983Q1--2008Q2 endpoint and about `8.406` log units
for the 1983Q1--2008Q3 endpoint, with small post-profile local-cloud gains.

D437 asks the next bounded question: are those official-anchor candidates
numerically suitable for a covariance/proposal frontier, or do they remain
pre-sampler despite the source-compatible \(\rho_g\) repair?

This is not Appendix J posterior replication. It is a covariance-frontier
preflight for two named endpoint hypotheses.

## Entry Conditions

- D308 strict prior-scope repair passed for both Appendix J endpoints.
- D431 found both endpoints finite and mostly mode-like, with one
  positive-curvature `rho_g` direction.
- D435 official-anchor profile found:
  - Q2 endpoint official-mode `rho_g=0.976`, lprob
    `-264.19800331501784`, gain `6.8347986827413365`,
    final-cloud best gain `0.058229949596011465`.
  - Q3 endpoint official-mode `rho_g=0.976`, lprob
    `-278.3419094495245`, gain `8.405823634643696`,
    final-cloud best gain `0.07514215994871165`.
- The endpoint ambiguity remains; both endpoints must be tested separately.

## Required Artifacts

- D437 package-local script.
- D437 finite-difference Hessian/precision summary for both endpoints.
- D437 bounded proposal-cloud summary for any endpoint whose Hessian is
  numerically usable.
- D437 route matrix, phase result, node card, and senior-PI readout.
- Committee report patch and PDF/text rebuild if the Appendix J status changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Do the D435 official-\(\rho_g\)-anchor Appendix J endpoint candidates pass a bounded covariance/proposal preflight, or remain pre-sampler? |
| Baseline/comparator | D435 official-mode candidates for both strict Appendix J endpoints; D431 candidates as predecessor; Appendix J same-object target remains Tables J.4--J.5 and Figures J.11--J.12. |
| Primary criterion | Candidate replays finite, Hessian/precision construction is finite and positive definite or has a clearly justified regularized alternative, and a bounded proposal cloud has high finite rate with low improving rate and no material best gain above `0.5`. |
| Veto diagnostics | Nonfinite base; parameter-name mismatch; nonfinite Hessian majority; non-PD Hessian with no defensible regularized diagnostic; proposal cloud nonfinite or materially uphill; endpoint ambiguity hidden; unbounded optimizer/MCMC; table/figure/posterior claim. |
| Explanatory diagnostics | Diagonal and selected full finite-difference curvature, Hessian eigenvalues, jitter/regularization size if used, proposal finite rate, proposal improving rate, best proposal gain, top proposal directions. |
| Not concluded | No Appendix J posterior mode, covariance for publication, MCMC convergence, Tables J.4--J.5, Figures J.11--J.12, paper-error claim, or overall BGS completion. |
| Preserving artifact | D437 TSV/JSON result, node card, phase result, report patch if needed. |

## Skeptical Plan Audit

D437 is justified because D435 changed the Appendix J state: the official
published \(\rho_g\) region is source-compatible and removes the D431
large-positive-curvature symptom as the dominant local issue. A covariance
preflight is now a natural bounded next gate. The plan remains conservative:
even if a proposal cloud is finite, it only nominates future sampler/output
work. It cannot certify same-object Appendix J replication because the
posterior draw object and table/figure extraction route are still absent.

Risks and controls:

- Proxy risk: finite covariance/proposal mechanics are not posterior
  convergence. Control: classify only as covariance-frontier nominated or
  pre-sampler blocked.
- Endpoint risk: source ambiguity remains. Control: run both endpoint
  hypotheses.
- Numerical risk: finite-difference Hessians can be unstable. Control: report
  eigenvalues, finite coverage, and regularization/jitter explicitly; do not
  hide non-PD results.
- Drift risk: no blind optimizer or unbounded sampler. Control: use D435
  official-anchor candidates as fixed centers.

Audit verdict:

```text
D437_PLAN_AUDIT_PASS_APPENDIX_J_OFFICIAL_ANCHOR_COVARIANCE_PREFLIGHT
```

## Work Order

1. Load D435 official-mode endpoint candidates and D309 setup/evaluation
   machinery.
2. Replay both candidates.
3. Compute a bounded finite-difference Hessian/precision diagnostic for each
   endpoint, using small source-compatible steps.
4. If the Hessian is usable or can be minimally regularized as a diagnostic,
   draw a bounded deterministic proposal cloud with a fixed seed.
5. Classify each endpoint as covariance-frontier nominated,
   regularized-diagnostic-only, pre-sampler blocked, or runtime blocked.
6. Patch/rebuild the report if Appendix J status changes.

## Allowed

- Package-local scripts and outputs.
- Bounded likelihood/prior/posterior-kernel evaluations.
- Bounded Hessian and proposal-cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer/MCMC.
- Posterior convergence, table, figure, or same-object replication claims.
- Collapsing the two endpoint hypotheses.

## Handoff Conditions

D437 closes with both endpoint classifications. If both endpoints pass only a
bounded mechanics preflight, the next safe lane is report integration plus a
clear statement that Appendix J remains missing the same-object posterior and
output route.
