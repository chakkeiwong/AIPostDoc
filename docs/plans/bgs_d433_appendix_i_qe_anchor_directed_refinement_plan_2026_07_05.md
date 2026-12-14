# D433 Appendix I QE-Anchor Directed Refinement Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_I_LANE_CONTINUATION`

## Phase Objective

Use the source-backed signal from D432 to run one bounded Appendix I refinement.
D432 found that official Appendix I shock-scale anchors greatly improve the
package-local posterior kernel, while D344/D353 establish that the distinct
high QE roots are source-supported AR(2) root parameters. D433 asks whether a
targeted deterministic refinement in the remaining QE/shock-scale/root
directions can move Appendix I toward a covariance frontier or whether the lane
remains posterior/output blocked.

## Entry Conditions

- D432 verdict:
  `appendix_i_source_table_anchor_partial_posterior_output_blocked`.
- D432 finite official shock-scale variants improve the local posterior kernel
  by roughly 450 log units relative to D353.
- D344 establishes that the YAML two-root AR(2) parameterization is intentional
  and source-supported.
- D353 source-root candidate is finite but still locally improvable.

## Required Artifacts

- D433 bounded directed-refinement script.
- D433 initialization table.
- D433 directed-refinement trace.
- D433 final local cloud and route matrix.
- D433 candidate JSON/NPZ if a finite improved candidate is produced.
- D433 node card, phase result, and senior-PI readout.
- Committee-report patch and PDF rebuild only if D433 changes the reader-facing
  Appendix I route status.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does official-shock-scale plus source-root initialization let Appendix I approach a covariance/frontier candidate under bounded deterministic QE-direction refinement? |
| Baseline/comparator | D432 `official_table_mean_shock_scales` and D353 source-root candidate. |
| Primary criterion | Improved finite candidate with finite final cloud rate at least 95%, best remaining cloud gain below 0.5 log units, and no dominant same QE/shock-scale direction above 0.5. |
| Veto diagnostics | Nonfinite base; source-root guard violation; parameter-name mismatch; candidate driven outside prior bounds; unbounded or blind optimizer; posterior/MCMC/covariance/output claim. |
| Explanatory diagnostics | Accepted moves, log-kernel gain, top remaining directions, root and shock-scale values, finite cloud rate, comparison to D432 and D353. |
| Not concluded | No Appendix I posterior mode, covariance, sampler, Tables I.2--I.3, Figures I.9--I.10, paper-error claim, final BGS truth claim, or committee-submission completion. |
| Preserving artifact | D433 TSV/JSON result, candidate files, node card, phase result. |

## Skeptical Plan Audit

This is not blind optimizer branching. The active coordinates are nominated by
D432 and source-checked by D344/D353: `sig_qe_k`, `sig_qe_b`, `sig_cbl`,
`rootk1`, `rootk2`, `rootb1`, `rootb2`, `rho_u`, `rho_z`, `rho_i`, and
`rho_cbl`. D433 is allowed to perform bounded coordinate refinement in those
directions only. It must not turn a deterministic local candidate into an
Appendix I posterior claim.

Audit verdict:

```text
D433_PLAN_AUDIT_PASS_QE_ANCHOR_DIRECTED_REFINEMENT
```

## Work Order

1. Load D353 Appendix I source-root candidate and D309 Appendix I setup.
2. Construct D433 start from D353 roots plus official Appendix I shock-scale
   means: `sig_cbl`, `sig_qe_b`, `sig_qe_k`.
3. Replay the D433 start and compare to D353 and D432.
4. Run bounded coordinate refinement for the D432 nominated coordinates only.
5. Stop on round budget, small-best-gain frontier, or source/prior guard.
6. Run final local cloud and classify the route.
7. Write artifacts and patch the committee report if status changes.

## Allowed

- Package-local scripts, outputs, manifests, and candidate records.
- Bounded pydsge likelihood/prior/objective evaluations.
- Bounded deterministic coordinate refinement on the named coordinates.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, posterior, MCMC, covariance, counterfactual, or
  Appendix-output replication.
- Appendix I same-object replication claims.

## Exact Handoff Conditions

D433 closes with one of:

- `appendix_i_qe_anchor_covariance_frontier_nominated`;
- `appendix_i_qe_anchor_improved_but_posterior_output_blocked`;
- `appendix_i_qe_anchor_source_surface_blocker`;
- `appendix_i_qe_anchor_runtime_blocked`.

## Stop Conditions

Stop after the directed coordinate budget is exhausted, the frontier criterion
is met, or a shared setup/source guard blocks the run. Do not stop after a
single accepted move or a single failed coordinate if other named coordinates
remain legitimate.
