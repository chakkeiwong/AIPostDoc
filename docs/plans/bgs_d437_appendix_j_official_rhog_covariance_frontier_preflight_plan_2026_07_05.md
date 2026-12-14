# D437 Appendix J Official-rho_g Covariance-Frontier Preflight Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_COVARIANCE_FRONTIER_PREFLIGHT`

## Phase Objective

Test the immediate Appendix J next node nominated by D435: after replacing
`rho_g` in each strict Appendix J endpoint candidate with the official Table
J.5 posterior mode `0.976`, does the local objective geometry support a
bounded covariance-frontier preflight, or does another identifiable direction
block promotion?

This phase is not MCMC, not posterior convergence, not table/figure
replication, and not Appendix J same-object replication.

## Entry Conditions

- D431 found that both strict Appendix J endpoint candidates are finite and
  have `45/45` finite diagonal curvature, with only `rho_g` positive.
- D435 official-anchor replay shows that Table J.5 `rho_g=0.976` improves the
  1983Q1--2008Q2 endpoint by about `6.83` log units and the 1983Q1--2008Q3
  endpoint by about `8.41` log units.
- D435 small local-cloud best remaining gains are about `0.058` and `0.075`,
  so a covariance-frontier preflight is now justified.

## Required Artifacts

- D437 package-local script.
- D437 endpoint summary table.
- D437 diagonal curvature table around the official-`rho_g` centers.
- D437 selected Hessian/precision or blocker table if diagonal curvature
  passes.
- D437 route matrix, node card, phase result, senior-PI readout, and artifact
  manifest.
- Committee report patch and PDF rebuild if Appendix J status changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Are the D435 official-`rho_g` Appendix J centers covariance-frontier candidates, or do local geometry checks still block sampler/covariance promotion? |
| Baseline/comparator | D431 endpoint candidates; D435 official Table J.5 `rho_g=0.976` profile centers; D308 strict Appendix J YAML/data for both endpoint windows. |
| Primary criterion | Covariance-frontier nomination requires finite base replay, finite diagonal curvature in all estimated directions, no positive diagonal curvature above tolerance, a finite selected/full Hessian precision matrix with acceptable eigenvalue sign, and a bounded local proposal cloud with small best gain. |
| Veto diagnostics | Nonfinite replay, parameter-name mismatch, positive curvature direction after official-`rho_g`, nonfinite Hessian entries, non-positive precision eigenvalue, large proposal-cloud best gain, hidden endpoint collapse, or covariance/sampler claims without the checks. |
| Explanatory diagnostics | lprior/llike/lprob at each endpoint, diagonal curvature signs and magnitudes, selected Hessian eigenvalues, proposal-cloud finite/improvement rates, and top remaining directions. |
| Not concluded | No Appendix J posterior mode, no MCMC convergence, no Tables J.4--J.5, no Figures J.11--J.12, no paper-error claim, and no overall BGS completion. |
| Preserving artifact | D437 TSV/JSON outputs, node card, phase result, and report diff/PDF if patched. |

## Skeptical Plan Audit

Audit verdict:

```text
D437_PLAN_AUDIT_PASS_APPENDIX_J_OFFICIAL_RHOG_COVARIANCE_FRONTIER
```

The plan is allowed because it follows a specific source-backed D435 result.
It does not launch a blind optimizer and it does not treat a one-dimensional
profile as posterior replication. It preserves both Appendix J endpoint
hypotheses and uses local geometry only as a gate for whether a future bounded
sampler/covariance route is justified.

Risks and controls:

- Proxy risk: covariance geometry is still not posterior convergence. Control:
  nonclaims are mandatory.
- Endpoint risk: 2008Q2/2008Q3 ambiguity remains. Control: evaluate both
  endpoints separately.
- Numerical-step risk: Hessian signs can depend on finite-difference scale.
  Control: record step scale, run diagonal first, and classify as preflight
  only.
- Early-stop risk: one endpoint passing is not Appendix J closure. Control:
  both endpoints need a status row before report patching.

## Work Order

1. Load D351/D431 Appendix J endpoint candidates.
2. Set only `rho_g` to official Table J.5 mode `0.976`.
3. Replay base lprior/llike/lprob for both endpoints.
4. Run bounded diagonal curvature at the official-`rho_g` centers.
5. If diagonal checks pass, run a selected Hessian/precision preflight on the
   leading local-cloud directions and watched Appendix J directions.
6. Run a bounded proposal cloud from any accepted local precision/SVD object.
7. Classify both endpoints and patch the committee report if the scientific
   status changes.

## Allowed

- Package-local scripts, outputs, node cards, manifests, and report patches.
- Bounded pydsge objective evaluations and numerical Hessian/proposal
  diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, MCMC, posterior sampling, counterfactuals, or Appendix
  table/figure replication.
- Same-object Appendix J replication claims unless same-object gates pass.

## Stop Conditions

Stop this D437 phase only after both Appendix J endpoints have route rows, or
if a shared setup blocker prevents official-`rho_g` replay. Do not stop the
D435 Appendix I--L campaign merely because D437 closes.

