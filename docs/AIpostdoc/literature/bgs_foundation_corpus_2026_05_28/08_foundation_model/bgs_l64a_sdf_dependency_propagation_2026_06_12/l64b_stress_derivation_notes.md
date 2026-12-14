# L64B Stress Derivation Notes

Date: 2026-06-12

Branch:

```text
L64-B_PRINTED_C75_POSITIVE_RD_LAG
```

Status:

```text
RETAINED_PRINTED_SOURCE_STRESS_BRANCH
```

## Stress Row

The literal printed-positive branch would write the banker SDF row as:

```text
OM * omeg_t
= +OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t).
```

This preserves the visible C.75 positive-sign witness, but it conflicts with the reconstructed
deposit Euler identity:

```text
(Lambda_t / Lambda_{t-1}) R^d_{t-1} = 1
```

because that identity implies:

```text
hat(Lambda_t / Lambda_{t-1}) = -rd_{t-1}.
```

## Dependency Stress

If L64B is shifted one period forward into `omeg(+1)`, NRP-012 and NRP-013 inherit:

```text
OM * omeg_{t+1}
= +OM * rd_t + bracket_{t+1}.
```

Then the shadow-value rows contain a positive SDF deposit-rate channel and a negative direct
deposit-rate channel:

```text
NRP-012 stress:
  betabar * (RK - R) * [+OM * rd_t + bracket_{t+1}]
  - betabar * OM * R * rd_t

NRP-013 stress:
  betabar * (RB - R) * [+OM * rd_t + bracket_{t+1}]
  - betabar * OM * R * rd_t
```

This may be algebraically representable, but it is not the natural implication of the deposit Euler
identity used to explain C.34/C.75. It therefore remains a stress branch, not the planning-leading
branch.

## NRP-014 Stress

Under L64B shifted forward:

```text
nu_n_t = omeg_{t+1} + rd_t
```

would combine the direct `+rd_t` in NRP-014 with a positive `rd_t` inside `omeg(+1)`. That loses
the cancellation/timing-complement pattern that makes L64A coherent.

This is not a formal contradiction because the scaling constants and source typography remain
hazardous. It is a stress signal: accepting L64B would require an explicit source-generation,
normalization, or equation-side explanation that overrides the Euler reconstruction.

## NRP-016 Stress

NRP-016 still supports lagged deposit repayment. It does not by itself select a sign in the banker
SDF row, but it makes the deposit Euler reconstruction economically natural. L64B can survive only
as the printed-source stress branch unless stronger source evidence explains why the sign should be
positive in C.75.

## Verdict

```text
L64B_RETAINED_AS_PRINTED_SOURCE_STRESS_BRANCH
L64B_NOT_PROMOTED_AFTER_DEPENDENCY_PROPAGATION
L64B_REQUIRES_SOURCE_GENERATION_OR_NORMALIZATION_EXPLANATION_TO_OVERTURN_L64A
```
