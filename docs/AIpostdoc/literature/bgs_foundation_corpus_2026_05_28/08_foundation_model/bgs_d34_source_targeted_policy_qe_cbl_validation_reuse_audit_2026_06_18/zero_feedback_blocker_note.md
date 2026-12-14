# D34 Zero-Feedback Blocker Note

Date: 2026-06-18

## Blocker

The BGS source appendix describes an endogenous QE extension in which QE asset
purchases respond at the ZLB to the gap between the actual constrained nominal
rate and the notional rate. The local source extract records this as Appendix I
rules for capital-asset purchases and government-bond purchases.

The stored benchmark YAML used by the current candidate family has the
corresponding feedback coefficients set to zero:

```text
phi_qeb : 0.
phi_qek : 0.
```

The YAML rules still contain the feedback terms, but when both coefficients are
zero, the endogenous response channel is inactive. Direct QE shocks can move
`eps_qe_b_GDP` and `eps_qe_k_GDP`; benchmark policy shocks cannot validate the
Appendix I endogenous QE feedback mechanism.

## D34 Verdict

```text
BLOCKED_BY_BENCHMARK_DEFAULT
ENDOGENOUS_QE_FEEDBACK_NOT_TESTED_IN_BENCHMARK_ZERO_FEEDBACK_RUNS
```

## Consequence For Debugging

D34 can reuse D21 to validate direct exogenous QE and CBL local measurement
behavior. It can reuse D23-D24 to validate local ZLB adapter clamp behavior for
covered diagnostic shocks. It cannot use any zero-feedback benchmark run to
claim that endogenous QE feedback, policy-QE interaction, or the paper's
Appendix I estimated policy extension has been validated.

An activated-scenario test with nonzero `phi_qeb` and/or `phi_qek` would require
a separate plan and a non-benchmark label.

