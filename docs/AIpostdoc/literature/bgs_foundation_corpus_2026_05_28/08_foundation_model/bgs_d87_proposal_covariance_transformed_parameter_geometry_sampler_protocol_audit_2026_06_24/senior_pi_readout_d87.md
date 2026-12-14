# Senior PI Readout: D87

Date: 2026-06-24

## Bottom Line

D87 says the D86 posterior block is real sampler/proposal geometry, not a
simple runtime or stale-artifact issue. The next step should be D88: a bounded
sampler-option syntax and protocol debug, not another blind longer RWMH run.

## Key Result

The D86 chains were finite with decent acceptance, but raw and whitened Rhat
remain blocked:

| candidate | raw max Rhat | whitened max Rhat | covariance condition |
| --- | ---: | ---: | ---: |
| H2 | `1.8773` | `1.5156` | `9.9e5` |
| H3 | `1.8769` | `1.7553` | `8.6e5` |

The bad directions are economically meaningful combinations, not random noise:
H2 is led by `LEV/phiss/mean_l` and policy/financial blocks; H3 is led by
`e_u/phi_pi/LEV/rho_u`, `mean_l/phiss`, and `rho_r/e_lk/theta`.

## Recommendation

Run D88 in three stages:

1. Syntax probes for Dynare sampler options.
2. Bounded H2/H3 discrimination among multi-start RWMH, TaRB-MH, rotated slice,
   and heavy-tailed RWMH.
3. One longer bounded diagnostic only for a nominated branch.

No model choice or economic comparison should be made until the D88 convergence
gate passes.

## Current Best Paths

| role | path |
| --- | --- |
| D87 plan | `docs/plans/bgs_d87_proposal_covariance_transformed_parameter_geometry_sampler_protocol_audit_plan_2026_06_24.md` |
| D87 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d87_proposal_covariance_transformed_parameter_geometry_sampler_protocol_audit_2026_06_24/` |
| D88 protocol | `d88_repaired_sampler_proposal_protocol.md` |
| D87 close | `d87_phase_close_record.md` |

## Nonclaims

D87 is not posterior convergence, not model choice, not final BGS truth, and
not final code/doc. It is a good debugging step because it gives D88 a concrete
sampler/proposal target.
