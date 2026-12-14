# D3 Zero Residual Result

Date: 2026-06-17

## Command Class

File:

```text
run/cand_l64a_l68a_eq8a_zero.mod
```

Runtime route:

```bash
timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d3-d4-runtime'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8a_zero.mod noclearall nograph nointeractive"
```

Active final diagnostic:

```text
resid(1);
```

## Exit Evidence

| item | result |
| --- | --- |
| parser exit | 0 |
| residual command exit | 0 |
| Dynare version in log | 5.0 |
| equation count after auxiliaries | 79 |
| original tagged residual rows printed | 75 |
| nonzero original tagged residual rows | 0 |
| max absolute printed tagged residual | 0 |

Environment warnings:

```text
warning: function /usr/lib/dynare/matlab/dynare.m shadows a core library function
warning: X13 binary is not available.
error: ignoring const execution_exception& while preparing to exit
```

These warnings appeared with command exit 0 and a complete residual table. They are recorded as
environment/log noise, not as model evidence.

## D3 Verdict

```text
D3_ZERO_INIT_RESIDUAL_ENTRY_PASS_WITH_ENVIRONMENT_WARNINGS
ALL_75_PRINTED_TAGGED_RESIDUALS_ZERO
NO_STEADY_CHECK_MODEL_DIAGNOSTICS_RUN
NO_STEADY_STATE_VALIDITY_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```

