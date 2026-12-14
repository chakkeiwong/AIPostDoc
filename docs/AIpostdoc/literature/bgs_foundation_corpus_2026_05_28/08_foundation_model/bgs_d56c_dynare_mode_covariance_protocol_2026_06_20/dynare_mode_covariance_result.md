# D56-C Dynare Mode/Covariance Result

Date: 2026-06-20

Work order ID: `BGS-D56C-DYNARE-MODE-COVARIANCE-PROTOCOL`

## Verdict

```text
D56C_MODE_COVARIANCE_BLOCKED_WITH_USEFUL_REAL_MODE_DIAGNOSIS
```

D56-C produced a real Dynare mode artifact under `mode_compute=5`, but the
covariance/Hessian gate failed because the generated `hh` contains nonfinite
entries. The gated short MH confirmation was therefore not run.

## Command Summary

| stage | command class | exit | accepted role |
| --- | --- | --- | --- |
| parser for `d56c_mode.mod` | `timeout 60 dynare-preprocessor d56c_mode.mod onlyjson json=parse notime` | 0 | parser pass |
| mode-5 runtime | `timeout 900 octave ... dynare d56c_mode.mod ...` | 0 | real mode/covariance attempt |
| mode-file inspection | Octave `load(...d56c_mode_mode.mat)` | 0 | mechanical artifact inspection |
| parser for `d56c_mode6.mod` | `timeout 60 dynare-preprocessor d56c_mode6.mod onlyjson json=parse notime` | 0 | parser pass for approved node repair |
| mode-6 runtime | `timeout 900 octave ... dynare d56c_mode6.mod ...` | 124 | timed out; no completed mode file |

## Mode-5 Artifact Inspection

Mode file:
`local_inputs/d56c_mode/Output/d56c_mode_mode.mat`

| diagnostic | value |
| --- | --- |
| `xparam1` size | `52 x 1` |
| `parameter_names` size | `52 x 1` cell |
| `hh` size | `52 x 52` |
| finite `xparam1` entries | `52/52` |
| finite `hh` entries | `2500/2704` |
| nonfinite `hh` entries | `204` |
| Cholesky return on raw `hh` | `p=0`, but this is not accepted because `hh` contains NaN entries |
| final minus log posterior/likelihood | `1065.49039486` |
| reported Dynare time | `0h11m14s` |

The mode table reports NaN posterior standard deviations for all estimated
parameters and shock standard deviations, and reports:

```text
Log data density [Laplace approximation] is NaN.
```

The mode-5 stderr log contains repeated singular-matrix warnings during the
Hessian computation.

## Boundary-Parameter Clue

The nonfinite Hessian entries concentrate on rows/columns involving:

```text
rho_g
lamb_cbl
```

The mode table puts these parameters near or at bounds:

| parameter | mode | relevant bound |
| --- | --- | --- |
| `rho_g` | `0.9979` | upper bound `0.999` |
| `lamb_cbl` | `0.1000` | lower bound `0.1` |

This is not a proof that these priors or model equations are wrong. It is a
diagnostic clue that the current D56-B-quarantined posterior surface is not
ready for Hessian-based posterior work without a reviewed prior/identification
repair plan.

## Node Repair Attempt

`D56C-NODE-001` approved one package-local alternative optimizer route:
`d56c_mode6.mod` with `mode_compute=6`. The parser passed, but the 900-second
runtime timed out with exit `124`. It did not produce:

```text
local_inputs/d56c_mode6/Output/d56c_mode6_mode.mat
```

The log shows an expensive adaptive search and posterior-covariance update
text, but no completed mode/covariance artifact under the bound.

## Evidence Contract Status

| criterion | status |
| --- | --- |
| package-local only | PASS |
| source YAML/data/model edit avoided | PASS |
| D56-C parser pass | PASS |
| real `_mode.mat` generated | PASS for mode-5 |
| `xparam1` length equals active estimated parameters | PASS: `52` |
| all `xparam1` finite | PASS: `52/52` |
| all `hh` finite | FAIL: `2500/2704` |
| `hh` usable positive-definite covariance gate | FAIL because of nonfinite entries |
| short real-mode MH confirmation allowed | BLOCKED |
| alternative optimizer repair | ATTEMPTED; mode-6 timed out/incomplete |

## Decision

D56-C closes as useful blocker evidence. It replaces a vague "need a real mode"
concern with a concrete diagnosis:

1. Dynare can find a real mode on the D56-B-quarantined bridge.
2. The real Hessian/covariance is not usable under the current surface.
3. The immediate blockers are boundary/identification/prior-surface issues
   around at least `rho_g` and `lamb_cbl`, plus the cost of mode-6 as a repair
   route.

## Non-Claims

D56-C does not establish posterior validity, convergence, parameter estimates,
branch truth, final BGS model correctness, pydsge-Dynare equivalence, shock
extraction readiness, counterfactual readiness, or QE/CBL headline validity.

## Next Frontier

```text
BGS_D56D_REVIEWED_PRIOR_IDENTIFICATION_BOUNDARY_REPAIR_OR_D57_HONEST_FINAL_REPORT
```

The next safe debugging step is not short MH or shock extraction. It is a
reviewed prior/identification boundary repair packet for the active estimated
surface, starting with `rho_g` and `lamb_cbl`, or an honest D57 final report
that says posterior/counterfactual claims remain blocked.
