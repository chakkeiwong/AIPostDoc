# Continuation Bracket Full Derivation

Date: 2026-06-12

## Target

The prior first-expansion packet inherited the bracket term:

```text
theta * NU_N * ((1 + MU) * nu_n + MU * mu)
```

This file re-derives that term from the C.34 continuation bracket under the local scaled-deviation
convention used by the BGS YAML witness.

## Bracket Definition

Let the bracket in C.34 be:

```text
B_t = (1 - theta) + theta (1 + mu_t) nu_{n,t}.
```

Use steady-state values:

```text
mu_t = MU
nu_{n,t} = NU_N
```

and local scaled deviations:

```text
mu_t = MU * (1 + mu_tilde_t)
nu_{n,t} = NU_N * (1 + nu_n_tilde_t)
```

The local YAML names the deviations `mu` and `nu_n`, so below:

```text
mu = mu_tilde_t
nu_n = nu_n_tilde_t
```

## First-Order Expansion

Substitute the scaled deviations into the nonlinear product:

```text
(1 + mu_t) nu_{n,t}
= (1 + MU * (1 + mu)) * NU_N * (1 + nu_n)
= (1 + MU + MU * mu) * NU_N * (1 + nu_n).
```

Keeping only first-order terms:

```text
(1 + mu_t) nu_{n,t}
= NU_N * [(1 + MU) + (1 + MU) * nu_n + MU * mu] + higher_order_terms.
```

Therefore:

```text
B_t
= (1 - theta)
 + theta * NU_N * (1 + MU)
 + theta * NU_N * [(1 + MU) * nu_n + MU * mu]
 + higher_order_terms.
```

The steady-state bracket is:

```text
B = (1 - theta) + theta * NU_N * (1 + MU).
```

The first-order deviation in the bracket, in level-times-linearized units, is:

```text
dB_t = theta * NU_N * [(1 + MU) * nu_n + MU * mu].
```

This is the YAML bracket term:

```text
theta*NU_N*((1+MU)*nu_n + MU*mu)
```

## Relation To The Full Banker SDF

C.34 has the schematic product:

```text
Omega_t = H_t * B_t,
H_t = Lambda_t / Lambda_{t-1}.
```

At first order:

```text
Omega_hat_level_t = OM * H_hat_t + dB_t
```

under the local normalization where the product steady-state scale is represented by `OM` and the
bracket contribution is carried in level-deviation units. The household SDF piece is supplied by
the deposit Euler reconstruction:

```text
H_hat_t = -rd_{t-1}
```

so the L64A row is:

```text
OM * omeg_t
= -OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t).
```

## What This Derivation Does Not Prove

This derivation proves only the algebraic bracket contribution under the local scaled-deviation
convention. It does not prove that the printed C.75 sign is a typo. It also does not certify that
the YAML implementation is executable, correct, or ready for runtime.

## Verdict

```text
CONTINUATION_BRACKET_TERM_REDERIVED
BRACKET_TERM_MATCHES_YAML_LINE64_UNDER_LOCAL_SCALED_DEVIATION_CONVENTION
C75_SIGN_CONFLICT_REMAINS_UNRESOLVED
```
