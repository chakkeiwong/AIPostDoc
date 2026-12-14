# BANK-SG300-052: C.75 Omega-Ratio Trace Packet

Date: 2026-05-19
Operation id: `OP-052`
Selected node: `CH-BANK-C75-OMEGA-RATIO-TRACE-04`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

Does the C.75 sign dispute depend on the same household multiplier ratio used in the banker value
recursion?

## Source Witnesses

The paper's banker value recursion defines the discount object through the household multiplier
ratio in C.23:

```text
V_t = max E_t beta (Lambda_{t+1}/Lambda_t) [(1-theta) N_{t+1} + theta V_{t+1}].
```

The same source neighborhood later states, immediately before C.75, that the linearized banker SDF
uses the risk-free identity:

```text
Acknowledging that (Lambda_t/Lambda_{t-1}) R^d_t = 1 ...
```

The extracted C.75 line then gives an SDF law with a lagged deposit-rate term, while the YAML and
diagnostic branch use the opposite sign:

```text
paper-rendered neighborhood:  Omega*Omega_hat_t = Omega*r^d_{t-1} + ...
YAML/iter07-b branch:         omeg*OM = -rd(-1)*OM + ...
```

## Trace Implication

The source trace links C.75 to a multiplier-ratio object, not to a free sign convention. If
`Omega_t` is the log deviation of `Lambda_t/Lambda_{t-1}`, and the deposit return is measured as the
return paid at the same settlement boundary, the identity implies the conditional sign:

```text
Omega_hat_t + r^d_{t-1} = 0
```

This strengthens the YAML-minus SDF world. It does not decide whether the paper's displayed plus
sign is a TeX/source error, an indexing mismatch, a deposit-rate convention change, or a different
Omega definition.

## Claim Delta

The C.75 branch now has a direct source path from C.23 and the pre-C.75 identity to the sign fork.
The surviving uncertainty is narrowed to definition/indexing/source-generation worlds.
