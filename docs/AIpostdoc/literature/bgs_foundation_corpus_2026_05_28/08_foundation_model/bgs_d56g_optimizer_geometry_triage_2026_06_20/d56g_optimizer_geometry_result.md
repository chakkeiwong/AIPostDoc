# D56G Optimizer Geometry Result

Date: 2026-06-20

Verdict:

```text
D56G_REDUCED_DYNAMIC_MODE_SAVED_WITH_LIMITS
D56G_REDUCED_DYNAMIC_COVARIANCE_FAILED_NONFINITE_HH
FULL_BGS_MODEL_STILL_NOT_READY
```

## Question

After D56F fixed dynamic parafunc recomputation but failed to save an optimized
mode under `mode_compute=5`, can a geometry-changing Dynare route make progress?

Answer: yes, partially. `mode_compute=4` on the reduced dynamic surface
produced a completed saved mode quickly. However, the covariance gate still
fails: the emitted Hessian/covariance artifact has nonfinite entries.

## Evidence Summary

| diagnostic | result | artifact |
| --- | --- | --- |
| Reduced dynamic `mode_compute=4, cova_compute=0` | Dynare exited 0 in `24.87` seconds and wrote `_mode.mat`. | `local_inputs/d56g_w50_m4c0/Output/d56g_w50_m4c0_mode.mat` |
| Saved mode inspection | `xparam1` is `50/50` finite; `fval=1067.6169532433007`; no `hh` because covariance was intentionally skipped. | `run/d56g_w50_m4c0_mode_inspection.tsv` |
| `mode_compute=0, cova_compute=1` from no-`hh` mode | Failed immediately with Dynare display/covariance shape error. | `run/d56g_w50_cov_stage_summary.tsv` |
| Reduced dynamic `mode_compute=4, cova_compute=1` from saved mode | Dynare exited 0 in `118.955` seconds and wrote `_mode.mat` containing `hh`. | `local_inputs/d56g_w50_m4cov/Output/d56g_w50_m4cov_mode.mat` |
| Covariance inspection | `xparam1` is `50/50` finite, but `hh` is only `2401/2500` finite with `99` nonfinite entries; finite covariance gate fails. | `run/d56g_w50_m4cov_mode_inspection.tsv` |
| Hessian nonfinite localization | The `99` nonfinite entries are exactly one full row/column pattern; culprit is `phi_y`, which is at its lower bound `0.001`. | local inspection of `d56g_w50_m4cov_mode.mat` |

## Interpretation

D56G changes the board. D56F showed that dynamic recomputation was executable
but `mode_compute=5` could not finish and save a mode. D56G shows that the
reduced dynamic surface can save a finite mode under `mode_compute=4`, so the
first blocker was partly optimizer-route-specific.

However, D56G does not make the model posterior-ready. The covariance/Hessian
remains unusable. The `mode_compute=4, cova_compute=1` artifact contains `hh`,
but `99` Hessian entries are nonfinite and the nonfinite rows/columns touch all
50 reduced-surface parameters. Direct row/column localization shows this is
one full bad row/column: `phi_y` is at its lower bound `0.001`, and its Hessian
row/column is nonfinite. The Dynare output also reports NaN standard errors
and NaN Laplace log data density.

## Usable Artifact With Limits

Reduced dynamic mode-save artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56g_optimizer_geometry_triage_2026_06_20/local_inputs/d56g_w50_m4c0/Output/d56g_w50_m4c0_mode.mat
```

Use only as a reduced-surface diagnostic start point. It is not full BGS
readiness and not covariance/posterior evidence.

## Blocked Artifact

Reduced dynamic covariance artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56g_optimizer_geometry_triage_2026_06_20/local_inputs/d56g_w50_m4cov/Output/d56g_w50_m4cov_mode.mat
```

This artifact fails the covariance gate because `hh_finite=2401/2500`.

## Non-Claims

- No usable finite positive-definite covariance.
- No full 52-parameter mode/covariance repair.
- No posterior validity or convergence.
- No short MH mechanics confirmation from D56G.
- No pydsge-Dynare equivalence, final BGS truth, parameter estimate, QE/CBL
  headline, shock extraction, or counterfactual.

## Next Legitimate Frontier

The next step should focus on covariance/Hessian repair rather than mode-save
repair:

```text
D56H_REDUCED_DYNAMIC_HESSIAN_COVARIANCE_REPAIR_OR_NO_POSTERIOR_CERTIFICATE
```

Possible bounded diagnostics:

- run a package-local `phi_y` freeze or reviewed lower-bound/tighter-prior
  diagnostic on the reduced dynamic surface;
- try a covariance regularization or prior-variance proposal only as mechanics
  scaffolding, clearly separated from posterior covariance evidence;
- test whether a smaller parameter subset or additional theoretically justified
  freeze identifies the flat covariance direction;
- if no finite/PD covariance can be produced, write a no-posterior certificate
  for the current candidate family.
