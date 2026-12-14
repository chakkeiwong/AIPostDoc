# D58-M/D58-N Continuation Result

Date: 2026-06-21

## Verdict

```text
D58_CONTINUATION_RESOLVED_BLOCKED_WITH_DUAL_REDUCED_BRIDGES
```

The earlier D58-L close was premature. D58-M and D58-N were still safe,
in-contract nodes under the supervised debugging authorization. This
continuation ran them and updates the final D58 state.

## What Changed

The full 54-parameter Dynare-pydsge match remains blocked. The reduced W48
surface now has two explicit diagnostic bridges:

| role | surface | fixed financial values | finite/PD | objective | MH40 |
| --- | --- | --- | --- | --- | --- |
| fit-best bridge | `d58k_w48_lcbl_low_pac050_m4cov` | `lamb_cbl=0.1000000047150561`, `pac=0.50` | pass, min eigenvalue `0.7180966774` | `1034.2685315505` | pass |
| source-`pac` bridge | `d58m_w48_pac_source1_m4cov` | `lamb_cbl=0.1000000047150561`, `pac=1.0` | pass, min eigenvalue `0.6728457188` | `1043.7962509080` | pass |

`d58m_w48_pac_source1_m4cov` is numerically identical to the earlier
`d58_w48_ablate_lcbl_m4cov`; D58-M revalidated it as the source-`pac`
low-`lamb_cbl` bridge and added MH40 evidence.

## D58-M Fixed Source-Calibration Probes

| probe | variant | command result | finite/PD result | interpretation |
| --- | --- | --- | --- | --- |
| fixed `phi_y=0.125` | `d58m_w48_phi_y_source0125_m4cov` | rc `0`, `139.874s` | fail: `hh=2209/2304`, 95 nonfinite entries | source policy-gap calibration breaks the reduced bridge |
| fixed `LEV=2.0` | `d58m_w48_lev_source2_m4cov` | rc `0`, `474.788s` | fail: `hh=2209/2304`, 95 nonfinite entries | source leverage calibration breaks the reduced bridge |
| fixed `lamb_cbl=2.0` | `d58m_w48_lcbl_source2_m4cov` | rc `124`, `835.186s` | no mode file | source CBL calibration timed out under the bounded run |
| fixed `pac=1.0` | `d58m_w48_pac_source1_m4cov` | rc `0`, `113.852s` | pass: `hh=2304/2304`, Cholesky pass | source-`pac` bridge is usable as a reduced diagnostic surface |

Only one fixed source-calibration probe passed, so D58-M did not authorize a
combination search. The passing `pac=1.0` bridge received MH40:

| diagnostic | result |
| --- | --- |
| variant | `d58m_w48_pac_source1_mh40` |
| chain shape | `40 x 48` |
| finite draws | `1920/1920` |
| finite log posterior values | `40/40` |
| accepted draws | `38/40` |
| acceptance ratio | `95%` |
| mechanics gate | pass |

The singular/marginal-density warnings in the MH40 logs remain explanatory
only. MH40 is a tiny mechanics check, not posterior validity.

## D58-N Source-PAC Active Retests

D58-N asked whether the source-`pac=1.0` bridge unlocks any of the six missing
active dimensions. It did not.

| parameter | variant | command result | finite/PD result | key localization |
| --- | --- | --- | --- | --- |
| `phi_y` | `d58n_phiy_m4cov` | rc `0`, `163.821s` | fail: `hh=2304/2401`, 97 nonfinite entries | `phi_y=0.0010000542`, lower-bound behavior |
| `LEV` | `d58n_lev_m4cov` | rc `0`, `443.598s` | fail: `hh=2401/2401`, min eigenvalue `-428.3779036453` | negative direction dominated by `LEV` and `mean_term_spread` |
| `rho_g` | `d58n_rhog_m4cov` | rc `0`, `788.321s` | fail: `hh=2401/2401`, min eigenvalue `-8.8165211580` | diffuse spread/utility direction; leave-one-out repairs include `mean_term_spread`, `psi`, `mean_spread`, `e_lk` |
| `theta` | `d58n_theta_m4cov` | rc `0`, `401.979s` | fail: `hh=2304/2401`, 97 nonfinite entries | `theta=0.9456770783`, nonfinite Hessian |
| `lamb_cbl` | `d58n_lcbl_m4cov` | rc `0`, `249.084s` | fail: `hh=2304/2401`, 97 nonfinite entries | `lamb_cbl=0.1000000045`, lower-bound behavior |
| `pac` | `d58n_pac_m4cov` | rc `0`, `363.397s` | fail: `hh=2304/2401`, 97 nonfinite entries | `pac=0.1000002641`, lower-bound behavior |

The first D58-N build used variant names too long for Dynare. That was a
runner-level artifact naming blocker and was repaired with short-name variants.
It is not counted as a model failure.

## Decision

| decision | status | reason |
| --- | --- | --- |
| Produce final full 54-parameter matched BGS model | blocked | every one-at-a-time active restoration still fails finite/PD from the current reduced bridges |
| Promote a reduced bridge as final BGS truth | rejected | both reduced bridges fix or omit scientifically material dimensions |
| Keep `d58k` as fit-best diagnostic bridge | accepted with limits | lowest objective among finite/PD reduced bridges and MH40 mechanics pass |
| Keep `d58m` as source-`pac` diagnostic bridge | accepted with limits | source `pac=1.0` finite/PD and MH40 mechanics pass, but higher objective |
| Continue blind optimizer branching inside D58 | stop | D58-M/D58-N safe nodes are exhausted; next work needs source/code repair hypotheses |

## Next Justified Work

The next block should be a source/code alignment repair package, not another
blind optimizer run. Highest-value targets:

```text
policy rule and phi_y mapping
LEV / mean_term_spread / spread normalization
lamb_cbl and pac prior-support translation
rho_g and theta timing/support review
```

## Non-Claims

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or QE/CBL headline claim is made.
