# Phase 10a Trial-2 TFP/Likelihood Contract Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence | Limit |
| --- | --- | --- | --- | --- |
| `TFP-P1` | TFP/readiness can be discussed as a contract before implementation. | `proved_by_plan_governance` | Phase 7/8 subplans | no runtime claim |
| `TFP-P2` | Production likelihood readiness is not admitted. | `proved_by_gate_absence` | TFP dossier/admission decision; data and Dynare package limits | future branch may pass gates |
| `TFP-P3` | Final CSV and diagnostic `.mod` files are insufficient for real-data likelihood. | `proved_by_gate_logic` | accepted measurement and Dynare packages | not a claim that future likelihood is impossible |
| `TFP-P4` | Posterior/HMC work is out of scope until fixed-parameter parity gates exist. | `proved_by_ladder_logic` | Phase 7/8 governance | no posterior claim |
| `TFP-P5` | Contract-only TFP planning is safe and useful. | `proved_by_research_logic` | assumption-node and gate ladder | must remain exploratory |

## Proof Sketch For `TFP-P3`

A real-data likelihood requires a transition law and measurement law:

```text
x_t = f_theta(x_{t-1}, epsilon_t),
y_t = h_theta(x_t, eta_t),
```

plus distributions for shocks and measurement errors, data ordering, missingness treatment, and a
fixed parameter vector. The final CSV supplies observed rows and columns but not `f_theta`,
`h_theta`, covariance matrices, state ordering, or parameter values. Diagnostic `.mod` files supply
branch source surfaces but not admitted steady-state, determinacy, or state-space transition
objects. Therefore final CSV plus diagnostic `.mod` files are insufficient for production
likelihood.

## Proof Sketch For `TFP-P4`

Posterior/HMC inference depends on repeated evaluation of a trusted likelihood or posterior kernel.
If the fixed-parameter likelihood has no admitted parity target, then HMC diagnostics would conflate
model reconstruction errors, data-contract errors, likelihood implementation errors, and sampler
tuning. Therefore posterior/HMC work must remain out of scope until fixed-parameter gates exist.

## Tool-Design Requirement

Future DynareMCP/TFP tooling should generate a readiness matrix before code:

- model branch ID;
- state order;
- shock order and covariance;
- observable order;
- measurement covariance;
- missingness policy;
- parameter vector;
- reference backend/status;
- allowed diagnostic level.

