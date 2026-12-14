# D429 Phase 04 Result: Posterior And Ridge Resolution

Date: 2026-07-05 HKT

## Verdict

```text
D429_PHASE04_RIDGE_AWARE_NONIDENTIFICATION_CERTIFICATE
```

## Conclusion

Posterior failure on the retained restricted active-lambda surface is best
classified as structural ridge / weak-identification behavior, not as a simple
pydsge-Dynare implementation mismatch.

## Evidence Used

- D383 preposterior nonidentification certificate.
- D384 ridge-aware bounded posterior protocol.
- D385 existing-chain ridge posterior diagnostic.
- D386 ridge-spread bounded posterior runtime.
- D302 actual-data active-lambda posterior ridge alignment.
- D301 train/holdout identification validation.
- D298/D299 ridge and profile diagnostics as summarized by D383/D384.

## Why This Is The Honest Reading

1. D296 already showed the retained restricted surface is mechanically matched
   across pydsge and Dynare on the declared generated-data likelihood object.
   So a simple implementation mismatch is not the best explanation.
2. D385 shows the existing chains can move along the ridge and are not just
   stuck because of a trivial coding defect.
3. D386 shows that when chains are launched from separated ridge locations,
   they remain substantially separated, with rough split R-hat about `3.82`.
4. D383/D384 already anticipated this and defined the ridge coordinate as
   theta up, sig_i down, sig_r down.
5. D302 alignment on actual-data anchors is only `2/4`, which is not enough to
   claim that the synthetic ridge has cleanly transferred to the actual-data
   posterior geometry.

## Posterior Status

| item | status | note |
| --- | --- | --- |
| implementation mismatch | not the leading explanation | D296 parity already passed |
| structural ridge / weak identification | live explanation | supported by D383-D386 |
| publication-grade convergence | blocked | bounded diagnostics do not collapse the ridge |
| final full-BGS surface authority | blocked | posterior evidence does not promote the surface |

## Nonclaims

This certificate does not claim publication-grade posterior convergence, final
BGS truth, exact OBC validation, structural QE/CBL effect-size validation, or
paper error.

## Phase 05 Handoff

Phase 05 may now test synthetic recovery on the same retained restricted
surface, but it must respect the ridge/nonidentification reading above.
