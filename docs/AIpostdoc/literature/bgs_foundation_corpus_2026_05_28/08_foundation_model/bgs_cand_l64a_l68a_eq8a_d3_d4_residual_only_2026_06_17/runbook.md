# Runbook

Date: 2026-06-17

Objective:

```text
BGS_CAND_L64A_L68A_EQ8A_D3_D4_RESIDUAL_ONLY
```

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_plan_2026_06_17.md
```

## Allowed Command Classes

```text
generate isolated residual-only .mod copies
disable source-file steady/check/model_diagnostics commands in isolated copies
edit only declared D4 artificial initval probe assignments
run dynare-preprocessor parser checks
run Octave/Dynare only far enough to execute resid(1)
capture residual tables and logs
summarize residual signatures
```

## Executed Commands

```bash
python3 generate_residual_only_variants.py
bash run_d3_d4_residual_only.sh
python3 summarize_residuals.py
```

The runtime command inside the shell loop was:

```bash
timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d3-d4-runtime'); addpath('/usr/lib/dynare/matlab'); dynare <file>.mod noclearall nograph nointeractive"
```

Each generated `.mod` file has exactly one active final diagnostic:

```text
resid(1);
```

## Forbidden Command Classes

```text
steady
check
model_diagnostics
stoch_simul
perfect_foresight
solver work beyond residual entry
simulation
estimation
likelihood
posterior
MCMC/HMC
empirical data/code
YAML edit
source .mod edit
undocumented equation edit
branch demotion
scientific branch promotion
```

