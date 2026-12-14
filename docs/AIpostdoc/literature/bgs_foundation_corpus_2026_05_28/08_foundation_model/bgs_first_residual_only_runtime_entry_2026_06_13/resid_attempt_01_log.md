# Residual Attempt 01 Log

Date: 2026-06-13

## Command

Working directory:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_first_residual_only_runtime_entry_2026_06_13/run
```

Command:

```text
timeout 90 octave --no-gui --quiet --eval "addpath('/usr/lib/dynare/matlab'); dynare bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_resid_only.mod noclearall nograph nointeractive"
```

## Output

Exit code:

```text
1
```

Key output:

```text
QStandardPaths: error creating runtime directory '/run/user/1000/' (Permission denied)
warning: function /usr/lib/dynare/matlab/dynare.m shadows a core library function
warning: X13 binary is not available.
error: Dynare: the name of your .mod file is too long, please shorten it
error: called from
    dynare at line 145 column 5
```

## Classification

```text
ATTEMPT_01_BLOCKED_BY_SOURCE_NEUTRAL_FILENAME_LENGTH_PACKAGE_BLOCKER
```

This was not a model-equation, calibration, branch, YAML, residual, steady-state, or scientific
blocker. Dynare refused the long filename before executing the model.
