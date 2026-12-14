# BANK-SG300-053: Conditional C.75 SDF Sign Derivation

Date: 2026-05-19
Operation id: `OP-053`
Selected node: `CH-BANK-C75-OMEGA-RATIO-TRACE-04`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

What can be derived about the sign on the lagged deposit-rate term without a TeX source file?

## Derivation

Let the gross risk-free/deposit return paid over the period ending at `t` be `R^d_{t-1}` and let the
banker discount ratio be

```text
Omega_t = Lambda_t / Lambda_{t-1}.
```

The source-neighborhood identity is the Euler/risk-free condition:

```text
Omega_t R^d_{t-1} = constant.
```

Loglinearizing around a steady state gives

```text
hat(Omega_t) + hat(R^d_{t-1}) = 0.
```

Therefore the conditional first-order SDF component is

```text
hat(Omega_t) = - r^d_{t-1}.
```

If the paper's C.75 plus sign is interpreted with the same `Omega_t` and the same lagged deposit
return, it differs from the conditional SDF component by `2*Omega*r^d_{t-1}`. MathDevMCP certified
the arithmetic identity:

```text
OM*(-rd_lag) - OM*rd_lag = -2*OM*rd_lag.
```

## Claim Limits

This is a conditional derivation, not a final paper-error claim. It assumes the C.75 `Omega_t` and
`r^d_{t-1}` objects share the settlement convention described above. A different author convention
or source-level macro could still explain the displayed plus sign.

## Claim Delta

The YAML-minus world is upgraded from "implementation-preferred" to "conditioned on the stated
risk-free identity." The rendered-plus world survives only with an explicit convention-changing
hypothesis.
