# D10 OccBin Shock-Size Regime Sanity Ladder Result

Date: 2026-06-18

## Summary

D10 ran nine isolated Dynare OccBin ladder members after the D9 shock-injection repair.

All nine parser and Dynare runs exited 0. The ladder brackets the ZLB binding threshold for the
diagnostic first-period `e_r` shock:

```text
no binding through e_r = -1.25
first binding at e_r = -1.50
three-period binding spells at e_r = -1.75 and e_r = -2.00
```

The constrained-rate clamp is numerically exact in the binding rows up to floating-point error.

## Ladder Evidence

| label | shock | min(rn-x_bar) | binding count | first binding period | max abs piecewise | max clamp error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| p000 | 0 | 1.37290147278 | 0 | 0 | 0 | 0 |
| m025 | -0.25 | 1.13519660996 | 0 | 0 | 18.9079990739 | 0 |
| m050 | -0.50 | 0.89749174713 | 0 | 0 | 37.8159981478 | 0 |
| m075 | -0.75 | 0.659786884302 | 0 | 0 | 56.7239972217 | 0 |
| m100 | -1.00 | 0.422082021474 | 0 | 0 | 75.6319962956 | 0 |
| m125 | -1.25 | 0.184377158647 | 0 | 0 | 94.5399953695 | 0 |
| m150 | -1.50 | -0.054900196733 | 1 | 2 | 112.909208369 | 6.66133814775e-16 |
| m175 | -1.75 | -0.301979794428 | 3 | 1 | 128.301424885 | 2.22044604925e-16 |
| m200 | -2.00 | -0.557706069996 | 3 | 1 | 140.488763827 | 2.22044604925e-16 |

Full machine-readable table:

```text
run/ladder_results.tsv
```

## Interpretation

The ladder passes as an OccBin adapter sanity check:

- The intended nonzero shock column is consistently `exo_pos=5` / `e_r` for all nonzero shocks.
- `min(rn-x_bar)` falls monotonically as the first-period monetary-policy shock becomes more
  negative.
- Binding status weakly increases over the tested ladder.
- When binding occurs, `r` is clamped at `x_bar` up to numerical precision.

The ladder also shows why this remains diagnostic rather than economic validation: maximum path
magnitudes are large for the larger shocks, so D10 does not certify policy IRFs or BGS dynamics.

## Verdicts

```text
BGS_CAND_L64A_L68A_EQ8A_D10_OCCBIN_SHOCK_SIZE_REGIME_SANITY_LADDER_COMPLETE_WITH_LIMITS
D10_OCCBIN_SHOCK_SIZE_REGIME_SANITY_PASS_WITH_LIMITS
D10_BINDING_THRESHOLD_BRACKETED_BETWEEN_MINUS_1_25_AND_MINUS_1_50
D10_MIN_RN_MINUS_XBAR_MONOTONE_IN_TEST_GRID
D10_BINDING_COUNT_WEAKLY_INCREASES_IN_TEST_GRID
D10_CLAMP_ERROR_NUMERICALLY_ZERO_WHEN_BINDING
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

