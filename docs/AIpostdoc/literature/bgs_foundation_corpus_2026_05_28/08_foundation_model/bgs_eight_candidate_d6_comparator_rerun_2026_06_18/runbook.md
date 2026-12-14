# Runbook: BGS Eight-Candidate D6 Comparator Rerun

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_eight_candidate_d6_comparator_rerun_plan_2026_06_18.md
```

Master-program row:

```text
0.859CN
```

## Objective

Rerun comparable D2-D5 diagnostics for all retained finite BGS branch candidates:

```text
L64 A/B x L68 A/B x EQ8 A/B = 8 candidates
```

Allowed active diagnostic commands:

```text
resid(1);
steady;
check;
model_diagnostics;
```

## Commands Run

Primary runner:

```bash
bash run_d6_comparator.sh
```

The runner executes, for each candidate:

```bash
timeout 60 dynare-preprocessor <candidate>.mod onlyjson json=parse notime
timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d6-runtime'); addpath('/usr/lib/dynare/matlab'); dynare <candidate>.mod noclearall nograph nointeractive"
timeout 60 dynare-preprocessor <candidate>.mod onlyjson json=parse notime
```

One narrow clean-directory retry was run for `cand_l64a_l68a_eq8a` after initial Dynare exit `139`
with generated-file timestamp warnings:

```bash
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a.mod onlyjson json=parse notime
timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d6-runtime-retry'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8a.mod noclearall nograph nointeractive"
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a.mod onlyjson json=parse notime
```

Summary:

```bash
python3 summarize_d6_comparator.py
```

## Boundaries

This package did not run:

```text
candidate generation
candidate repair
YAML edits
source .mod edits
OBC/ZLB method code
simulation
stoch_simul
perfect-foresight simulation
estimation
likelihood/posterior
MCMC/HMC
empirical code/data
```

It does not certify:

```text
branch truth
source truth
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

