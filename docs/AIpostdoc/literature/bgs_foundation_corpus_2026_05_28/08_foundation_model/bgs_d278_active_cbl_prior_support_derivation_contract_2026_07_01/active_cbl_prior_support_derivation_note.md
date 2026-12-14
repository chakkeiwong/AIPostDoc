# D278 Active-CBL Prior/Support Derivation Note

Date: 2026-07-01

## Affine Mapping

Under the D131 audited calibration, the YAML-recursive total CBL incentive coefficient is

```text
tau_CBL = lambda_CBL + NU_CBL = a + b * lambda_CBL
```

with `a = 1.31490162051055` and `b = 1.01091539337121`.  The value of `lambda_CBL` that would make the total coefficient zero is `-1.3007039255042`.

Because the source prior on `lambda_CBL` is nonnegative, the pushforward total-coefficient support is not `[0, infinity)`.  It is

```text
[1.31490162051055, infinity)
```

This is the central obstacle.  A total coefficient with zero in its support is not equivalent to the source gamma prior on paper `lambda_CBL`; it is a model-change prior unless the project explicitly changes the scientific target.

## Contract Decisions

The boundary-aware direct-lambda contract remains plausible, but it still needs a specific boundary prior or support treatment.  The total-coefficient pushforward contract is algebraically clear, but it cannot represent zero total CBL effect under the source nonnegative lambda prior.  A total-coefficient contract with zero in support is therefore a declared model change.

D278 therefore does not authorize runtime yet.  It narrows the next decision to a scientific target choice: boundary-aware paper-shadow direct lambda, or total-coefficient model change.
