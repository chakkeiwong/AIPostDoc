# Probe Contract

Date: 2026-06-17

## Purpose

The D4 probes are artificial same-candidate residual signatures. They are meant to show which row
families respond mechanically to small declared initval perturbations.

They are not:

```text
states
simulations
stochastic shocks in an experiment
empirical moments
steady-state claims
dynamic validity checks
branch truth
policy results
```

## Probe Families

| run id | initval perturbation | intended row family |
| --- | --- | --- |
| `zero` | none | D3 zero-init residual baseline |
| `probe_l64` | `rd = 0.01` | L64/rate/banker-SDF connected rows |
| `probe_l68` | `k = 0.01`, `b = 0.02`, `kb = 0`, `bb = 0` | L68 asset-base, market-clearing, and connected capital/bond rows |
| `probe_eq8` | `eps_i = 0.01` | sticky/flex investment and capital-law rows |
| `probe_guard` | `eps_qe_b = 0.01`, `eps_qe_k = 0.02`, `cbl = 0.03` | CBL/QE/guard rows |

## Interpretation Rules

```text
zero residuals at zero init = mechanical residual entry evidence only
nonzero probe residuals = row-family sensitivity evidence only
wrong affected rows = possible guard/branch/debug-contract issue
no probe can demote a branch or certify BGS correctness
```

