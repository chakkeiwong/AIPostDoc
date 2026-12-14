# D86E Node 001: Tail R-hat And Burn-in Sensitivity Audit

Diagnostic: read-only split R-hat recomputation on existing D86C chains
after dropping 0, 25, 50, and 75 percent of each chain.

Verdict: `D86E_TAIL_RHAT_REMAINS_STRONGLY_BLOCKED`.

| candidate | drop | max R-hat | R-hat > 1.1 | tail pass |
| --- | ---: | ---: | ---: | --- |
| H2_total_incentive_zero | 0.0 | 2.2635614099057304 | 36 | False |
| H2_total_incentive_zero | 0.25 | 2.4142609535685264 | 38 | False |
| H2_total_incentive_zero | 0.5 | 2.3179682080426525 | 40 | False |
| H2_total_incentive_zero | 0.75 | 3.729871040058619 | 41 | False |
| H3_full_bank_dynamics_zero | 0.0 | 1.967583595398926 | 35 | False |
| H3_full_bank_dynamics_zero | 0.25 | 3.0543830626677777 | 38 | False |
| H3_full_bank_dynamics_zero | 0.5 | 3.049494566543954 | 42 | False |
| H3_full_bank_dynamics_zero | 0.75 | 4.7621110822490405 | 44 | False |

Nonclaims: tail sensitivity is diagnostic only. It does not establish
posterior validity, model choice, economic comparison, shock/counterfactual
readiness, or final BGS truth.
