# D90 Node 001: D75-D Restricted Posterior Protocol

## Verdict

```text
D90_B2_FINITE_TARGET_ACCEPTANCE_BUT_POSTERIOR_DIAGNOSTIC_GATE_BLOCKED
```

## Scope

This node tests the D80 Option B restricted posterior protocol for D75-D after
D89 returned from H2/H3 sampler branching. It is restricted to the 45-row
D75-D candidate with fixed/profiled `lamb_cbl=0.149`.

## Main Evidence

| item | value |
| --- | --- |
| D76 objective gate | D75D_OBJECTIVE_ACCOUNTING_NEAR_D73_D74_BRIDGE / pass=True |
| latest stage | b2 |
| latest stem | d900335_b2_d75d_j0p2 |
| finite chain gate | True |
| acceptance proxy range | 0.3630827383452331 to 0.37277754444911104 |
| max split R-hat | 1.7361393122003401 |
| R-hat > 1.1 count | 11 |
| ESS min | 215.55183532131394 |

## Nonclaims

No active `lamb_cbl` posterior, no full 54-row BGS model, no H2/H3 model
selection, no pydsge-Dynare equivalence, no shock extraction, no
counterfactual readiness, no QE/CBL headline replication, and no final unique
BGS truth claim.
