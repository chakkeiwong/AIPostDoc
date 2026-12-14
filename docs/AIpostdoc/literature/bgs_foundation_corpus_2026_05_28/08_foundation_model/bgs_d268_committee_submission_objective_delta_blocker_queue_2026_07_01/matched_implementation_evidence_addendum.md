# D268 Lane 5 Matched Implementation Evidence Addendum

Date: 2026-07-01

## Purpose

This addendum updates the code-evidence picture after the restricted surface
of record moved from limited B16 to D246 paper-shadow. It does not replace the
older limited-B16 bridge evidence. It separates what is currently matched
across pydsge and Dynare from what remains missing for a final full-BGS model.

## Current Matched Restricted Surface

The current matched restricted surface is D246 paper-shadow.

Package-local pydsge inputs:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/local_inputs/BGS_est_data_d246_b16.csv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/local_inputs/d246_paper_shadow_mode.mat
```

Package-local Dynare input:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/local_inputs/d246_paper_shadow_omission_runtime.mod
```

The D246 artifact manifest records SHA256 hashes for the YAML, data, mode, and
Dynare `.mod` files. The contract-validation table passes the intended
paper-shadow restrictions: the direct incentive shadow is omitted, `NU_CBL` is
zeroed, the lagged CBL cashflow/state/observable are preserved, fixed
`lamb_cbl` is preserved, active `lamb_cbl` is not reactivated, and no optimizer
or MCMC run is smuggled into the preflight.

## Numeric Bridge

At the declared D246 diagnostic point:

| object | value |
| --- | --- |
| pydsge likelihood | `-943.1353458414603` |
| pydsge prior | `-39.22957086347467` |
| pydsge raw log posterior | `-982.364916704935` |
| Dynare objective | `-984.185` |
| Dynare prior | `-40.9992138930474` |
| Dynare-implied likelihood | `-943.1857861069525` |
| absolute pydsge--Dynare likelihood residual | `0.05044026549217051` |
| prior dimension | `45` |

This is a same-surface implementation-consistency diagnostic for the
restricted D246 candidate. It is not a posterior convergence certificate and
not a final full-BGS code certificate.

## Relation To Limited B16

Limited B16 remains predecessor evidence. Its D139A same-surface bridge had an
absolute pydsge--Dynare likelihood residual of about `0.05348621221992289`.
D247 compared the two restricted surfaces at the same mode class and found
that D246 improves the same-mode pydsge likelihood by about `9.655754053272403`
log units and the Dynare-implied likelihood by about `9.658800000000156` log
units. That is why D246 is now the restricted surface of record.

## Missing For Final Full-BGS Code

There is no matched pydsge--Dynare implementation of a selected final
active-liquidity/full-BGS surface in the current evidence package. A final
full-BGS code claim would require:

1. a written five-object CBL model decision;
2. package-local pydsge and Dynare files implementing the same selected
   surface;
3. data, observable, parameter, prior, and mode/mapping manifests;
4. likelihood/objective accounting at selected diagnostic points;
5. posterior diagnostics for the same surface;
6. OBC, effect-size, regeneration, and synthetic-validation gates rerun on
   that surface.

## Nonclaims

This addendum does not claim that the original pydsge package was modified or
fixed upstream. It does not claim final BGS recovery, active-liquidity
restoration, exact structural counterfactual validation, publication-grade
posterior convergence, or paper-error proof.
