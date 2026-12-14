# D58 Senior PI Readout

Date: 2026-06-21

## Bottom Line

D58 did not produce a final fully matched BGS model. It did produce a precise
package-local reduced bridge set and a clean active-parameter blocker map.
This readout supersedes the earlier D58-L close; D58-M and D58-N were run
because safe in-contract nodes remained after the premature close.

The current result is:

```text
full_54_surface = blocked
fit_best_reduced_surface = d58k_w48_lcbl_low_pac050_m4cov
source_pac_reduced_surface = d58m_w48_pac_source1_m4cov
```

## Current Code Artifacts

Use these only as diagnostic reduced Dynare surfaces:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d58_full_surface_convergence_debugging_2026_06_21/local_inputs/d58k_w48_lcbl_low_pac050_m4cov.mod

docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d58_full_surface_convergence_debugging_2026_06_21/local_inputs/d58m_w48_pac_source1_m4cov.mod
```

Evidence:

| check | `d58k_w48_lcbl_low_pac050_m4cov` | `d58m_w48_pac_source1_m4cov` |
| --- | --- | --- |
| role | lowest-objective reduced bridge | source-`pac` reduced bridge |
| active parameters | 48 | 48 |
| fixed financial values | `lamb_cbl=0.1000000047150561`, `pac=0.50` | `lamb_cbl=0.1000000047150561`, `pac=1.0` |
| mode vector | `48/48` finite | `48/48` finite |
| Hessian/covariance | `2304/2304` finite | `2304/2304` finite |
| Cholesky | pass | pass |
| min Hessian eigenvalue | `0.7180966774` | `0.6728457188` |
| objective | `1034.2685315505` | `1043.7962509080` |
| tiny mechanics | 40 by 48 finite draws, 40 finite log posterior values, 38 accepted | 40 by 48 finite draws, 40 finite log posterior values, 38 accepted |

`d58m_w48_pac_source1_m4cov` is numerically identical to the earlier
`d58_w48_ablate_lcbl_m4cov`; D58-M revalidated it as the source-`pac` bridge
and added the missing MH40 tiny mechanics check.

## What We Learned

The six missing pydsge-prior parameters are not a harmless bookkeeping gap.
One-by-one restoration shows:

| parameter | status |
| --- | --- |
| `phi_y` | active restoration returns to lower bound and creates nonfinite Hessian |
| `LEV` | active restoration creates one finite negative Hessian direction dominated by leverage |
| `rho_g` | active restoration produces a mode, but covariance is non-PD |
| `lamb_cbl` | active restoration returns to lower bound and creates nonfinite Hessian |
| `theta` | active restoration creates nonfinite Hessian |
| `pac` | active restoration returns to lower bound and creates nonfinite Hessian |

The useful update from D58-I through D58-K is:

```text
lamb_cbl fixed low and pac fixed at 0.50 are compatible on one W48 surface.
active lamb_cbl and active pac remain blocked even on that consolidated base.
```

The useful update from D58-M through D58-N is:

```text
pac can be fixed at its source calibration pac=1.0 on the low-lamb_cbl W48 bridge.
that source-pac bridge passes finite/PD and MH40 tiny mechanics.
it does not unlock active phi_y, LEV, rho_g, theta, lamb_cbl, or pac.
```

## What Not To Claim

Do not claim posterior validity, convergence, full BGS replication,
pydsge-Dynare equivalence, shock extraction readiness, counterfactual
readiness, or final parameter estimates.

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or QE/CBL headline claim is made.

## Remaining Blocker Map

| parameter | current D58 status |
| --- | --- |
| `phi_y` | lower-bound nonfinite Hessian, still fails from the consolidated and source-`pac` bases |
| `LEV` | finite but non-PD, weak direction dominated by `LEV`/`mean_term_spread`; persists from source-`pac` base |
| `rho_g` | non-PD or nonfinite Hessian depending on bridge; finite but non-PD from source-`pac` base |
| `lamb_cbl` | lower-bound nonfinite Hessian when active; works only as fixed diagnostic value |
| `theta` | nonfinite Hessian from the consolidated and source-`pac` bases |
| `pac` | lower-bound nonfinite Hessian when active; works only as fixed diagnostic value |

## Next Scientific Debug Direction

The next productive block is not another blind optimizer run. It is a
source/code alignment repair package for the six blocked dimensions, starting
with:

```text
policy rule / phi_y mapping
leverage-spread normalization / LEV
prior-support translation for lamb_cbl and pac
rho_g and theta timing/support review
```

The current reduced W48 bridges are usable for diagnostic code work only under
the non-claim boundary above. They are not final BGS replications.
