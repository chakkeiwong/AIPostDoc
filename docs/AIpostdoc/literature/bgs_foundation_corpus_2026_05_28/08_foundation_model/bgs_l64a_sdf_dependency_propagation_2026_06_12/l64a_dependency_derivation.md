# L64A Dependency Derivation

Date: 2026-06-12

Branch:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
```

Status:

```text
PLANNING_LEADING_NOT_SOURCE_CERTIFIED
```

## Banker SDF Row: NRP-015A

Start from:

```text
Omega_t =
  (Lambda_t / Lambda_{t-1})
  [(1 - theta) + theta (1 + mu_t) nu_{n,t}].
```

The one-period deposit Euler reconstruction for a non-contingent deposit payoff from `t-1` to `t`
is:

```text
(Lambda_t / Lambda_{t-1}) R^d_{t-1} = 1.
```

First-order log-linearization gives:

```text
hat(Lambda_t / Lambda_{t-1}) = -rd_{t-1}.
```

The bracket derivation in `continuation_bracket_full_derivation.md` gives:

```text
dB_t = theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t).
```

Therefore the L64A no-runtime planning row is:

```text
OM * omeg_t
= -OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t).
```

This matches local and official YAML line 64. It remains uncertified because printed C.75 retains a
positive-sign witness.

## Propagation To NRP-012: Shadow Value Of Capital Assets

Source/YAML structure:

```text
nu_k * NU_K
= betabar * OM * ((RK - R) * omeg(+1) + RK * rk(+1) - R * rd).
```

Substitute the L64A timing convention one period ahead:

```text
OM * omeg_{t+1}
= -OM * rd_t
 + theta * NU_N * ((1 + MU) * nu_{n,t+1} + MU * mu_{t+1}).
```

Then NRP-012 depends on the same current deposit return through two channels:

```text
direct channel: - betabar * OM * R * rd_t
SDF channel:    betabar * (RK - R) * [-OM * rd_t + bracket_{t+1}]
```

This does not create a timing contradiction. NRP-012 is a forward FOC written at `t` for payoffs
over `t` to `t+1`; the `omeg(+1)` term naturally contains `rd_t` when L64A is shifted forward.

## Propagation To NRP-013: Shadow Value Of Long Bonds

Source/YAML structure:

```text
nu_b * NU_B
= betabar * OM * ((RB - R) * omeg(+1) + RB * rb(+1) - R * rd).
```

With L64A shifted forward:

```text
OM * omeg_{t+1}
= -OM * rd_t
 + bracket_{t+1}.
```

The same timing result holds:

```text
direct channel: - betabar * OM * R * rd_t
SDF channel:    betabar * (RB - R) * [-OM * rd_t + bracket_{t+1}]
```

NRP-013 therefore remains coherent under L64A, subject to the same branch uncertainty as NRP-012.

## Propagation To NRP-014: Shadow Value Of Net Worth

Source/YAML structure:

```text
nu_n_t = omeg_{t+1} + rd_t.
```

Under L64A shifted forward:

```text
nu_n_t
= [-rd_t + bracket_{t+1} / OM] + rd_t
```

up to the local level/normalization convention. The deposit-rate pieces cancel in the simplified
unit-normalized reading. With full constants retained, the row is best read as a timing consistency
check rather than a new source certification: the current `rd_t` in NRP-014 is exactly the one that
appears as lagged `rd(-1)` inside `omeg(+1)`.

This is the strongest reason L64A remains coherent after dependency propagation. It explains why
YAML line 62 can contain current `rd` while YAML line 64 contains lagged `rd(-1)`.

## Check Against NRP-016: Old-Bank Net Worth Timing Context

NRP-016 is not an SDF FOC, but it is the adjacent timing check. YAML line 66 contains old-bank net
worth terms chosen at `t-1`, including:

```text
- R * D_Y * rd(-1)
```

This agrees with the same deposit-contract timing used in L64A: deposits raised in `t-1` repay at
`t`. NRP-016 also carries the separate `CBL_EXECUTABLE_CONVENTION_FLAG`; this package does not
resolve that executable scaling issue.

## Propagation Verdict

| row | L64A consequence | verdict |
| --- | --- | --- |
| `NRP-012` | `omeg(+1)` inherits `rd_t` through shifted L64A; current `rd` remains natural | `COHERENT_NO_RUNTIME` |
| `NRP-013` | same as NRP-012 for long-bond return | `COHERENT_NO_RUNTIME` |
| `NRP-014` | current `rd_t` offsets the shifted SDF deposit-return piece in the simple reading | `STRONG_TIMING_SUPPORT` |
| `NRP-015A` | negative lagged deposit row re-derived with bracket term | `PLANNING_LEADING_NOT_CERTIFIED` |
| `NRP-016` | lagged deposit repayment confirms timing context; CBL flag remains separate | `TIMING_CONSISTENT_WITH_SEPARATE_CBL_FLAG` |

## Non-Claims

```text
NO_BGS_CORRECTNESS
NO_BRANCH_TRUTH_CERTIFIED
NO_SINGLETON_BGS_MODEL
NO_MODEL_FILE_CREATED
NO_RUNTIME_VALIDATION
```
