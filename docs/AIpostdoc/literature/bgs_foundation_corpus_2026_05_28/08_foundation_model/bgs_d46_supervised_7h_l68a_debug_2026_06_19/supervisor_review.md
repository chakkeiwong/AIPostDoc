# D46 Supervisor Review

Date: 2026-06-19

Work order ID: `BGS-D46-SUPERVISED-7H-L68A-PYDSGE-DEBUG`

## Verdict

```text
SUPERVISOR_ACCEPT_D46_L68A_EXECUTABLE_MECHANICS_WITH_LIMITS
```

## Evidence Review

| check | status | evidence |
| --- | --- | --- |
| source YAML unchanged | PASS | source hash remains `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` |
| source data unchanged | PASS | source hash remains `bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346` |
| package-local L68-A variant only | PASS | `l68a_variant_diff.md` shows one equation-row replacement |
| L68-B comparator retained | PASS | official local copy `bgs_rnk_exo_l68b_official_copy.yaml` retained |
| setup contract | PASS | L68-A and L68-B both load with 54 dimensions and the same 11 observables |
| shared-start finite likelihood diagnostic | WARN | L68-A finite count `87/108`; L68-B finite count `107/108` |
| node-card handling | PASS | D46-NODE-001 recorded and approved as `EXPAND_NOW` |
| finite-start filtering repair | PASS | L68-A collected 108 finite starts after 108 attempts |
| short mechanics backend | PASS | L68-A backend shape `5 x 108 x 54`; log-prob shape `5 x 108`; all 540 log-probs finite; accepted moves 98 |
| source/model edit boundary | PASS | no source YAML/data/model edit performed |

## Supervisor Interpretation

D46 establishes that the source-favored/planning-leading L68-A branch can be
represented as a package-local pydsge variant and can pass a bounded short
mechanics ladder. It therefore removes the D45A concern that pydsge evidence
only exists for the official YAML L68-B lane.

D46 does not establish that L68-A is true or final. The shared-start diagnostic
is economically and computationally relevant: the same 108 prior draws are
finite much less often under L68-A than under L68-B. However, the finite-start
repair shows this is not an immediate executable blocker for a short mechanics
pilot.

## Node Disposition

| node | worker recommendation | supervisor disposition | result |
| --- | --- | --- | --- |
| `D46-NODE-001` L68-A shared-start finite fraction | `EXPAND_NOW` | `APPROVE_EXPAND_NOW` | finite-start filtering plus 5-step mechanics repaired the executable gate; branch-diagnostic warning retained |

## Non-Claims

- No posterior validity or convergence claim.
- No parameter-estimate claim.
- No counterfactual, shock-extraction, or headline QE claim.
- No pydsge-Dynare equivalence claim.
- No branch truth claim.
- No final BGS model claim.

## Next Frontier

The next endpoint-relevant move is a D47 branch-synthesis decision gate:

```text
BGS_D47_L68A_L68B_EXECUTABLE_BRANCH_SYNTHESIS_AND_FINAL_MODEL_GATE
```

D47 should compare D46 L68-A executable evidence with official L68-B/D43
evidence, prior Dynare D17-D24 branch-comparator evidence, and source-led
line-68 authority. It should decide whether to:

1. promote `L64-A/L68-A/EQ8-A` as final-candidate-with-limits;
2. retain both L68-A and L68-B as live executable branches and write a
   non-identifiability/final-family report; or
3. authorize a bounded matched sampler/runtime comparator across L68-A and L68-B.
