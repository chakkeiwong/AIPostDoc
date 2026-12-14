# D50 Activated QE pydsge Four-Lane 20-Step Result

Date: 2026-06-19

Plan:
`docs/plans/bgs_d50_activated_qe_pydsge_four_lane_20step_mechanics_plan_2026_06_19.md`

Verdict:

```text
CLOSED_PASS_WITH_LIMITS_D50_FOUR_LANE_20STEP_MECHANICS
```

## What Ran

D50 ran the package-local four-lane pydsge family from D49 for exactly
20 stored sampler steps per lane:

| lane | L68 branch | `phi_qeb` | `phi_qek` |
| --- | --- | ---: | ---: |
| `l68b_benchmark` | official YAML L68-B | 0.0 | 0.0 |
| `l68a_benchmark` | package-local L68-A | 0.0 | 0.0 |
| `l68b_activated` | official YAML L68-B | 0.5 | 0.5 |
| `l68a_activated` | package-local L68-A | 0.5 | 0.5 |

The activated lanes remain diagnostic non-benchmark variants. Source YAML and
data hashes were unchanged.

## Main Runtime Result

The run collected 108 starts finite across all four lanes after 133 attempts.
It then ran exactly 20 stored pydsge sampler steps for each lane.

| lane | backend shape | finite stored log-probs | accepted moves | mechanics gate |
| --- | --- | ---: | ---: | --- |
| `l68b_benchmark` | `20 x 108 x 54` | 2160 / 2160 | 356 | PASS |
| `l68a_benchmark` | `20 x 108 x 54` | 2160 / 2160 | 352 | PASS |
| `l68b_activated` | `20 x 108 x 54` | 2160 / 2160 | 323 | PASS |
| `l68a_activated` | `20 x 108 x 54` | 2160 / 2160 | 332 | PASS |

Result manifest:
`run/d50_activated_qe_pydsge_four_lane_20step_result.json`

Backend summary:
`run/d50_branch_backend_summary.tsv`

## Interpretation

D50 closes the current short-runtime mechanics ladder. The official L68-B
comparator, package-local L68-A branch, and both activated-QE diagnostic
variants all survive the 20-step stored-backend rung with finite stored
log-probabilities and nonzero movement.

This is meaningful debugging progress: the current blocker is no longer
whether the retained L68 branch family and activated feedback variants can
load, produce finite common starts, or survive bounded pydsge backend
mechanics.

## Boundary

D50 does not establish posterior validity, convergence, parameter estimates,
shock extraction, counterfactual validity, QE transmission, pydsge-Dynare
equivalence, branch truth, or the final BGS model.

The next work class should be one of:

```text
executable_mechanics_synthesis_and_authorization_packet
posterior_counterfactual_protocol_request
```

It should not be an automatic longer mechanics run.

## Non-Claims

```text
NO_SOURCE_EDIT
NON_BENCHMARK_ACTIVATED_VARIANTS_ONLY
NO_POSTERIOR_VALIDITY
NO_CONVERGENCE
NO_COUNTERFACTUAL
NO_SHOCK_EXTRACTION
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_DYNARE_EQUIVALENCE
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_HEADLINE_QE_CLAIM
```
