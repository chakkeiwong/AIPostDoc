# D9 OccBin Shock-Sequence Injection Repair Result

Date: 2026-06-18

## Summary

D9 repaired the D8 shock-injection failure in an isolated Dynare OccBin copy.

The successful repair is not an economic equation change. It changes the isolated surprise-shock
block from a one-period shock to a two-period block with a zero second period, avoiding the
Octave/Dynare 5.0 `occbin.setup` one-row shock-index collapse.

## Interface Diagnosis

Dynare 5.0 `+occbin/setup.m` builds the OccBin shock matrix from `M_.surprise_shocks` and then uses:

```text
shock_index=~all(temp==0)
```

A local Octave probe showed that, when `temp` is `1 x 11`, `~all(temp==0)` can collapse to scalar
`1`. D8 then selected the first exogenous column even though the intended shock was `e_r` in column
5. That explains D8's saved `exo_pos=1` and `shocks_sequence=0`.

## D9 Repair

The final D9 isolated copy uses:

```text
periods 1, 2
values -2.0, 0
```

The compact syntax `periods 1:2; values -2.0, 0;` was tried first and rejected by the Dynare
preprocessor, so D9 used the comma-separated syntax matching the official example style.

## Command Results

| step | exit | classification |
| --- | ---: | --- |
| parser r1 | 1 | syntax repair needed: compact period range not accepted with two comma values |
| parser r2 | 0 | accepted after comma-separated period list |
| Dynare/OccBin | 0 | solver ran and saved `.mat` |
| result extraction | 0 | shock, path, and regime fields extracted |

## Key Extracted Evidence

```text
exo_pos: 5
exo_names: e_r
shock_sequence_size: 2 x 1
shock_sequence_values: -2 0
max_abs_shock_sequence: 2
x_bar: -1.372901472785
rn_path: -1.67625580248 -1.93060754278 -1.62161360546 -1.15330124575 -0.704028425601 -0.340380247074 -0.0769194688754 0.0947989396285
r_path:  -1.37290147278 -1.37290147278 -1.37290147278 -1.15330124575 -0.704028425601 -0.340380247074 -0.0769194688754 0.0947989396285
min_rn_minus_xbar: -0.557706069996
regime_history_regime: 1 0 1 0
regime_history_regimestart: 1 4 1 3
```

Interpretation:

```text
D9_SHOCK_SEQUENCE_INJECTION_PASS_BINDING_SPELL_DEMONSTRATED
```

Under the diagnostic `e_r=-2.0` period-1 shock, the notional rate `rn` falls below `x_bar` for the
first three simulated observations, and the constrained rate `r` is clamped at `x_bar` over those
observations.

## Limits

The diagnostic shock is intentionally artificial. D9 proves that the Dynare OccBin adapter can
receive the intended monetary-policy shock and activate the ZLB regime under a large negative
shock. It does not prove that the BGS model is correct, that the branch vector is true, that the
QE mechanism is valid, or that policy IRFs are economically meaningful.

## Verdicts

```text
BGS_CAND_L64A_L68A_EQ8A_D9_OCCBIN_SHOCK_SEQUENCE_INJECTION_REPAIR_COMPLETE_WITH_LIMITS
D9_SHOCK_SEQUENCE_INJECTION_PASS
D9_E_R_EXO_POSITION_CONFIRMED
D9_BINDING_SPELL_DEMONSTRATED_UNDER_DIAGNOSTIC_SHOCK
D9_OCCBIN_ADAPTER_CLAMPS_R_AT_X_BAR_WHEN_RN_BELOW_X_BAR
D9_DYNARE_50_ONE_ROW_SHOCK_INDEX_FAILURE_DIAGNOSED
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

