# D48-B Activated QE pydsge Bounded Runtime Result

Date: 2026-06-19

Plan:
`docs/plans/bgs_d48b_activated_qe_pydsge_bounded_runtime_protocol_2026_06_19.md`

Verdict:

```text
CLOSED_PASS_WITH_LIMITS_D48B_ACTIVATED_QE_PYDSGE_BOUNDED_RUNTIME
```

## What Ran

D48-B ran a four-lane pydsge mechanics pilot using package-local YAML/data
copies:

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
It then ran exactly 5 stored pydsge sampler steps for each lane.

| lane | backend shape | finite stored log-probs | accepted moves | mechanics gate |
| --- | --- | ---: | ---: | --- |
| `l68b_benchmark` | `5 x 108 x 54` | 540 / 540 | 98 | PASS |
| `l68a_benchmark` | `5 x 108 x 54` | 540 / 540 | 94 | PASS |
| `l68b_activated` | `5 x 108 x 54` | 540 / 540 | 94 | PASS |
| `l68a_activated` | `5 x 108 x 54` | 540 / 540 | 93 | PASS |

Result manifest:
`run/d48b_activated_qe_pydsge_bounded_runtime_result.json`

Backend summary:
`run/d48b_branch_backend_summary.tsv`

## Interpretation

D48-B removes the immediate pydsge mechanics blocker for the activated-QE
diagnostic variants. The same four-lane family that passed D48-A setup/loglike
smoke also survives bounded stored sampler mechanics.

This strengthens the executable lane for comparing benchmark versus
activated-QE diagnostic variants, while preserving the official L68-B YAML
comparator and the planning-leading L68-A branch.

## Remaining Boundary

D48-B is still only a short mechanics pilot. It does not establish posterior
validity, convergence, counterfactual validity, shock extraction, QE
transmission, pydsge-Dynare equivalence, branch truth, or a final BGS model.

The next safe short-runtime rung inside the current supervised authorization is
a D49 10-step four-lane continuation pilot. That rung should remain
mechanics-only and should stop before posterior/counterfactual claims.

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
