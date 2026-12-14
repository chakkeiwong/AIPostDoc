# D8 Runbook

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_plan_2026_06_18.md
```

Objective:

```text
Run the first tiny Dynare OccBin solver-plumbing smoke on a fresh isolated D8 copy.
```

Key commands:

```text
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8_occbin_d8.mod onlyjson json=parse notime

timeout 60 dynare-preprocessor cand_l64a_l68a_eq8_occbin_d8.mod notime

timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d8-runtime-r2'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8_occbin_d8.mod noclearall nograph nointeractive"
```

One focused same-package repair was required: the two bind/relax alternatives must share the same
equation `name` tag, matching the official Dynare OccBin example pattern. With distinct names,
Dynare's full preprocessor failed with:

```text
ERROR: the number of equations marked [static] must be equal to the number of equations marked [dynamic]
```

No YAML, source `.mod`, pydsge, estimation, likelihood, posterior, MCMC/HMC, candidate-family
pruning, branch truth, or BGS correctness action was taken.

