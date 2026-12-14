# D446 Phase 03 Ridge Resolution Or Blocker

Date: 2026-07-06 HKT

## Verdict

```text
D446_PHASE03_PARITY_POSITIVE_KNOWN_TRUTH_RECOVERY_TRUE_BLOCKED_BY_RIDGE
```

## Result

Phase 03 closes the selected-surface validation gap in two parts:

1. **Positive closure for same-surface synthetic likelihood parity.** D296
   shows that pydsge and Dynare evaluate the declared restricted active-lambda
   generated-data likelihood object with negligible residuals.
2. **True blocker for publication-grade known-truth recovery and ridge
   resolution.** D297-D302 show that bounded ridge/profile alternatives keep
   beating the truth vector or transfer to held-out data often enough that the
   ridge cannot be ignored.

## Why This Is Not A Software-Mismatch Story

D296 has a worst absolute pydsge-Dynare likelihood residual of about
`3.83e-11`. That rules out a simple generated-data likelihood-object mismatch
as the leading explanation for the recovery failure on the declared restricted
surface.

The remaining problem is scientific identification. In D297, two nonzero
synthetic paths already have profile winners that beat the scale-consistent
truth. In D298, all eight accepted paths have material profile winners. In
D299, seven of eight paths classify as a combined theta/sigma ridge. D300 shows
the ridge shrinks in longer samples but remains present. D301 shows first-half
ridge winners improve holdout likelihood in three of four paths. D302 then
warns that actual-data alignment is only partial, so the synthetic ridge cannot
be overpromoted into a complete actual-data posterior explanation.

## Claim Allowed In The Report

D446 may claim:

```text
The retained restricted active-lambda surface has strong generated-data
pydsge-Dynare likelihood parity, but clean known-truth recovery is blocked by a
theta/shock-variance ridge/profile geometry.
```

D446 must not claim:

```text
The retained restricted active-lambda surface has publication-grade
known-truth recovery or final full-BGS validation.
```

## Falsifiers / Upgrade Paths

This blocker would be reopened by:

1. a source-backed final surface revision that removes the ridge without
   breaking pydsge-Dynare parity;
2. a predeclared reduced-functional validation target whose invariant is
   insensitive to the ridge;
3. synthetic and actual-data diagnostics showing truth dominance or ridge-start
   collapse across separated starts;
4. a reviewed explanation that the ridge is an accepted equivalence class
   rather than a blocker for the specific report claim being made.

## Phase 04 Handoff

Fresh-student regeneration work may use the retained restricted surface and the
accepted OBC approximation boundary, but it must label counterfactual
quantities as accepted-approximation or author-route reconstruction evidence.
It must not use D296 parity or D297-D302 ridge diagnostics as final full-BGS
validation.

## Nonclaims

- No publication-grade known-truth recovery.
- No publication-grade posterior convergence.
- No final full-BGS validation.
- No exact OBC validation.
- No structural QE/CBL effect-size validation.
- No paper-error proof.
