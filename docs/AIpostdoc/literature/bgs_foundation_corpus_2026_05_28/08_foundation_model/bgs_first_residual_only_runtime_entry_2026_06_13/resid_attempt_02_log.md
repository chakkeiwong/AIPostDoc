# Residual Attempt 02 Log

Date: 2026-06-13

## Command

Working directory:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_first_residual_only_runtime_entry_2026_06_13/run
```

Command:

```text
timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-resid-runtime'); addpath('/usr/lib/dynare/matlab'); dynare bgs_resid.mod noclearall nograph nointeractive"
```

## Output Summary

Exit code:

```text
0
```

Key preprocessing output:

```text
Starting Dynare (version 5.0).
Calling Dynare with arguments: noclearall nograph nointeractive
Starting preprocessing of the model file ...
Substitution of endo lags >= 2: added 2 auxiliary variables and equations.
Substitution of exo lags: added 2 auxiliary variables and equations.
Found 79 equation(s).
Evaluating expressions...done
Computing static model derivatives (order 1).
Computing dynamic model derivatives (order 2).
Processing outputs ...
done
Preprocessing completed.
```

Key residual output:

```text
Residuals of the static equations:
Equation number 1 : 0 : NRP-001 marginal cost YAML-L15
...
Equation number 75 : 0 : NRP-028 constrained rate placeholder OBC_ZLB_NO_RUN_GUARD YAML-L143-L144
```

Full log:

```text
run/bgs_resid.log
```

## Attempt Verdict

```text
RESID_ATTEMPT_02_EXIT_ZERO_ALL_75_TAGGED_STATIC_RESIDUALS_ZERO_AT_MECHANICAL_ZERO_INIT
```

## Limits

Dynare reports 79 equations after adding four auxiliary equations. The printed residual table shows
the 75 original tagged equations. This package does not separately inspect auxiliary residuals,
does not run `steady`, and does not run `check`.
