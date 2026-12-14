# Senior PI Readout: D60

Date: 2026-06-22

D60 did not produce the final BGS code/doc. It did produce a useful diagnosis.

The source calibration of the banker block is finite: `OM_den` is about
`0.0345`, `OM` is about `1.45`, and new-bank net worth is positive. The prior
passing D59F mode, however, was sitting almost exactly on the banker SDF
singularity frontier: `OM_den` about `0.000109` and `OM` about `457`.

When we imposed source banker support, active `LEV` and active `lamb_cbl`
became economically interpretable but still failed Dynare covariance. Their
bad Hessian row was `rho_z`. When we additionally fixed source `rho_z`, the
failure migrated to `rho_i` for `LEV` and to `rho_i/rho_p/rho_w` for
`lamb_cbl`.

Active `theta` is a separate serious blocker: it moved to about `0.985`,
created negative new-bank net worth and negative `OM_den`, and failed through
the full `theta` Hessian row.

The next move should be D61: inspect persistence/policy/data identification and
banker admissibility before more runtime. Continuing by freezing persistence
rows one by one would repeat the old failed pattern.

Nonclaim: D60 is a phase close, not overall project completion. No final BGS
model, posterior validity, pydsge-Dynare equivalence, shock extraction, or
counterfactual readiness is established.
