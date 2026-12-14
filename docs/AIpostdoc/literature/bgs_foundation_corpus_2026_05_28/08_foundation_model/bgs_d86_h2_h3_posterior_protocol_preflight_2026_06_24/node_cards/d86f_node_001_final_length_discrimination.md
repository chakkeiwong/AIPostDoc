# D86F Node 001: Final Bounded Length Discrimination

Diagnostic: bounded H2/H3 two-block MH4000 under `lyapunov_db`, using
`mh_jscale=0.15`, `lik_init=2`, and the same package-local H2/H3
candidates.

Verdict: `D86F_FINAL_LENGTH_FINITE_BUT_BROAD_RHAT_BLOCKED`.

| candidate | finite | readiness | D86C R-hat | D86F R-hat | relative | R-hat > 1.1 | draws/split |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| H2_total_incentive_zero | True | False | 2.2635614099057304 | 1.8773479144548897 | 0.8293779467344228 | 26 | 2000 |
| H3_full_bank_dynamics_zero | True | False | 1.967583595398926 | 1.876851259925212 | 0.953886413931339 | 27 | 2000 |

Stop-rule interpretation: if broad R-hat failure persists here, D86
should close as posterior-readiness blocked and move next to proposal
covariance/parameter-block geometry or source-backed sampler protocol,
not another blind length rung.

Nonclaims: no posterior validity, model selection, economic comparison,
shock/counterfactual readiness, or final BGS truth follows unless
readiness gates pass.
