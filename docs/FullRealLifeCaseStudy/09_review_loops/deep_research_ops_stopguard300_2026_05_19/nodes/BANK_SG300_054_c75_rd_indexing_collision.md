# BANK-SG300-054: C.75 Deposit-Rate Indexing Collision

Date: 2026-05-19
Operation id: `OP-054`
Selected node: `CH-BANK-C75-OMEGA-RATIO-TRACE-04`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `node_execution`

## Research Question

Can the C.75 plus/minus fork be resolved by shifting the deposit-rate timing alone?

## Evidence

The banking appendix says deposit interest raised in period `t-1` is determined in period `t-1`,
whereas risky asset returns are realized at the beginning of period `t`. C.76 also places the
deposit repayment term on `rd_{t-1}`:

```text
... - R^d D r^d_{t-1} + R^d N n_{t-1} ...
```

The diagnostic branch follows the same lagged deposit object:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu);
```

## Collision

Timing alone explains why C.75 uses a lagged deposit object. It does not explain the sign if the
SDF identity is `Omega_t R^d_{t-1}=constant`. To rescue the rendered-plus sign, one needs an
additional convention change, such as:

- `omeg` is defined as the negative of the multiplier-ratio deviation;
- the displayed `r^d` object is already negated relative to the YAML `rd`;
- the pre-C.75 identity was itself transcribed with different timing or variable names;
- a TeX macro/source-generation path differs from the rendered PDF and YAML.

## Disposition

`CH-BANK-C75-RD-SIGN-CONVENTION-04` is partially pruned: timing is necessary, but not sufficient, as
a plus-sign rescue. The next discriminating child is a TeX/source or explicit definition witness for
`Omega` and `r^d`.
