# DATA-SG300-169: Covariance Badge Boundary

Date: 2026-05-20
Operation id: `OP-169`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `mod_badge_operation`
Target chapter: Dynare/data badge boundary
Review target: `mod_candidate_promotion`

## Research Question

Does the local YAML covariance block promote any `.mod` or likelihood badge?

## Badge Boundary

| Badge | Status | Evidence | Claim limit |
| --- | --- | --- | --- |
| shock covariance inventory | `partial_pass` | YAML maps eleven shocks to `sig_*` parameters | inventory only |
| measurement covariance | `blocked` | no measurement-error covariance contract was found in the safe local evidence | cannot evaluate observation noise |
| filter covariance object | `blocked` | no solved-state/filter object is emitted in safe scope | no likelihood readiness |
| `.mod` promotion | `blocked` | `.mod` files do not gain solution/runtime/data badges from YAML covariance rows | no implementation-ready claim |

## Claim Delta

The covariance evidence strengthens the diagnostic data chapter because it lists shock-noise objects.
It simultaneously blocks a common overclaim: shock covariance parameters are not a production
measurement/likelihood contract.

## Child Node

`DATA-MEASUREMENT-COVARIANCE-CONTRACT-01`: distinguish structural shock covariance, observation
measurement error, and filter covariance objects in a future executable state-space tool.
