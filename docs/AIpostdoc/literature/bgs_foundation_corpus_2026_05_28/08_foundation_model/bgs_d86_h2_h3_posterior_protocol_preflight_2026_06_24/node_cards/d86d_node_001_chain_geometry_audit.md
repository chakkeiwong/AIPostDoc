# D86D Node 001: Chain Geometry And Offender Audit

Diagnostic: read-only audit of D86B/D86C chain, mode, and proposal
covariance artifacts. No new MCMC was run.

Verdict: `D86D_AUDIT_SUPPORTS_ONE_MORE_BOUNDED_LENGTH_RUNG`.

| candidate | relative R-hat | R-hat > 1.1 | acceptance range | covariance condition | top offenders |
| --- | ---: | ---: | --- | ---: | --- |
| H2_total_incentive_zero | 0.792 | 36 | 0.422-0.480 | 2.662e+06 | mean_l=2.264, mu_p=1.820, phiss=1.742, e_cbl=1.670, rootb2=1.656 |
| H3_full_bank_dynamics_zero | 0.758 | 35 | 0.430-0.475 | 2.185e+06 | e_r=1.968, phi_pi=1.967, e_g=1.827, LEV=1.724, e_cbl=1.706 |

Next-node implication: if this audit supports one more bounded length
rung, the next run must still be diagnostic-only and must not claim
posterior validity unless split R-hat passes. Otherwise the next node
should inspect proposal covariance/geometry or parameter blocks rather
than blindly extending the chain.

Nonclaims: no posterior validity, model choice, economic comparison,
shock/counterfactual readiness, or final BGS truth is established.
