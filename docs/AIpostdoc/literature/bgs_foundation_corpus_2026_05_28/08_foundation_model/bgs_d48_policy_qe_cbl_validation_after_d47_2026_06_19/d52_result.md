# D52 Result: Two-Lane 50-Step Posterior-Entry Preflight

Date: 2026-06-19

Plan:
`docs/plans/bgs_d52_benchmark_two_lane_50step_posterior_entry_preflight_plan_2026_06_19.md`

Result JSON:
`run/d52_benchmark_two_lane_50step_result.json`

## Bottom Line

```text
PASS_WITH_LIMITS_D52_BENCHMARK_TWO_LANE_50STEP_POSTERIOR_ENTRY_PREFLIGHT
```

D52 passed as a posterior-entry preflight. It does not establish posterior
validity or convergence.

The two benchmark lanes ran exactly 50 stored pydsge sampler steps on common
finite starts:

```text
l68b_benchmark = official YAML / author-code comparator
l68a_benchmark = planning-leading L68-A branch-preserving variant
```

Activated `phi_qeb = phi_qek = 0.5` lanes were excluded from the primary
benchmark posterior-entry rung.

## Key Diagnostics

| diagnostic | value |
| --- | --- |
| contract pass | `true` |
| wall time | 3762.799899 seconds |
| source YAML unchanged | `true` |
| source data unchanged | `true` |
| declared package-local diffs only | `true` |
| benchmark phi contract | `phi_qeb = phi_qek = 0.0` for both benchmark lanes |
| setup dimensions | 54 for both lanes |
| observables | 11 common observables |
| common finite starts | 108 after 133 attempts |
| rejected common-start attempts | 25 |

| lane | backend shape | finite log-probs | accepted moves | accepted fraction |
| --- | --- | ---: | ---: | ---: |
| `l68b_benchmark` | `50 x 108 x 54` | 5400 / 5400 | 860 | 0.15925926 |
| `l68a_benchmark` | `50 x 108 x 54` | 5400 / 5400 | 920 | 0.17037037 |

## Explanatory Diagnostics

| lane | first-10 mean log-prob | last-10 mean log-prob | last-minus-first | zero-accept walkers |
| --- | ---: | ---: | ---: | ---: |
| `l68b_benchmark` | -44429.976193104216 | -18917.624135251564 | 25512.35205785265 | 0 |
| `l68a_benchmark` | -44044.00949692787 | -17617.239125120177 | 26426.770371807695 | 0 |

These are explanatory only. They indicate the short chains moved toward higher
log-probability regions, but they are not convergence evidence.

## Runtime Scaling Note

The full D52 command took about 62.7 minutes. Each 50-step lane took about
29-30 minutes after setup and common-start collection:

| lane | sampler seconds |
| --- | ---: |
| `l68b_benchmark` | 1823.040116 |
| `l68a_benchmark` | 1744.058528 |

This means the next posterior/convergence rung should use a detached or
otherwise explicitly monitored long-run protocol with periodic progress
ledgering, not an ordinary chat-turn command.

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| accept D52 two-lane 50-step posterior-entry preflight | PASS_WITH_LIMITS | PASS: source hashes unchanged; declared diffs only; benchmark lanes only; 108 common finite starts; both backends readable; all stored log-probs finite; nonzero acceptance above threshold | 50 steps are not enough for posterior validity, convergence, parameter estimates, or counterfactual use | write D53 bounded posterior/convergence ladder protocol with detached execution and convergence diagnostics | no final BGS model, branch truth, posterior validity, convergence, parameter estimate, shock extraction, counterfactual, QE validation, pydsge-Dynare equivalence, or headline claim |

## Non-Claims

```text
NO_POSTERIOR_VALIDITY
NO_CONVERGENCE
NO_PARAMETER_ESTIMATE
NO_COUNTERFACTUAL
NO_SHOCK_EXTRACTION
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_DYNARE_EQUIVALENCE
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_HEADLINE_QE_CLAIM
```

## Next Frontier

```text
BGS_D53_BOUNDED_POSTERIOR_CONVERGENCE_LADDER_PROTOCOL
```

D53 should not automatically claim or run production posterior inference. It
should define a bounded ladder, likely starting from 100 or 250 steps with
checkpointed/detached execution, explicit R-hat/ESS/trace limitations, posterior
non-claims, and exact criteria for when shock extraction or counterfactual
replication may be considered.
