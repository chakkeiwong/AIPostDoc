# Iteration 9 Branch Report: bgs-branch-iter09-obc-placeholder

Date: 2026-05-16T01:51:04+08:00

## Candidate World

source placeholder r=rn

## Diagnostics

- `analyze_model_source`: ok; two equations and two endogenous variables
- `inspect_timing`: ok; rn is classified as a state from rn(-1)
- `analyze_translation_gaps`: ok; all equations translatable
- `evaluate_residuals_interior`: ok; zero residuals at r=rn=1
- `evaluate_residuals_constrained`: ok diagnostic failure; residual 1.0 at r=0, rn=-1

## Interpretation

The source placeholder is a valid model-file witness for pydsge-style OBC syntax, but as a standalone Dynare-style equation it hides the constrained regime. It must be tagged as an OBC runtime placeholder, not treated as an ordinary unconstrained equality.

## Status

`placeholder_hides_constrained_regime_without_runtime`

## Claim Boundary

This branch is a diagnostic instrument. It is not a corrected BGS model, not pydsge runtime
validation, not Dynare solve readiness, not likelihood readiness, and not TFP readiness.
