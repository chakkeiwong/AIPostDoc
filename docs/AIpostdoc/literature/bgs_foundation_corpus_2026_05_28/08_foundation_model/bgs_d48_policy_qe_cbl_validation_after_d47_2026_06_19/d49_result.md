# D49 Activated QE pydsge Four-Lane 10-Step Result

Date: 2026-06-19

Plan:
`docs/plans/bgs_d49_activated_qe_pydsge_four_lane_10step_continuation_plan_2026_06_19.md`

Verdict:

```text
CLOSED_PASS_WITH_LIMITS_D49_FOUR_LANE_10STEP_MECHANICS
```

## What Ran

D49 ran the package-local four-lane pydsge family from D48-B for exactly
10 stored sampler steps per lane:

| lane | L68 branch | `phi_qeb` | `phi_qek` |
| --- | --- | ---: | ---: |
| `l68b_benchmark` | official YAML L68-B | 0.0 | 0.0 |
| `l68a_benchmark` | package-local L68-A | 0.0 | 0.0 |
| `l68b_activated` | official YAML L68-B | 0.5 | 0.5 |
| `l68a_activated` | package-local L68-A | 0.5 | 0.5 |

The activated lanes are diagnostic non-benchmark variants. Source YAML and
data hashes were unchanged.

## Main Runtime Result

The run collected 108 starts finite across all four lanes after 133 attempts.
It then ran exactly 10 stored pydsge sampler steps for each lane.

| lane | backend shape | finite stored log-probs | accepted moves | mechanics gate |
| --- | --- | ---: | ---: | --- |
| `l68b_benchmark` | `10 x 108 x 54` | 1080 / 1080 | 186 | PASS |
| `l68a_benchmark` | `10 x 108 x 54` | 1080 / 1080 | 178 | PASS |
| `l68b_activated` | `10 x 108 x 54` | 1080 / 1080 | 184 | PASS |
| `l68a_activated` | `10 x 108 x 54` | 1080 / 1080 | 184 | PASS |

Result manifest:
`run/d49_activated_qe_pydsge_four_lane_10step_result.json`

Backend summary:
`run/d49_branch_backend_summary.tsv`

## Interpretation

D49 strengthens the short-runtime pydsge mechanics evidence for the four-lane
family. The official L68-B comparator, the package-local L68-A branch, and both
activated-QE diagnostic variants all survive the 10-step stored-backend rung.

This remains a mechanics result only. It says the lanes are executable enough
for short bounded pydsge diagnostics; it does not say the posterior is valid or
that any branch is the true BGS model.

## Remaining Boundary

The next safe rung, still inside bounded short-runtime diagnostics, is a
20-step four-lane mechanics pilot. Moving beyond that toward posterior
validity, convergence, shock extraction, counterfactuals, or final-model claims
requires a separate authorization packet and stronger evidence contract.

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
