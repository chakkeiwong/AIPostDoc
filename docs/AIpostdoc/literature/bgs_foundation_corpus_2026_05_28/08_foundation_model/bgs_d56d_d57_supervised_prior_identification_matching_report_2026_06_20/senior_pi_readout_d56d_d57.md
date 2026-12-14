# Senior-PI Readout: D56D-D57

Date: 2026-06-20

## Verdict

```text
D57_FINAL_BLOCKED_REPORT_WITH_EXACT_NEXT_TASKS
```

We are not done. We do not have a final debugged BGS model or a matched
Dynare-pydsge posterior implementation.

But the run was useful. It moved the problem from vague debugging to two
specific blockers:

1. The D56-C Dynare real-mode covariance fails around `rho_g` and `lamb_cbl`.
2. The current Dynare bridge likely does not reproduce pydsge `parafunc`
   recomputation of derived parameters during estimation.

## What Improved

D56D built a concrete matching harness. It verified that the live D56-C Dynare
bridge and pydsge benchmark artifacts now match on:

```text
11/11 observable names
11/11 local data columns
187 observations in both local data copies
52 active Dynare estimated entries matching the D56-C mode parameter count
```

So the remaining issue is not a simple observable-column mismatch.

## Why The Model Is Still Blocked

D56-C produced a real mode, but the Hessian/covariance is not usable:

```text
xparam1 finite: 52/52
hh finite: 2500/2704
nonfinite Hessian rows/columns: rho_g, lamb_cbl
```

D56D tried package-local repair variants. The combined freeze and `rho_g` freeze
variants both reached finite final objective text, but both timed out before
writing a completed `_mode.mat`. That means they are debugging evidence, not a
passing covariance gate.

The bigger issue is the bridge itself: pydsge recomputes derived quantities in
its calibration/parafunc layer. The Dynare bridge appears to assign many of
those quantities once before estimation. If that is true, the Dynare likelihood
surface is not the pydsge likelihood surface.

## Next Correct Move

```text
D56E_PARAFUNC_DYNAMIC_RECOMPUTATION_BRIDGE
```

Build a package-local Dynare estimation bridge that recomputes derived pydsge
calibration quantities for each estimated parameter vector. Then rerun only the
bounded mode/covariance gate.

Do not run MCMC, shock extraction, or counterfactuals before this bridge passes
with a completed finite covariance artifact.
