# D58-J LEV And Spread Result

Date: 2026-06-21

## Verdict

```text
ACTIVE_LEV_UNRESOLVED_FIXED_PAC050_W48_SURFACE_CONFIRMED
```

D58-J did not restore active `LEV`. It did confirm that the fixed-`pac=0.50`
reduced W48 surface remains finite/PD under the planned LEV/spread classifier
variants.

## Diagnostic Results

| variant | active count | result | interpretation |
| --- | --- | --- | --- |
| `d58j_w49_pac050_unfreeze_lev_m4cov` | 49 | fail: finite but non-PD, min eigenvalue `-20.8365873811` | active `LEV` remains a leverage/term-spread curvature blocker; weak direction dominated by `LEV` and `mean_term_spread` |
| `d58j_w48_pac050_lev_source2_m4cov` | 48 | fail: 95 nonfinite Hessian entries | forcing `LEV=2.0` source calibration from this start worsens covariance behavior |
| `d58j_w48_pac050_term_source_m4cov` | 48 | pass: `hh=2304/2304`, Cholesky pass, min eigenvalue `0.7181005796` | confirms the fixed-`pac=0.50` reduced surface is stable |
| `d58j_w48_pac050_spreads_source_m4cov` | 48 | pass: same mode and Hessian as term-source variant | classifier confirmation; not a distinct optimum |

The two passing spread classifier branches land exactly on the same active
parameter vector as `d58i_w48_pac_fixed050_m4cov`. Their role is confirmation,
not a new promoted model.

## Tiny Mechanics

The finite/PD `d58j_w48_pac050_term_source_m4cov` surface was consumed by a
bounded 40-draw mechanics run:

| diagnostic | result |
| --- | --- |
| variant | `d58j_w48_pac050_term_source_mh40` |
| chain shape | `40 x 48` |
| finite draws | `1920/1920` |
| finite log posterior values | `40/40` |
| accepted draws | `38/40` |
| acceptance ratio | `95%` |
| mechanics gate | pass |

The modified harmonic mean warning remains explanatory only for MH40.

## Next Node

D58-J left two independently passing reduced financial surfaces:

```text
d58_w48_ablate_lcbl_m4cov: lamb_cbl fixed low, pac=1
d58i_w48_pac_fixed050_m4cov: pac fixed 0.50, lamb_cbl=2
```

The justified successor was D58-K: test whether those two reduced repairs are
compatible on one W48 surface and whether that consolidated base unlocks active
`lamb_cbl` or active `pac`.

## Non-Claims

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or final parameter estimate is claimed.
