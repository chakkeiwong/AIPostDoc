# DATA-SG300-167: Helper Dependency Manifest V3

Date: 2026-05-20
Operation id: `OP-167`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

Which YAML helper definitions must be resolved before production observation readiness?

## Helper Manifest

| Helper | YAML definition | Witness lines | Dependency |
| --- | --- | --- | --- |
| `excess_return_k` | `rk(+1)-rd` | `bgs_rnk_exo.yaml:109-112` | lead `rk`, current `rd` |
| `excess_return_b` | `rb(+1)-rd` | `bgs_rnk_exo.yaml:109-112` | lead `rb`, current `rd` |
| `excessreturnkb` | `rk(+1)-rb(+1)` | `bgs_rnk_exo.yaml:109-113` | lead `rk`, lead `rb` |
| `dy` | `y-y(-1)` | `bgs_rnk_exo.yaml:116-117` | current/lag output |
| `dc` | `c-c(-1)` | `bgs_rnk_exo.yaml:116-118` | current/lag consumption |
| `di` | `i-i(-1)` | `bgs_rnk_exo.yaml:116-119` | current/lag investment |
| `dw` | `w-w(-1)` | `bgs_rnk_exo.yaml:116-120` | current/lag wage |

## Claim Delta

The solved-state manifest must include enough timing metadata to evaluate current, lag, and lead
references. Growth observables need lag-state policy; `GZSpread` needs lead/expectation policy.

## Rejected Shortcut

It is not enough to list helper definitions. A production observation function must define whether
lead helpers are evaluated from expected next states, transition outputs, linear solution objects, or
some pydsge-specific representation.
