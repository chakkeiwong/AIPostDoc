# D59 Node 008: Source Mean-Spread Plus Source rho_gz Combination

Date: 2026-06-21

## Classification

```text
EXPAND_NOW_SOURCE_BACKED_COMBINATION_BASE
```

## Trigger

D59 has two source-alignment rows that are individually viable under bounded
Dynare diagnostics:

| source row | evidence |
| --- | --- |
| `rho_gz=0.01` | `d59d_gzonly47_m4cov` finite/PD pass |
| `mean_spread=0.5739` | `d59e_spreadonly_termsrc47_m4cov` and `d59e_spreadonly_termprior47_m4cov` finite/PD pass |

D59 also found a row that should not be included in the next base:

| source row | evidence |
| --- | --- |
| `mean_term_spread=0.1975` | `d59d_termonly47_m4cov`, `d59e_termonly_spreadsrc47_m4cov`, and `d59e_termonly_spreadprior47_m4cov` all fail finite/PD with nonfinite Hessian |

Therefore the next source-backed base should combine source `mean_spread` and
source `rho_gz` while leaving `mean_term_spread` active.

## Planned Variants

| variant | fixed source rows | active companion start | question |
| --- | --- | --- | --- |
| `d59f_spreadgz_termsrc46_m4cov` | `mean_spread=0.5739`, `rho_gz=0.01` | `mean_term_spread=0.1975` | does the combined source base pass from source term-spread start? |
| `d59f_spreadgz_termprior46_m4cov` | `mean_spread=0.5739`, `rho_gz=0.01` | `mean_term_spread=0.5` | does the combined source base pass from prior term-spread start? |

## Pass/Block Interpretation

If either variant passes finite/PD, the passing variant becomes the preferred
diagnostic base for later source-backed retests of the six D58-blocked
dimensions. If both fail, D59 closes with a source/code blocker: the current
bridge cannot jointly absorb source `mean_spread` and source `rho_gz` without
further model/source repair.

No final BGS, posterior validity, pydsge-Dynare equivalence, or convergence
claim follows from this node.
