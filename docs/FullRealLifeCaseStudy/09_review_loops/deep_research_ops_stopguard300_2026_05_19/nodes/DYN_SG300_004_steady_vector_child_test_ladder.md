# DYN-SG300-004: Steady-Vector Child Test Ladder After Candidate Commitment

Date: 2026-05-19
Operation id: `OP-004`
Selected node: `CH-DYN-STEADY-VECTOR-CANDIDATE-02`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Research Question

What exact child tests are required before the documented diagnostic branch can be promoted toward
steady-state or source-calibrated `.mod` evidence?

## Required Child Tests

| Child test | Required input | Pass condition | Failure meaning |
| --- | --- | --- | --- |
| source-value trace | YAML parafunc/parameter graph plus branch assignments | every gate-critical object has source formula, dependency order, branch value, and delta | source calibration remains blocked |
| steady-vector emitter | source trace plus variable role map | every endogenous role receives declared steady candidate or explicit nonsteady role | residual/steady badge remains blocked |
| residual badge | emitted steady vector and diagnostic `.mod` | residuals evaluated at source-calibrated vector with unsupported rows explained | no steady-state claim |
| OBC object presence | branch parameters and equations | `x_bar`, `phi_qeb`, `phi_qek`, gap users, and regime metadata declared when OBC world claimed | OBC runtime remains blocked |
| data/state-order bridge | solved-state manifest and observable contract | observation rows map to solved states/helpers | likelihood readiness remains blocked |

## Claim Delta

The documented candidate model does not remove the no-mod boundary. It sharpens the next `.mod`
promotion ladder from "needs steady vector" to five explicit child tests.
