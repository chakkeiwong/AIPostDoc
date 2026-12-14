# C.24/C.34/C.37/C.75 Banker-SDF Timing Derivation

Date: 2026-06-07

Break:

```text
BREAK-L64-001
```

## Question

Does the source timing behind BGS C.75 support a lagged deposit-rate term in the linearized banker
SDF row, as encoded by YAML line 64?

## Source-Led Timing Audit

### 1. Deposit Repayment Is Predetermined In Old-Bank Net Worth

BGS C.24 gives old-bank net worth at time `t` as a survival-weighted payoff from assets and
liabilities chosen at `t-1`. In the text extract, the deposit repayment term is:

```text
- Rd_{t-1} D_{t-1}
```

The accompanying source sentence states that the interest rate on deposits raised in period `t-1`
is determined in that period, while risky asset returns are learned after shocks at the beginning of
period `t`.

Therefore the source timing for a deposit-rate payoff inside a time-`t` bank object is:

```text
time-(t-1) deposit contract
-> non-contingent repayment at t
-> linearized time-t bank payoff contains rd_{t-1}
```

This already supports lagging `rd` in a time-`t` old-bank net-worth equation. It does not by itself
prove the banker-SDF row, but it establishes the deposit-contract timing that C.75 must respect.

### 2. C.34 Defines Current Omega With A One-Period Household SDF

BGS C.34 defines:

```text
Omega_t =
  (Lambda_t / Lambda_{t-1})
  [(1 - theta) + theta (1 + mu_t) nu_{n,t}].
```

The timing is important. `Omega_t` is dated `t`, but it uses the household marginal-rate-of-
substitution ratio from `t-1` to `t`. Thus the time-`t` linearized banker SDF has two components:

```text
hat(Omega_t)
= hat(Lambda_t / Lambda_{t-1})
  + linearized continuation bracket at t.
```

The bracket component is contemporaneous in `mu_t` and `nu_{n,t}`. The household-SDF component is
the one-period discount factor that prices the predetermined deposit payoff from `t-1` to `t`.

### 3. Household Deposit Euler Identity Supplies The Lagged Rate Contribution

BGS C.75 appears to acknowledge an identity of the form:

```text
(Lambda_t / Lambda_{t-1}) Rd_{t-1} = 1
```

The PDF/text extraction around C.75 is fragmented. The economically coherent timing, by analogy to
C.24 and C.34, is that the deposit return clearing the household deposit Euler equation for payoffs
at `t` was chosen in `t-1`. However, because the printed/extracted C.75 row is layout-fragile, this
identity is treated as a reconstruction hypothesis rather than certified source text.

Log-linearizing the identity around steady state gives:

```text
hat(Lambda_t / Lambda_{t-1}) + rd_{t-1} = 0.
```

Therefore:

```text
hat(Lambda_t / Lambda_{t-1}) = - rd_{t-1}.
```

If `Omega` is the steady-state banker SDF and `omeg_t` is the linear deviation, the household-SDF
piece of the level-times-linearized row contributes:

```text
Omega * omeg_t includes - Omega * rd_{t-1}.
```

This is the timing and sign structure encoded in YAML line 64, but the step remains a
source-reconstruction hypothesis because C.75 itself is hazardous.

### 4. Continuation Bracket Linearization

The bracket in C.34 is:

```text
B_t = (1 - theta) + theta (1 + mu_t) nu_{n,t}.
```

Around steady state, the first-order change in the bracket is:

```text
dB_t = theta [ (1 + MU) d(nu_{n,t}) + NU_N d(mu_t) ],
```

where the local YAML convention stores scaled deviations as `NU_N*nu_n` and `MU*mu`. In the package
notation used by the existing BGS slices, this is written:

```text
theta * NU_N * ((1 + MU) * nu_n + MU * mu).
```

Combining the household-SDF piece and the bracket piece gives:

```text
OM * omeg_t
= - OM * rd_{t-1}
  + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t).
```

This is the same timing pattern as YAML line 64 under the reconstructed Euler-identity reading.

### 5. C.37 And Adjacent FOC Timing Are Consistent With This Result

BGS C.37 gives the net-worth shadow value:

```text
nu_{n,t} = beta E_t Omega_{t+1} Rd_t.
```

Linearizing this forward FOC gives the adjacent YAML row:

```text
nu_n = omeg(+1) + rd.
```

This is not a contradiction. It is the same one-period timing from the next-period perspective:

```text
current FOC at t for payoff at t+1 -> current rd in nu_n row
current Omega_t derived from payoff from t-1 to t -> lagged rd(-1) in omeg row
```

The non-hazardous source rows and YAML therefore make the following dating pattern plausible:

```text
C.37 / YAML line 62: forward FOC uses rd_t
C.34-C.75 / YAML line 64: current SDF uses rd_{t-1}
C.24-C.76 / YAML line 66: old-bank net worth uses rd_{t-1}
```

## Printed C.75 Hazard

The source/PDF layout around C.75 is difficult: the rendered text line ordering places the lagged
deposit term before the equality line, and the printed equation can be read as containing a positive
`Omega r^d_{t-1}` term unless the Euler-identity substitution is reconstructed.

The derivation above treats the source sentence "acknowledging that ..." plus C.34 as the controlling
logic. Under that logic, the `rd_{t-1}` contribution enters with a negative sign on the right-hand
side when the equation is written as `OM*omeg_t = ...`.

This package therefore records:

```text
PRINTED_C75_SIGN_OR_LAYOUT_HAZARD
```

not:

```text
BGS_C75_FULLY_CLEAN
```

## Review-Adjusted Derivation Verdict

```text
YAML_LINE64_RD_LAG_PLAUSIBLE_FROM_C24_C34_C37_AND_YAML_CONTEXT
YAML_LINE64_NEGATIVE_RD_LAG_NOT_CERTIFIED_BY_HAZARDOUS_C75
C75_PRINTED_OR_EXTRACTED_SIGN_LAYOUT_HAZARD_RECORDED
BREAK_L64_TIMING_REMAINS_UNRESOLVED_WITH_NO_RUNTIME_CERTIFICATE
NO_RUNTIME_OR_SINGLETON_MODEL_CLAIM
```

The result should keep `BREAK-L64-001` unresolved while improving the explanation of the leading
`rd(-1)` hypothesis:

```text
BREAK_L64_RD_LAG_PLAUSIBLE_NOT_CERTIFIED
```
