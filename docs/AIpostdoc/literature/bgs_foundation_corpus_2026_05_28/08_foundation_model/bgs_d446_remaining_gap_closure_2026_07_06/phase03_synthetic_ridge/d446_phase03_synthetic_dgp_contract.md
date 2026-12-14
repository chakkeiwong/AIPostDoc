# D446 Phase 03 Synthetic DGP Contract

Date: 2026-07-06 HKT

## Target Surface

The validation target is the restricted active-lambda paper-shadow surface from
Phase 01 and Phase 02. Synthetic evidence from predecessor, no-CBL,
total-CBL, or unresolved full active-CBL/full-54 surfaces is not transferable.

## DGP And Validation Objects

The D446 Phase 03 contract uses the existing D296-D302 active-lambda synthetic
and ridge diagnostics as the current evidence base:

1. D296 zero-shock and nonzero generated-data pydsge-Dynare same-object
   likelihood parity.
2. D297 two-path local recovery/profile diagnostic.
3. D298 eight-path recovery reference distribution.
4. D299 profile-geometry classifier.
5. D300 longer-sample ridge persistence diagnostic.
6. D301 train/holdout identification validation.
7. D302 actual-data active-lambda ridge-alignment diagnostic.

## Predeclared Claim Levels

| Claim level | D446 status | Criterion |
| --- | --- | --- |
| Same-surface synthetic likelihood parity | positive closure | pydsge and Dynare evaluate the same generated-data likelihood object with negligible residuals. |
| Publication-grade known-truth recovery | true-blocked | bounded profile alternatives repeatedly beat the truth vector. |
| Ridge resolution | true-blocked with classification | ridge/profile geometry remains active; long samples shrink but do not eliminate it, and actual-data alignment is only partial. |

## No New Runtime Decision

No new runtime is launched in Phase 03 because the existing evidence already
answers the subplan's evidence contract. Running another similar bounded
synthetic path would not upgrade the claim level unless the validation standard
changed first. Changing the standard after seeing adverse diagnostics is
forbidden by the D446 evidence contract.

## Nonclaims

- No publication-grade known-truth recovery.
- No publication-grade posterior convergence.
- No final full-BGS validation.
- No exact OBC validation.
- No structural QE/CBL effect-size validation.
- No paper-error proof.
