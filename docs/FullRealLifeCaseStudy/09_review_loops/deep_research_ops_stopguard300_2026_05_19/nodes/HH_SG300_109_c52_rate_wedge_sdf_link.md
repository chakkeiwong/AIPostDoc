# HH-SG300-109: C.52 Rate-Wedge SDF Link

Date: 2026-05-20
Operation id: `OP-109`
Selected node: `CH-HH-C52-MULTIPLIER-DERIVATION-03`
Primary node: `HH-SG300-C52`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

How does C.52 connect to the banking SDF/deposit-rate convention?

## Link

C.3 is the deposit Euler equation. C.52's rate term uses:

```text
r_t - E_t pi_{t+1} + v_{u,t}
```

C.53-C.54 and YAML map this to the real deposit return:

```text
rd = rr + u
rr = r - Pi(+1)
```

This matters for banking because the same deposit-return object enters C.74-C.76 and the C.75 SDF
fork.

## Claim Delta

The household/banking bridge is strengthened at the deposit-rate object level. It still does not
complete the full multiplier derivation or final C.75 adjudication.
