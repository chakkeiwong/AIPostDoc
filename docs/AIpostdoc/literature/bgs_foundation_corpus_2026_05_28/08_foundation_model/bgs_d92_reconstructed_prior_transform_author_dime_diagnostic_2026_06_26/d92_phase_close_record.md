# D92 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_DIAGNOSTIC_READY_WITH_LIMITS
```

D92 tested the closest remaining author-code delta after D91: a package-local
reconstructed prior-coordinate DIME diagnostic using installed `emcwrap`
transform primitives. It did not establish a final posterior protocol.

## What Changed

D92 reused the D91-compatible pydsge setup and confirmed three important facts:

1. The local pydsge object still does not expose native `bptrans`.
2. The installed `emcwrap.tools.get_prior` transform round-trips the D75-D
   mode with machine-precision error.
3. Two short transformed-coordinate DIME diagnostics can run cleanly with finite
   HDF backends.

The transformed runs were intentionally tiny:

- 32 transformed walkers,
- 12 DIME steps,
- two target variants:
  - no-Jacobian diagnostic target,
  - Jacobian-adjusted diagnostic target.

## Main Evidence

| item | result |
| --- | --- |
| native `bptrans` | absent in this local build |
| transform round trip | max abs error about `1.1e-16` |
| transformed DIME variants | 2 |
| HDF finite | yes for both variants |
| backend shape | `[12, 32, 45]` |
| log-prob finite | `384/384` for both variants |

## Interpretation

D92 says the transformed author lane is mechanically usable as a diagnostic
surface. It does not say the transformed target is the exact historical author
posterior, and it does not say the geometry is solved.

The smoke split-R-hat on the raw back-transformed chain remains high on the
main financial/root block, so the transformed lane is a useful continuation
surface, not a finished posterior.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No exact native author bptrans replication.
No pydsge-Dynare equivalence.
No final BGS truth.
```
