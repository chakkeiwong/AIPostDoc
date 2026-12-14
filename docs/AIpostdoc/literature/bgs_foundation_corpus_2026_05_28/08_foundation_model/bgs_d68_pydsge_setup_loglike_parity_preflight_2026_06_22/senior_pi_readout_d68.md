# D68 Senior PI Readout

Date: 2026-06-22

## Bottom Line

D68 is a useful pass, but not a final equivalence result.

Both current finite-family candidates now have package-local pydsge restricted
YAMLs that run:

- D63 restricted surface: 43 dimensions, finite `get_ll`, finite projected-mode
  `lprob`.
- D64 restricted surface: 43 dimensions, finite `get_ll`, finite projected-mode
  `lprob`.

This means D63/D64 are no longer Dynare-only candidate artifacts. We can now
ask a more serious cross-implementation question.

## What Not To Claim

Do not claim pydsge-Dynare parity, posterior validity, or final BGS truth.
D68 only proves the restricted pydsge surfaces are operational for bounded
setup/loglike diagnostics.

## Recommended Next Step

Run D69: decompose pydsge and Dynare objective components at the projected
Dynare modes. That is the shortest path to discovering whether the remaining
gap is just sign/scale/component accounting or a deeper implementation
difference.

