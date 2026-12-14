# D438 Appendix J Official-rho_g Source-Direction Refinement Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_SOURCE_DIRECTION_REFINEMENT`

## Phase Objective

Continue the Appendix J lane after D437. D437 removed the earlier one-direction
`rho_g` curvature obstruction at the official Table J.5 `rho_g=0.976` centers,
but both endpoint proposal clouds remain locally improvable. D438 tests whether
the leading source-relevant proposal directions can be boundedly refined into a
locally quiet diagnostic center, or whether Appendix J remains pre-posterior
because the local surface still wants source-relevant movement.

This phase is not MCMC, not posterior convergence, not Tables J.4--J.5 or
Figures J.11--J.12 replication, and not Appendix J same-object replication.

## Entry Conditions

- D436 profiles `rho_g` and shows high-persistence pressure for both strict
  Appendix J endpoints.
- D437 sets `rho_g=0.976`, obtains finite replay for both endpoints, zero
  positive diagonal-curvature directions, positive-definite selected precision
  matrices, and finite proposal clouds.
- D437 still classifies both endpoints as partial because selected proposal
  clouds remain locally improvable: best gains about `0.873` and `1.408`.

## Required Artifacts

- D438 package-local script.
- D438 per-endpoint coordinate refinement trace.
- D438 endpoint summary, route matrix, node card, phase result, senior-PI
  readout, and artifact manifest.
- Committee report patch and PDF rebuild if Appendix J status changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Can the D437 official-`rho_g` Appendix J centers be locally quieted by bounded refinement of the source-relevant directions nominated by the proposal cloud, or does Appendix J remain pre-posterior because material local improvement remains? |
| Baseline/comparator | D437 endpoint centers and D437 proposal-cloud top improving directions for the 1983Q1--2008Q2 and 1983Q1--2008Q3 strict Appendix J endpoints. |
| Primary criterion | Nominate a future covariance/sampler preflight only if both endpoints stay finite, bounded source-direction refinement reduces final local-cloud best gain below `0.25`, and no source-relevant direction keeps material improvement. |
| Veto diagnostics | Nonfinite replay; movement outside prior/source support without explicit label; hidden endpoint collapse; best final cloud gain above `0.25`; treating bounded coordinate improvement as posterior replication; source YAML/data/model edits. |
| Explanatory diagnostics | lprior/llike/lprob changes, selected coordinate traces, final one-step clouds, top remaining directions, and route classification. |
| Not concluded | No Appendix J posterior mode, no full covariance matrix, no MCMC convergence, no Tables J.4--J.5, no Figures J.11--J.12, no paper-error claim, no overall BGS completion. |
| Preserving artifact | D438 TSV/JSON outputs plus phase result/readout and report diff/PDF if patched. |

## Skeptical Plan Audit

Audit verdict:

```text
D438_PLAN_AUDIT_PASS_APPENDIX_J_SOURCE_DIRECTION_REFINEMENT
```

The plan is allowed because it follows a concrete D437 proposal-cloud result
and restricts runtime to named source-relevant directions. It controls proxy
risk by treating finite local improvement and covariance geometry only as
pre-posterior diagnostics. It controls early-stop risk by requiring both
Appendix J endpoints to receive a route row.

## Work Order

1. Load the D437 official-`rho_g` centers for both strict Appendix J endpoints.
2. Refine only source-relevant D437-nominated directions:
   `rho_gz`, `mean_term_spread`, `rho`, `phi_y`, `rho_z`, `rho_u`, `trend`,
   `sig_i`, `h`, `theta`, `phi_pi`, `alpha`, and `sig_w` when present.
3. Use a bounded coordinate ladder with at most four passes and decreasing step
   scales; accept only finite improving moves.
4. Run a final one-step local cloud on the same watched direction set.
5. Classify each endpoint as quieted, partial, or blocked.
6. Patch the committee report if Appendix J status changes.

## Allowed

- Package-local scripts and outputs.
- Bounded pydsge objective evaluations.
- Report patch/PDF rebuild if status changes.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimization, posterior/MCMC, counterfactuals, or table/figure
  replication.
- Same-object Appendix J replication claims.

## Stop Conditions

Stop D438 only after both endpoints have route rows or a shared setup blocker
prevents replay. Continue the Appendix I-L campaign if D438 leaves a concrete
safe source-backed next node.
