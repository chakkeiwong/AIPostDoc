# D86G Node 001: Final Offender Extraction

Diagnostic: read-only parameter-level split-R-hat extraction from D86F
MH4000 artifacts. No new MCMC was run.

Verdict: `D86G_FINAL_OFFENDERS_EXTRACTED_POSTERIOR_READINESS_BLOCKED`.

| candidate | max R-hat | R-hat > 1.1 | R-hat > 1.2 | acceptance range | top offenders |
| --- | ---: | ---: | ---: | --- | --- |
| H2_total_incentive_zero | 1.877 | 26 | 14 | 0.433-0.441 | rho_lk=1.877, theta=1.759, LEV=1.710, e_z=1.439, kap_tau=1.339, rho_r=1.333 |
| H3_full_bank_dynamics_zero | 1.877 | 27 | 16 | 0.410-0.433 | phi_pi=1.877, theta=1.597, rho_u=1.563, mean_l=1.496, phi_y=1.467, e_i=1.435 |

D86 close implication: posterior-readiness is blocked by broad
multi-parameter convergence failure after finite MH4000 chains. The
next node should not be another blind length rung; it should inspect
proposal covariance scaling, parameter blocking, transformed-parameter
geometry, or a source-backed sampler protocol.

Nonclaims: no posterior validity, model choice, economic comparison,
shock/counterfactual readiness, or final BGS truth is established.
