# D95 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D95_SOURCE_MODEL_GEOMETRY_AUDIT_REPAIR_NODE_NOMINATED
```

D95 continued after D94 without running another sampler-length rung. It mapped
the D94 residual R-hat blockers back to source/YAML equations, priors,
observation channels, chain boundary proximity, historical D60/D61/D89 blocker
evidence, and author-transform parity gaps.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| D94 baseline | finite/moving transformed DIME, max smoke R-hat `1.5491`, `45/45` above `1.1` |
| top offender count | 15 |
| raw-chain summaries | reconstructed from D94 HDF for all 45 active parameters |
| near-upper beta/root offenders | `rho_p`, `rho_lk`, `rootb1` |
| financial/QE/fiscal offenders | `rho_lk`, `LEV`, `sig_lk`, `kap_tau`, `rootb1` |
| nominal/labor offenders | `rho_p`, `mu_p`, `i_w`, `mean_l` |
| author parity gap | source script uses `use_prior_transform=True`, `mod.bptrans`, 200 walkers, tune 500, nsteps 2500; local D92-D94 object has no native `bptrans` |

## Hypothesis Nodes

| node | evidence | next test |
| --- | --- | --- |
| `D95-HYP-01 persistence_root_boundary_geometry` | `rho_p`, `rho_lk`, `rootb1` near upper beta/root boundary | deterministic transformed-boundary/probit-scale audit |
| `D95-HYP-02 financial_qe_block_identification_ridge` | five top offenders in financial/QE/fiscal rows | measurement-contract audit for `GZSpread`, `CB_Bonds_10Y`, `CBL`, `LEV`, `lamb_k`, and QE roots |
| `D95-HYP-03 nominal_measurement_coupled_ridge` | nominal/labor rows `rho_p`, `mu_p`, `i_w`, `mean_l` | compare SW-style nominal/indexation block and measurement scaling |
| `D95-HYP-04 exact_author_transform_parity_gap` | author script uses native prior transform path absent locally | inspect installed package APIs and local artifact metadata for exact `bptrans` implementation |

## Interpretation

D95 says the remaining D94 block is structured, not random sampler noise. The
best next action is not another generic longer chain. The immediate frontier is
a deterministic D96 parity/boundary audit:

```text
D96_EXACT_AUTHOR_TRANSFORM_PARITY_AND_BOUNDARY_GEOMETRY_AUDIT
```

If D96 finds the exact native author-transform implementation or a saved author
sampler artifact that resolves the coordinate mismatch, that should drive the
next runtime. If not, the source/model repair should target the financial/QE
measurement and persistence-root geometry directly.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No source YAML/data/model edit.
No exact native author bptrans replication.
No pydsge-Dynare equivalence.
No full active 54-row BGS model.
No active lamb_cbl posterior.
No shock extraction.
No counterfactual readiness.
No final BGS truth.
No overall project completion.
```
