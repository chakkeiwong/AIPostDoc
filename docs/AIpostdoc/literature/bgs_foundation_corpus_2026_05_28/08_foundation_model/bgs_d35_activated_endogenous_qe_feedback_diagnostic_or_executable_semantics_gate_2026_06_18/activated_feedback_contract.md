# D35 Activated Feedback Contract

Date: 2026-06-18

## Diagnostic Scenario

| field | value |
| --- | --- |
| candidate | `cand_l64a_l68a_eq8a` |
| scenario label | `activated_phi05_m175` |
| feedback coefficients | `phi_qeb = 0.5`, `phi_qek = 0.5` |
| direct QE shocks | `e_qe_b = 0`, `e_qe_k = 0` |
| policy shock | `e_r = -1.75` in period 1, zero in period 2 |
| adapter | D23-style local OccBin ZLB adapter |

## Primary Sign Prediction

When the ZLB binds after a contractionary notional-rate shock, the actual rate
`r` is clamped at the lower bound while the notional rate `rn` falls below it.
The contemporaneous feedback object

```text
policy_gap_t = (r_t - rn_t) - rho * (r_{t-1} - rn_{t-1})
```

should therefore be positive at the first binding period. With positive
`phi_qeb` and `phi_qek`, and zero direct QE shocks, both `eps_qe_b_GDP` and
`eps_qe_k_GDP` should be positive at the first binding period if the activated
feedback mechanism is exposed by the current adapter.

## Pass / Block

| condition | verdict |
| --- | --- |
| parser and Dynare exit 0, ZLB binds, extracted policy gap positive at first binding, both QE feedback variables positive, direct QE shocks zero | `ACTIVATED_ENDOGENOUS_QE_FEEDBACK_LOCAL_SIGN_DIAGNOSTIC_PASSES` |
| parser/Dynare failure or missing result file | `ACTIVATED_QE_FEEDBACK_RUNTIME_BLOCKED` |
| no ZLB binding | `ACTIVATED_QE_FEEDBACK_NO_BINDING_BLOCKER` |
| missing required variables | `ACTIVATED_QE_FEEDBACK_EXTRACTION_BLOCKED` |
| sign contradicts prediction under a covered binding run | `ACTIVATED_QE_FEEDBACK_SOURCE_SIGN_MISMATCH` |

## Non-Claims

```text
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_POSTERIOR_COUNTERFACTUAL_REPLICATION_CLAIM
NO_HEADLINE_QE_DISINFLATION_CLAIM
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
```

