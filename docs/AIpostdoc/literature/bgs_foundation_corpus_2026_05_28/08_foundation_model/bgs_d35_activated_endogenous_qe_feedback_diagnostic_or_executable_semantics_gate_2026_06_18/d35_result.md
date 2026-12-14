# D35 Activated Endogenous QE Feedback Diagnostic Result

Date: 2026-06-18

## Verdict

```text
ACTIVATED_ENDOGENOUS_QE_FEEDBACK_LOCAL_SIGN_DIAGNOSTIC_PASSES
LOCAL_DYNARE_OCCBIN_ADAPTER_EXPOSES_APPENDIX_I_FEEDBACK_DIRECTION
NON_BENCHMARK_ACTIVATED_SCENARIO_ONLY
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_POSTERIOR_COUNTERFACTUAL_REPLICATION_CLAIM
NO_HEADLINE_QE_DISINFLATION_CLAIM
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
```

## Run Summary

| field | value |
| --- | --- |
| candidate | `cand_l64a_l68a_eq8a` |
| scenario | `activated_phi05_m175` |
| `.mod` file | `run/d35_act_m175.mod` |
| parser exit | `0` |
| Dynare exit | `0` |
| extraction status | `EXTRACT_OK` |
| binding count | `3` |
| first binding period | `1` |
| max clamp error | `2.88657986402541e-15` |
| policy gap at first binding | `0.0859125118995323` |
| `eps_qe_b_GDP_p1` | `0.00966515758869887` |
| `eps_qe_k_GDP_p1` | `0.00966515758869677` |
| `qe_all_p1` | `0.0193303151773956` |
| direct `e_qe_b` shock declared | `NO` |
| direct `e_qe_k` shock declared | `NO` |
| `e_r` shock declared | `YES` |

## Interpretation

The D35 activated-scenario copy set `phi_qeb = phi_qek = 0.5` and applied the
D23 `m175` policy shock. The ZLB bound from period 1, the actual rate was
clamped with only numerical-roundoff error, and the policy-gap term was
positive at the first binding period. With no direct QE shocks declared, both
QE feedback variables were positive in period 1.

This answers the immediate D34 blocker in a narrow way: the local
Dynare/OccBin adapter can expose the Appendix I feedback direction when the
feedback coefficients are activated in a separate non-benchmark scenario.

## Boundary

This is not a benchmark result because the stored benchmark YAML has
`phi_qeb = phi_qek = 0`. It is also not a pydsge, posterior, counterfactual, or
headline QE-disinflation validation. It is a local sign/executability diagnostic
for the feedback equation.

