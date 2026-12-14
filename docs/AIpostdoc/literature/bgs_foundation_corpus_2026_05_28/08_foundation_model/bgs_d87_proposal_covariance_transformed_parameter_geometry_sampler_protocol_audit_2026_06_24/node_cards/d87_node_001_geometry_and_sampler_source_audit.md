# D87 Node 001: Geometry And Sampler Source Audit

Diagnostic: read-only audit of D86F MH4000 chain artifacts, H2/H3
estimated-parameter declarations, mode proposal covariance, and installed
Dynare sampler source. No new MCMC was run.

Verdict: `D87_AUDIT_SUPPORTS_D88_STAGED_RESTART_AND_ALTERNATIVE_SAMPLER_PROTOCOL`.

| candidate | raw max R-hat | raw >1.1 | whitened max R-hat | whitened >1.1 | acceptance | cov cond. | leading raw offenders | leading eigendirections |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- | --- |
| H2_total_incentive_zero | 1.877 | 26 | 1.516 | 6 | 0.433-0.441 | 9.915e+05 | rho_lk=1.877, theta=1.759, LEV=1.710, e_z=1.439 | eig3=1.516, eig6=1.339, eig1=1.308, eig7=1.179 |
| H3_full_bank_dynamics_zero | 1.877 | 27 | 1.755 | 5 | 0.410-0.433 | 8.634e+05 | phi_pi=1.877, theta=1.597, rho_u=1.563, mean_l=1.496 | eig4=1.755, eig7=1.271, eig1=1.271, eig2=1.142 |

Dynare-source implications:

- `block_initialization`: Dynare initializes independent MH blocks from perturbed mode draws using mh_init_scale when not loading/recovering previous chains.
- `seed_policy`: Dynare sets block-specific seeds from the base Dynare seed plus block index.
- `proposal_policy`: RWMH uses Cholesky-decomposed proposal covariance; mh_jscale can be loaded from a Scale file via sampling_opt/use_mh_covariance_matrix paths.
- `alternative_samplers`: Installed Dynare exposes RWMH plus tailored random block MH and slice/IMH option branches in checked source.

D88 implication: use this node only to justify a bounded sampler/proposal
protocol. It does not establish posterior validity or H2/H3 model choice.

Nonclaims: no posterior convergence, model choice, economic comparison,
shock/counterfactual readiness, final BGS truth, or final code/doc gate.
