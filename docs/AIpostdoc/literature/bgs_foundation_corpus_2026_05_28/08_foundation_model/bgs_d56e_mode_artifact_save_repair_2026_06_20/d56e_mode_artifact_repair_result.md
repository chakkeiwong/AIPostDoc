# D56E Mode Artifact Repair Result

Date: 2026-06-20

Verdict:

```text
D56E_REDUCED_SURFACE_MODE_ARTIFACT_FIXED_WITH_LIMITS
FULL_52_PARAMETER_MODE_COVARIANCE_STILL_BLOCKED
DYNARE_RECOMPUTED_MH_MODE_COVARIANCE_UNUSABLE
PARAFUNC_RECOMPUTATION_BRIDGE_STILL_REQUIRED
```

## Question

Can we fix the D56D/D56-C problem of having no usable `_mode.mat`?

Answer: yes, but only on the reduced 50-parameter diagnostic surface that
removes the two localized boundary contributors, `rho_g` and `lamb_cbl`. The
full 52-parameter covariance/Hessian problem is not fixed.

## Evidence Summary

| item | result | artifact |
| --- | --- | --- |
| Direct `cova_compute=0` mode-save attempt | Failed. Parser passed, but bounded Dynare mode run timed out and wrote no `_mode.mat`. | `run/d56e_mode_file_inspection.tsv`, `run/logs/d56e_mode_save_dynare_stdout.log`, `run/logs/d56e_mode_save_dynare_stderr.log` |
| Project D56-C mode to reduced surface | Passed with limits. Removed `rho_g` and `lamb_cbl`; projected mode has 50/50 finite `xparam1`, `hh` has 2500/2500 finite entries, and Cholesky passes. | `local_inputs/d56e_freeze_both_projected_mode/Output/d56e_freeze_both_projected_mode_mode.mat`, `run/d56e_projected_mode_inspection.tsv` |
| Tiny Dynare confirmation with `cova_compute=1` | Passed mechanics only. Dynare consumed the projected mode, exited 0, produced a 40-by-50 chain with 2000/2000 finite draws and 40/40 finite log posterior values, and accepted 24/40 draws. | `local_inputs/d56e_projected_mode_mh40/`, `run/d56e_projected_mh40_inspection.tsv` |
| Dynare-emitted `_mh_mode.mat` from the tiny confirmation | Not usable as covariance evidence. It has finite entries but is not Cholesky-positive; symmetrized minimum eigenvalue is negative and 13 eigenvalues are nonpositive. | `local_inputs/d56e_projected_mode_mh40/Output/d56e_projected_mode_mh40_mh_mode.mat`, `run/d56e_projected_mh40_inspection.tsv` |
| Tiny confirmation with `cova_compute=0` | Failed by design constraint. Parser passed, but Dynare refused to start MCMC because no Hessian/covariance was computed and no previous MCMC was available to load. | `run/d56e_projected_cova0_confirmation_summary.tsv`, `run/logs/d56e_projected_cova0_dynare_stdout.log`, `run/logs/d56e_projected_cova0_dynare_stderr.log` |

## Usable Artifact

Use this file only for reduced-surface diagnostic initialization:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56e_mode_artifact_save_repair_2026_06_20/local_inputs/d56e_freeze_both_projected_mode/Output/d56e_freeze_both_projected_mode_mode.mat
```

It contains:

```text
xparam1: 50 x 1, finite 50/50
hh:      50 x 50, finite 2500/2500, Cholesky pass
fval:    inherited from D56-C, 1065.4903948555555
removed parameters: rho_g, lamb_cbl
```

Do not use this artifact as a full BGS posterior mode. Its `fval` is inherited
from the full D56-C mode file, not re-optimized on the reduced surface.

## Interpretation

The immediate "no usable mode artifact" problem is fixed for a diagnostic
reduced surface: we now have a finite, Cholesky-positive `_mode.mat` that Dynare
can consume for a tiny mechanics run. This is useful because it confirms that
the boundary-localization diagnosis can be turned into an operational
initialization artifact.

The full 52-parameter problem remains blocked. D56-C still has finite mode
parameters but nonfinite Hessian entries, and D56D direct re-optimization
variants timed out without completed mode files. The two removed parameters are
not innocuous deletions for scientific inference: `rho_g` and `lamb_cbl` are
exactly the boundary rows implicated by D56-C/D56D.

The pydsge-Dynare bridge also remains uncertified because the current Dynare
bridge still appears to use fixed derived calibration quantities where pydsge
uses `parafunc` recomputation semantics.

## Non-Claims

- No full 52-parameter usable covariance.
- No posterior validity.
- No convergence.
- No valid marginal data density.
- No parameter-estimate claim.
- No pydsge-Dynare equivalence claim.
- No shock extraction, counterfactual, QE/CBL headline, branch truth, or final
  BGS model claim.

## Next Frontier

The next real blocker is not another blind optimizer run. It is:

```text
D56F_PARAFUNC_DYNAMIC_RECOMPUTATION_BRIDGE_AND_FULL_SURFACE_COVARIANCE_REPAIR
```

That frontier should create a package-local Dynare bridge that recomputes the
pydsge `parafunc`-derived quantities for each estimated parameter vector, then
rerun a bounded full-surface mode/covariance gate. If that fails, the final
report should state that only the reduced 50-parameter diagnostic mode is
currently usable.
