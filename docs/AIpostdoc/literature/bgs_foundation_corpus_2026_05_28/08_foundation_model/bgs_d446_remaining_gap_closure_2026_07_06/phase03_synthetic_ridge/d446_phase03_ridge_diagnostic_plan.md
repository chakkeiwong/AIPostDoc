# D446 Phase 03 Ridge Diagnostic Plan

Date: 2026-07-06 HKT

## Question

Does the restricted active-lambda surface pass clean known-truth synthetic
recovery, or do the synthetic and posterior diagnostics identify a genuine
ridge/profile blocker?

## Diagnostic Ladder

1. **Implementation parity check.** Use D296 generated-data likelihood parity
   to separate pydsge-Dynare mechanics from scientific recovery.
2. **Local recovery check.** Use D297 two-path profile winners to test whether
   truth is locally dominant.
3. **Reference-distribution check.** Use D298 eight accepted paths to test
   whether profile winners are systematic rather than a one-seed accident.
4. **Geometry classifier.** Use D299 to classify whether winners are isolated
   shock-scale issues or a combined theta/sigma ridge.
5. **Sample-length sensitivity.** Use D300 to test whether longer samples
   eliminate the ridge or only shrink it.
6. **Train/holdout check.** Use D301 to test whether ridge winners transfer to
   held-out data.
7. **Actual-data alignment check.** Use D302 to test whether synthetic ridge
   anchors map cleanly to actual-data posterior geometry.

## Promotion Logic

The selected-surface validation gap can close positively only for the narrow
implementation-parity object. It cannot close as clean known-truth recovery
unless truth dominates bounded profile alternatives and ridge diagnostics pass.

## Veto Conditions

- Likelihood parity alone is promoted to known-truth recovery.
- D297-D302 ridge evidence is ignored.
- Synthetic evidence is transferred to the unresolved full active-CBL/full-54
  surface.
- A new runtime is used to change the criterion after adverse evidence.

## Current Diagnostic Expectation

Based on D296-D302 and D429 Phase 05, the expected D446 status is:

```text
same_surface_parity_passes_but_known_truth_recovery_true_blocked_by_ridge_profile_geometry
```
