# D429 Phase 05 Result: Synthetic Recovery

Date: 2026-07-05 HKT

## Verdict

```text
D429_PHASE05_SYNTHETIC_RECOVERY_BLOCKED_BY_RIDGE_PROFILE_GEOMETRY
```

## Conclusion

Controlled synthetic recovery does not cleanly recover the retained restricted
surface in a way that would justify a publication-grade known-truth claim. The
synthetic evidence instead confirms that the active-lambda surface exhibits a
persistent ridge/profile geometry.

## Evidence Used

- D296 same-surface synthetic parity pass.
- D297 recovery/profile localizer.
- D298 recovery reference distribution.
- D299 profile geometry classifier.
- D384 ridge-aware posterior protocol.
- D385/D386 ridge diagnostics.

## What The Synthetic Evidence Says

1. D296 confirms pydsge and Dynare agree on the same restricted generated-data
   likelihood object.
2. D297 shows that on two nonzero synthetic paths, the best bounded profile
   winners beat the scale-consistent truth by up to `7.83905` posterior units.
3. D298 shows that across eight accepted active-lambda synthetic paths, all
   eight have bounded profile winners above `0.5` log units and three winners
   sit on the profile-grid boundary.
4. D299 classifies the geometry as combined theta-sigma ridge in `7/8` paths.

## Interpretation

This is not a pydsge-vs-Dynare mismatch story. It is a ridge/profile-geometry
story: the synthetic data repeatedly find alternative ridge winners rather than
cleanly locking onto the truth vector.

## Scientific Status

| item | status | note |
| --- | --- | --- |
| same-surface synthetic parity | passed | D296 remains valid |
| known-truth recovery | blocked | ridge/profile alternatives keep winning |
| posterior structure | ridge-consistent | D297-D299 reinforce D383-D386 |
| final full-BGS validation | not certified | this is a restricted-surface synthetic result |

## Nonclaims

This phase does not claim publication-grade known-truth recovery, final
full-BGS validation, exact OBC validation, structural QE/CBL effect-size
validation, or paper error.

## Phase 06 Handoff

Phase 06 may proceed with Appendix I, J, K, and L route classification. The
synthetic evidence above should be treated as a ridge-aware blocker input, not
as a recovery certificate.
