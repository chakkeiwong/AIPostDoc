# Runbook

Date: 2026-06-13

Objective:

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

## Input

Baseline residual-only `.mod` file:

```text
../bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_resid.mod
```

Plan:

```text
docs/plans/bgs_branch_stress_residual_sensitivity_portfolio_gate_plan_2026_06_13.md
```

## Allowed Command Classes

```text
generate isolated comparator .mod files
edit documented L64/L68/EQ8 branch rows only
run Dynare preprocessor checks
run Octave/Dynare only far enough to execute resid(1)
run explicit artificial nonzero initval probes
capture residual signatures and logs
```

## Executed Command Classes

```text
python3 run/generate_branch_stress_variants.py
bash run/run_branch_stress_residuals.sh
python3 run/summarize_branch_stress_results.py
```

The runtime command inside the shell loop was:

```text
timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-branch-stress-runtime'); addpath('/usr/lib/dynare/matlab'); dynare <file>.mod noclearall nograph nointeractive"
```

Each generated `.mod` file ends with:

```text
resid(1);
```

## Forbidden Command Classes

```text
steady
check
stoch_simul
perfect_foresight
solver
simulation
estimation
likelihood
posterior
MCMC/HMC
empirical data/code
YAML edit
undocumented branch edit
scientific branch promotion
```

## Close Conditions

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_CLASSIFIED_WITH_LIMITS
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_BLOCKED_WITH_NAMED_SOURCE_OR_RUNTIME_BLOCKER
```
