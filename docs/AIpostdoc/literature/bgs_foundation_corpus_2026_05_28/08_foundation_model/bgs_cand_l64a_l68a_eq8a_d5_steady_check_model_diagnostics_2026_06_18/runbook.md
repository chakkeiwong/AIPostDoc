# Runbook: BGS cand_l64a_l68a_eq8a D5 Diagnostics

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_plan_2026_06_18.md
```

Master-program row:

```text
0.859CL
```

## Objective

Run the D5 diagnostic layer for the same planning-leading candidate already covered by D0-D4:

```text
cand_l64a_l68a_eq8a
```

Allowed active diagnostic commands:

```text
resid(1);
steady;
check;
model_diagnostics;
```

## Commands Run

Parser precheck:

```bash
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a_d5.mod onlyjson json=parse notime
```

Dynare diagnostic run:

```bash
timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d5-runtime'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8a_d5.mod noclearall nograph nointeractive"
```

Postrun parser preservation:

```bash
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a_d5.mod onlyjson json=parse notime
```

## Boundaries

This package did not run:

```text
OBC/ZLB method code
simulation
stoch_simul
perfect-foresight simulation
estimation
likelihood/posterior
MCMC/HMC
empirical data/code
YAML edits
source .mod edits
candidate repairs
candidate generation
full eight-candidate comparator
```

It does not certify:

```text
branch truth
singleton corrected model
final BGS model
OBC/ZLB validity
simulation validity
estimation validity
empirical replication
executable readiness
runtime readiness
thesis progress
```

