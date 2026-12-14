# D118 Senior PI Readout

Date: 2026-06-27

D118 decides the active `lamb_cbl` lane after D117.

The decision is: do not put active `lamb_cbl` back into the next main posterior
protocol. Run the next longer posterior protocol on the usable restricted/fixed
candidate lane, and keep active `lamb_cbl` as a separate model-design problem.

Why: the paper makes `lambda_CBL` economically meaningful, but also reports a
low estimate and acknowledges special identification/measurement structure for
CBL. The local evidence repeatedly goes to the boundary: D64/D65/D66 found a
near-zero active mode with nonfinite Hessian behavior, and D115 profiles prefer
`1e-6` over both `0.149` and larger source/prior values. D89 also warns that
paper-zero CBL variants still have observation/state identification geometry.

This is not a claim that liquidity effects are zero. It is a lane-routing
decision: the main posterior lane can proceed with clear CBL nonclaims, while a
separate D120 model-design lane derives any future boundary-aware CBL repair
before runtime.

Next:

```text
D119_RESTRICTED_FIXED_LOW_LAMBCBL_LONGER_POSTERIOR_PROTOCOL
D120_ACTIVE_LAMBCBL_BOUNDARY_AWARE_OR_OBSERVATION_STATE_REPAIR_DERIVATION
```

No final BGS code/doc, posterior validity, full-54 truth, shock extraction, or
QE/CBL headline replication is claimed.
