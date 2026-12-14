# L64 Source Timing Evidence Summary

Date: 2026-06-18

## L64-A Hypothesis

The L64-A planning branch is:

```text
OM * omeg_t
= -OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t)
```

The existing source timing package supports this as a plausible reconstruction:

- C.24 gives old-bank net worth as a payoff from assets and liabilities chosen
  at `t-1`, including deposit repayment at `t`.
- C.34 defines the banker SDF with the one-period household SDF
  `Lambda_t/Lambda_{t-1}` and a contemporaneous continuation bracket.
- The reconstructed C.75 deposit Euler identity is
  `(Lambda_t/Lambda_{t-1}) R^d_{t-1}=1`, whose log-linearization gives
  `hat(Lambda_t/Lambda_{t-1})=-rd_{t-1}`.
- C.37/YAML line 62 says `nu_n = omeg(+1)+rd`, which is coherent because
  shifting L64-A forward makes `omeg(+1)` inherit the current `rd_t` term.

This is why L64-A is planning-leading: it creates a timing-complement pattern
across lines 62, 64, and 66.

## L64-B Stress Branch

The L64-B printed-positive stress branch is:

```text
OM * omeg_t
= +OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t)
```

It is retained because the printed/PDF C.75 witness is layout-fragile and can
be read as positive. But existing derivation packets classify it as a stress
branch because it conflicts with the deposit-Euler reconstruction.

When shifted forward into `omeg(+1)`, L64-B makes:

```text
nu_n_t = omeg_{t+1} + rd_t
```

combine a positive `rd_t` inside `omeg(+1)` with the explicit positive `rd_t`
in `nu_n`. That loses the simple complement/cancellation pattern that makes
L64-A coherent.

## Status Before D17

The status before D17 was:

```text
L64A_PLANNING_LEADING_NOT_SOURCE_CERTIFIED
L64B_RETAINED_PRINTED_SOURCE_STRESS_BRANCH
L64C_RETAINED_FALLBACK_BOUNDARY
BREAK_L64_TIMING_REMAINS_UNRESOLVED_WITH_NO_RUNTIME_CERTIFICATE
```

D17 adds runtime-signature pressure, but it does not certify a branch.
