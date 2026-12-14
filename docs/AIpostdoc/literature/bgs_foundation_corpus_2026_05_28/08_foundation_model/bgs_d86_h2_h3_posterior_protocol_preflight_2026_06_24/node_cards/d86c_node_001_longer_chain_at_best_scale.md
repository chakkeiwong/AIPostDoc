# D86C Node 001: Longer Chain At Best Common Scale

Hypothesis: D86B's split R-hat failure at `mh_jscale=0.15` may be a
too-short-chain artifact rather than a model/runtime failure.

Diagnostic: bounded H2/H3 two-block MH1200 under `lyapunov_db`, using
`mh_jscale=0.15`, `lik_init=2`, and the same package-local H2/H3
candidates as D86B.

Criterion: both candidates must write fresh finite artifacts and either
pass split R-hat <= 1.1 or materially improve max split R-hat versus
the D86B best-scale baseline.

Verdict: `D86C_LONGER_CHAIN_FINITE_MATERIAL_RHAT_IMPROVEMENT_BUT_BLOCKED`.

| candidate | finite | readiness | D86B R-hat | D86C R-hat | relative | R-hat > 1.1 | draws/split |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| H2_total_incentive_zero | True | False | 2.857773245127431 | 2.2635614099057304 | 0.7920717340905736 | 36 | 600 |
| H3_full_bank_dynamics_zero | True | False | 2.5946170423283084 | 1.967583595398926 | 0.7583329498342049 | 35 | 600 |

Nonclaims: no posterior validity, model selection, economic comparison,
shock/counterfactual readiness, or final BGS truth follows from this
bounded chain-length diagnostic unless readiness gates pass.
