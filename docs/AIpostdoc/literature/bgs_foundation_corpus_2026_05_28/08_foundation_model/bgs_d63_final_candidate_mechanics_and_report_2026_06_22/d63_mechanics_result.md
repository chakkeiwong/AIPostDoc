# D63 Bounded Mechanics Result

Date: 2026-06-22

## Verdict

```text
D63_BOUNDED_DYNARE_MECHANICS_PASS_WITH_LIMITS
```

D63 built a package-local mechanics candidate from the D62 source-calibrated
finite/PD mode and ran a bounded 40-draw Dynare random-walk
Metropolis-Hastings mechanics confirmation. The mechanics gate passed.

This is not posterior validity, convergence, parameter evidence, or final BGS
truth.

## Candidate

```text
local_inputs/d63_candidate_mh40.mod
local_inputs/d63_candidate_mode.mat
local_inputs/BGS_est_data_d63.csv
```

The candidate is copied from D62 `d62i_phiy_lev_lcblsrc_zwsrc`.

## Active And Fixed Dimensions

| dimension | D63 treatment |
| --- | --- |
| `phi_y` | active estimated row |
| `LEV` | active estimated row |
| `lamb_cbl` | fixed source support `2` |
| `pac` | fixed source support `1` |
| `theta` | fixed source support `0.95` |
| `zeta_w` | fixed source support `0.7` |
| `rho_i` | fixed source support `0.5` |
| `rho_w` | fixed source support `0.7` |
| `rho_z` | fixed source support `0.7` |

## Commands And Diagnostics

| diagnostic | value |
| --- | --- |
| parser return code | `0` |
| Dynare return code | `0` |
| Dynare wall time | `3.536` seconds |
| chain artifact | `local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat` |
| results artifact | `local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_results.mat` |
| MH mode artifact | `local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_mh_mode.mat` |
| chain array | `x2` size `40 x 43`, `1720/1720` finite |
| log-kernel array | `logpo2` size `40 x 1`, `40/40` finite |
| mechanics gate | PASS |

## Interpretation

D63 establishes that the D62 source-calibrated partial candidate is runnable in
Dynare beyond a mode-only gate and can write finite short-MH mechanics
artifacts. This is useful final-code evidence for a candidate-family report.

It does not establish that the 40 draws are a valid posterior sample. It also
does not resolve active `lamb_cbl`, active `pac`, active `theta`, or
pydsge-Dynare equivalence.

## Nonclaims

```text
No posterior validity.
No convergence.
No parameter estimate claim.
No full active 54-parameter surface.
No active `lamb_cbl`, active `pac`, or active `theta` repair.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline claim.
No final unique BGS truth claim.
```

