# D11 OccBin Horizon And Near-Threshold Robustness Result

Date: 2026-06-18

## Summary

D11 ran 18 isolated Dynare OccBin checks:

```text
6 near-threshold shocks x 3 horizons/check-ahead values
```

All parser and bounded Dynare/OccBin runs exited 0. The near-threshold classification is identical
for horizons 8, 16, and 32:

```text
no binding through e_r = -1.40
first binding at e_r = -1.45
binding also at e_r = -1.50
```

This refines D10's coarse bracket from `(-1.25, -1.50]` to the tested-grid bracket:

```text
e_r binding threshold lies between -1.40 and -1.45 on the D11 diagnostic grid.
```

## Evidence Table

| shock | h=8 min gap / count | h=16 min gap / count | h=32 min gap / count |
| ---: | ---: | ---: | ---: |
| -1.25 | 0.184377158647 / 0 | 0.184377158647 / 0 | 0.184377158647 / 0 |
| -1.30 | 0.136836186081 / 0 | 0.136836186081 / 0 | 0.136836186081 / 0 |
| -1.35 | 0.089295213516 / 0 | 0.089295213516 / 0 | 0.089295213516 / 0 |
| -1.40 | 0.041754240950 / 0 | 0.041754240950 / 0 | 0.041754240950 / 0 |
| -1.45 | -0.005957366982 / 1 | -0.005957366982 / 1 | -0.005957366982 / 1 |
| -1.50 | -0.054900196733 / 1 | -0.054900196733 / 1 | -0.054900196733 / 1 |

Full machine-readable table:

```text
run/near_threshold_horizon_results.tsv
```

## Interpretation

D11 passes as a bounded horizon/near-threshold robustness check:

- `exo_pos=5` and `exo_name=e_r` hold for every run.
- `min(rn-x_bar)` is monotone in the shock grid for each horizon.
- Binding classification is invariant across horizons 8, 16, and 32.
- Clamp error at binding rows is near floating-point zero.
- Longer horizons did not introduce solver failures or horizon-sensitive regime classifications.

## Limits

The result is still a Dynare OccBin diagnostic fact about the isolated adapter and this artificial
first-period shock grid. It does not certify BGS correctness, economic policy IRFs, QE transmission,
pydsge behavior, empirical fit, or branch truth.

## Verdicts

```text
BGS_CAND_L64A_L68A_EQ8A_D11_OCCBIN_HORIZON_NEAR_THRESHOLD_ROBUSTNESS_COMPLETE_WITH_LIMITS
D11_HORIZON_AND_THRESHOLD_ROBUSTNESS_PASS_WITH_LIMITS
D11_TESTED_THRESHOLD_REFINED_BETWEEN_MINUS_1_40_AND_MINUS_1_45
D11_BINDING_CLASSIFICATION_INVARIANT_ACROSS_HORIZONS_8_16_32
D11_MIN_RN_MINUS_XBAR_MONOTONE_IN_NEAR_THRESHOLD_GRID
D11_CLAMP_ERROR_NUMERICALLY_ZERO_WHEN_BINDING
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

