# DATA-SG300-174: Observation Function Input Contract

Date: 2026-05-20
Operation id: `OP-174`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

What input contract must be known before invoking or emulating pydsge observation functions?

## Local Evidence

The pydsge documentation lists `o_func(state,covs,pars)` and `obs(state,covs,pars)` as methods for
getting observables from state representation. Both take a `state` array and optional covariance
input (`pydsge_modules.html:818-841`).

## Required Input Contract

| Input | Required clarification |
| --- | --- |
| `state` | shape, ordering, current/lag/lead embedding, regime metadata |
| `covs` | whether structural shock covariance, state covariance, measurement covariance, or interval covariance |
| `pars` | parameter vector/source values used in observable constants such as `FFR` and `trend` |
| output names | alignment with YAML observable names and final CSV columns |

## Claim Delta

Any future "observation matrix" artifact must cite this input contract. Without it, a hand-written
matrix is a hypothesis object, not a production pydsge likelihood object.
