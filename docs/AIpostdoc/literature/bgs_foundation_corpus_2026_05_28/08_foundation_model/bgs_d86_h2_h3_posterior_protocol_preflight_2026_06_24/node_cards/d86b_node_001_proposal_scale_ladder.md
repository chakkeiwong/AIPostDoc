# D86B Node 001: Proposal-Scale Ladder

Hypothesis: D86 `mh_jscale=0.05` produced finite chains but very high
acceptance and bad split R-hat because the random-walk proposal scale was
too small.

Diagnostic: bounded H2/H3 two-block MH400 ladder under `lyapunov_db` with
`mh_jscale` values 0.15, 0.25, and 0.40.

Criterion: common scale for both H2/H3 must keep finite artifacts and either
pass split R-hat <= 1.1 or materially improve max R-hat without runtime
failure.

Verdict: `D86B_SCALE_LADDER_FINITE_BUT_RHAT_BLOCKED`.

| scale | finite | max R-hat by candidate | max over scale | R-hat > 1.1 counts |
| --- | --- | --- | ---: | --- |
| 0.15 | True | H2_total_incentive_zero=2.857773245127431; H3_full_bank_dynamics_zero=2.5946170423283084 | 2.857773245127431 | H2_total_incentive_zero=39; H3_full_bank_dynamics_zero=42 |
| 0.25 | True | H2_total_incentive_zero=4.020267322100045; H3_full_bank_dynamics_zero=3.2286977705931217 | 4.020267322100045 | H2_total_incentive_zero=39; H3_full_bank_dynamics_zero=42 |
| 0.4 | True | H2_total_incentive_zero=2.820675648575169; H3_full_bank_dynamics_zero=3.0941908950053114 | 3.0941908950053114 | H2_total_incentive_zero=42; H3_full_bank_dynamics_zero=41 |

Nonclaims: no posterior validity, model selection, economic comparison,
shock/counterfactual readiness, or final BGS truth follows from this
bounded tuning ladder.
