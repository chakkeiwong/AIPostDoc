# D5 Steady/Check/Model-Diagnostics Result

Date: 2026-06-18

## Verdict

```text
BGS_CAND_L64A_L68A_EQ8A_D5_STEADY_CHECK_MODEL_DIAGNOSTICS_COMPLETE_WITH_LIMITS
D5_PARSER_EXIT_0
D5_DYNARE_EXIT_0_WITH_ENVIRONMENT_WARNINGS
D5_RESIDUALS_ALL_75_PRINTED_TAGGED_ROWS_ZERO
D5_STEADY_OUTPUT_PRESENT
D5_RANK_CONDITION_VERIFIED
D5_MODEL_DIAGNOSTICS_NO_OBVIOUS_PROBLEMS_REPORTED
NO_SIMULATION_ESTIMATION_OBC_RUN
NO_BRANCH_TRUTH_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```

## Summary

| diagnostic | result |
| --- | --- |
| parser exit | `0` |
| Dynare exit | `0` |
| Dynare equations after auxiliary substitutions | `79` |
| printed original tagged residual rows | `75` |
| nonzero printed residual rows | `0` |
| max absolute printed residual | `0` |
| steady output | present; all displayed endogenous steady values are `0` |
| unstable eigenvalues | `12` |
| forward-looking variables | `12` |
| rank condition | verified |
| model_diagnostics | `No obvious problems with this mod-file were detected.` |

## Key Log Anchors

| log anchor | evidence |
| --- | --- |
| `run/cand_l64a_l68a_eq8a_d5.log:6` | `Found 79 equation(s).` |
| `run/cand_l64a_l68a_eq8a_d5.log:20-94` | 75 printed tagged residual rows, all zero |
| `run/cand_l64a_l68a_eq8a_d5.log:98` | `STEADY-STATE RESULTS:` |
| `run/cand_l64a_l68a_eq8a_d5.log:231-234` | 12 unstable eigenvalues for 12 forward-looking variables; rank condition verified |
| `run/cand_l64a_l68a_eq8a_d5.log:236` | model diagnostics no-obvious-problems line |

## Environment Warnings

The D5 stderr log contains the same nonfatal Octave/Dynare warnings seen in predecessor runs:

```text
warning: function /usr/lib/dynare/matlab/dynare.m shadows a core library function
warning: X13 binary is not available.
error: ignoring const execution_exception& while preparing to exit
```

Because the parser and Dynare exits were both 0 and the expected D5 evidence appears in the log,
these are recorded as environment warnings, not model blockers.

## Interpretation

D5 closes the next same-candidate runtime diagnostic layer. The planning-leading candidate survives
parser, residual print, steady output, first-order rank-condition check, and Dynare
`model_diagnostics` under the declared zero-init/deviation-form diagnostic setup.

This is not a final BGS model. It does not establish branch truth, source truth, OBC/ZLB behavior,
policy-function validity, simulation validity, estimation validity, empirical replication, or a
unique corrected candidate.

