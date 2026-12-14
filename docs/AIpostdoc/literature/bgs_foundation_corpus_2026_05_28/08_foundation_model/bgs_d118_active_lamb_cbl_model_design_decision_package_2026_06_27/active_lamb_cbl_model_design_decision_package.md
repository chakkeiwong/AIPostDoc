# D118 Active `lamb_cbl` Model-Design Decision Package

Date: 2026-06-27

## Executive Decision

```text
D118_ACTIVE_LAMBCBL_DECISION_PACKAGE_ACCEPTS_RESTRICTED_MAIN_POSTERIOR_LANE_WITH_SEPARATE_MODEL_DESIGN_LANE
```

The next main posterior protocol should not estimate active `lamb_cbl` as an
ordinary interior parameter. It should proceed on the current finite
restricted/fixed-low candidate lane with explicit nonclaims.

Active `lamb_cbl` should remain open as a separate source-backed model-design
lane. That lane may later test a boundary-aware parameterization or a revised
CBL observation/state contract, but only after deriving it from source/code
evidence. It should not block the main restricted posterior protocol.

## Why This Is The Right Lane Split

BGS treats `lambda_CBL` as economically meaningful: it scales how liquidity
injections relax the bank incentive constraint. But BGS also says a zero value
means no liquidity effect, reports a low estimate, uses a zero-steady-state CBL
absolute-deviation term, and excludes `lambda_cbl` in a robustness setup where
the CBL balance-sheet processes are not independently identified.

The local reconstruction has now hit the same boundary from several directions:

| evidence | result |
| --- | --- |
| D64/D65/D66 Dynare evidence | low-support active `lamb_cbl` moved to about `1e-6` and failed covariance with a full nonfinite Hessian row/column |
| D115-B1 source geometry | active estimation collapsed near lower support; source channel is `(lamb_cbl+NU_CBL)*cbl` |
| D115-B2 profile | best conditional log kernel at `1e-6`; `0.149` is lower by about `0.74`; `1.0` lower by about `5.18` |
| D115-B6b shock-updated profile | best conditional log kernel at `1e-6`; `0.149` is lower by about `0.82`; `1.0` lower by about `5.71` |
| D89 H2/H3 audit | paper-zero CBL branches still show weak-identification/nonidentification when the CBL observation/state process remains active |
| D117 diagnostic repair | sampler-diagnostic contract repaired; active `lamb_cbl` still unrepaired |

This pattern does not prove liquidity effects are zero. It says that the current
source/YAML/reconstructed likelihood surface does not support treating
`lamb_cbl` as a regular interior active parameter in the next main posterior
protocol.

## Decision Table

| decision | status | consequence |
| --- | --- | --- |
| Admit active `lamb_cbl` to next main posterior protocol | REJECT | Current evidence supports boundary/weak identification, not a regular interior parameter. |
| Proceed with restricted/fixed-low main posterior lane | ACCEPT_WITH_LIMITS | The fixed/restricted lane can be used for the next longer posterior protocol, with explicit nonclaims about CBL effects and full-54 truth. |
| Keep active `lamb_cbl` alive as a separate model-design lane | ACCEPT | A later node may derive a boundary-aware or CBL observation-state repair from source/code evidence. |
| Use D117 repaired sampler diagnostics to claim posterior validity | REJECT | D117 is a preflight only; longer posterior protocol is still required. |
| Claim CBL/liquidity effects are zero | REJECT | Boundary evidence is identification/model-design evidence, not economic truth. |

## Required Next Nodes

### Main Lane

```text
D119_RESTRICTED_FIXED_LOW_LAMBCBL_LONGER_POSTERIOR_PROTOCOL
```

Purpose: run a longer posterior protocol for the selected usable restricted
candidate under the repaired D117 diagnostic contract.

Required nonclaims:

```text
no active lamb_cbl repair
no full-54 BGS truth
no QE/CBL headline replication
no shock extraction
no counterfactual readiness
```

### Separate Model-Design Lane

```text
D120_ACTIVE_LAMBCBL_BOUNDARY_AWARE_OR_OBSERVATION_STATE_REPAIR_DERIVATION
```

Purpose: derive, before runtime, whether a source-backed boundary-aware
parameterization or revised CBL observation/state contract exists. This node
should inspect:

- the zero-steady-state absolute-deviation CBL term in BGS Appendix C.71;
- the omission of the CBL shadow value from subsequent equilibrium dynamics;
- the YAML coupling through `(lamb_cbl+NU_CBL)*cbl`;
- the CBL observable and AR(1) process;
- the D89 H2/H3 warning that zeroing bank-effect rows does not remove the CBL
  observation/state identification problem.

Only if D120 finds a specific source-backed representation should a new active
`lamb_cbl` runtime branch be created.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No final BGS code.
No final BGS document.
No active lamb_cbl repair.
No fully active 54-parameter BGS model.
No proof that liquidity effects are zero.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth.
No source YAML/data/model edit.
```
