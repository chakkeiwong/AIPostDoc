# D59 Six-Dimension Source/Code Witness

Date: 2026-06-21

## Source Files

| source_id | path | role |
| --- | --- | --- |
| `SRC-YAML-BGS-RNK-EXO` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml` | official BGS pydsge-style model witness |
| `SRC-PY-EST-SCRIPT` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py` | official/current pydsge estimation-script witness |
| `D58K-MOD` | `../bgs_d58_full_surface_convergence_debugging_2026_06_21/local_inputs/d58k_w48_lcbl_low_pac050_m4cov.mod` | fit-best reduced Dynare bridge |
| `D58M-MOD` | `../bgs_d58_full_surface_convergence_debugging_2026_06_21/local_inputs/d58m_w48_pac_source1_m4cov.mod` | source-`pac` reduced Dynare bridge |

The YAML is a source/code target witness, not an oracle. It gives the official
model surface and estimation priors, but prior BGS work found paper/code
ambiguities. D59 variants must therefore name the specific source/code fact
used and preserve nonclaims.

## Source Anchors By Blocked Dimension

| dimension | YAML/model anchors | calibration/prior anchors | D58 bridge anchors | D58 failure class |
| --- | --- | --- | --- | --- |
| `phi_y` | YAML policy rule line 139: `rn = rho*rn(-1) + (1-rho)*(phi_pi*Pi + phi_y*y_gap + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1))) + eps_r` | calibration line 259 `phi_y: 0.125`; prior line 330 `[normal,0.125,0.05]` | D58 bridge line 481 policy rule; active row quarantined at D58K/D58M line 700 | active restoration returns to lower bound and produces nonfinite Hessian |
| `LEV` | YAML leverage identity line 114; steady-state `N_Y` and `D_Y` lines 191-192 | calibration line 235 `LEV: 2.00`; prior line 368 `[normal,3.0,1.]` | D58 bridge line 430 leverage identity; active row quarantined at line 722 | finite non-PD direction dominated by `LEV`/`mean_term_spread` |
| `rho_g` | YAML government shock line 124: `g = rho_g*g(-1) + e_g + rho_gz*e_z` | calibration line 268 `rho_g: 0.8`; prior line 336 `[beta,0.5,0.20]`; `rho_gz` prior line 351 | D58 bridge line 448; active row quarantined at line 705 | finite but non-PD; weak direction not dominated by `rho_g`, but rescued by dropping spread rows in diagnostics |
| `theta` | YAML banker SDF line 64; old-bank net worth line 66; steady-state `N_O`, `OM`, `NU_CBL` lines 193, 197, 204 | calibration line 227 `theta: 0.95`; prior line 369 `[beta,0.95,0.05]` | D58 bridge lines 344, 347 and dynamic parafunc lines 225, 229, 236; row quarantined at line 723 | active restoration completes but has nonfinite Hessian |
| `lamb_cbl` | YAML bank loan-supply/incentive equation line 56; `NU_CBL` line 204; `cbl` process line 133 | calibration line 230 `lamb_cbl: 2`; prior line 370 `[gamma,3.0,3.0]` | D58 bridge line 332; active row quarantined at line 724 | active restoration returns to lower bound and has nonfinite Hessian; fixed low is compatible |
| `pac` | YAML household portfolio equations lines 34-35 | calibration line 244 `pac: 1`; prior line 367 `[gamma,2.0,4.0]` | D58 bridge lines 292, 295; row quarantined at line 721 comment zone | active restoration returns to lower bound and has nonfinite Hessian; fixed `0.50` and source `1.0` are compatible |

## Source/Code Issue Found In D59 Inspection

D58-J attempted source-spread fixed diagnostics:

```text
d58j_w48_pac050_term_source_m4cov
d58j_w48_pac050_spreads_source_m4cov
```

Those variants changed calibration assignments:

```text
mean_term_spread = 0.1975
mean_spread = 0.5739
```

but did not remove the corresponding rows from `estimated_params`:

```text
mean_term_spread,0.5,0.001,2,GAMMA_PDF,0.5,0.1;
mean_spread,0.5,-2,2,NORMAL_PDF,0.5,0.1;
```

The resulting mode files still estimated the spread means. For example,
`d58j_w48_pac050_term_source_m4cov_mode_inspection.json` reports:

```text
mean_term_spread = 1.1941732358560049
mean_spread = 0.26458149717847146
```

Thus D58 did not actually test a true source-calibrated spread freeze. This is
a source/code alignment issue, not a new blind optimizer branch.

## Prior-Transform / pydsge Compatibility Witness

The official/current pydsge estimation script calls:

```text
mod.prep_estim(N=350, seed=0, verbose=True, use_prior_transform=True)
p1 = mod.bptrans(p0, False)
```

The local BGS-tagged pydsge 0.1.0 source inspected in D59 shows
`prep_estim(..., **filterargs)` forwarding unknown keywords to filter
construction. Earlier D38 executable evidence found that the local historical
`bgs-pydsge-py38` lane rejects `use_prior_transform=True` because it is
forwarded to `TEnKF`; a compatibility retry without that keyword passed
pre-MCMC setup. A fresh D59 import probe also failed before inspection with a
numba caching error in `grgrlib`, so D59 relies on D38's already recorded
bounded pydsge setup evidence rather than re-repairing that environment.

D59 source inspection found no `bptrans` implementation in the installed
`pydsge` package tree, while `mcmc.py` and `modesearch.py` use raw
`prior_bounds` and raw `lprior` densities. Therefore active Dynare boundary
failures for `theta`, `pac`, and `lamb_cbl` should be treated as
Dynare-bridge diagnostics, not as proven pydsge posterior-surface failures.
This is a comparator-boundary warning, not a reason to stop source-backed
Dynare diagnostics.

## Immediate D59 Runtime Implication

The first legitimate D59 runtime family is:

```text
true-freeze source spread means -> retest LEV and rho_g active dimensions
```

because D58 Hessian diagnostics show:

| failed dimension | D58 localization |
| --- | --- |
| active `LEV` | dropping `LEV` or `mean_term_spread` repairs the principal submatrix |
| active `rho_g` | dropping `mean_term_spread`, `mean_spread`, `psi`, or `e_lk` repairs the principal submatrix |

This does not claim source-spread freezes are final. It only corrects an
unintended D58 test mismatch and asks whether the curvature blockers survive
when the source calibration is truly fixed.

## Nonclaims

No final BGS truth, posterior validity, convergence, pydsge-Dynare equivalence,
shock extraction readiness, counterfactual readiness, or QE/CBL headline claim
follows from this witness.
