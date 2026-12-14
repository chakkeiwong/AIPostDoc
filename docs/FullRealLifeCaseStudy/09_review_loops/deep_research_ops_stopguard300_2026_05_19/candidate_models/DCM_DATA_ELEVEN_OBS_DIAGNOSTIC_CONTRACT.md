# Documented Candidate Model: DCM-DATA-ELEVEN-OBS-DIAGNOSTIC-CONTRACT

Date: 2026-05-19
Operation id: `OP-023`
Source node: `CH-DATA-STATE-ORDER-OBS-MATRIX-01`
Target chapter: Data and measurement
Review target: `documented_candidate_model`
Status: `documented_candidate_model_pending_claude_review`

## Scope

This candidate documents the eleven-row diagnostic observation contract for the BGS YAML/data
frontier. It is a measurement-world candidate, not a production state-space or likelihood model.

## Equation / Observation Inventory

Inventory source:
`docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.

State-order source:
`docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_20_state_order_frontier_v2.md`.

## Assumptions, Timing, Units, Normalizations, Conventions, Closures

- Uses the YAML default observable vector as the diagnostic measurement target.
- Separates constants/intercepts from state/helper loadings.
- Treats growth rows as helper rows requiring current/lag state roles or pre-solved helpers.
- Treats lead/expectation rows as blocked until solved-state convention is explicit.
- Treats local final CSV evidence as local witness only, not raw-source parity.

## Contradiction Audit

No internal contradiction is known for the diagnostic observation contract. Production likelihood
readiness is blocked because solved-state order, helper expansion execution, raw parity, and
reference likelihood target are absent.

## Source/Witness Map

| Component | Witness |
| --- | --- |
| observation map | `DATA_DEEP_07_observation_map_candidate_packet.md` |
| state-order frontier | `DATA_DEEP_20_state_order_frontier_v2.md` |
| no-likelihood certificate | `DATA_DEEP_23_likelihood_no_promotion_v2.md` |
| data section boundary | `DATA_DEEP_24_data_section_boundary_v2.md` |

## Competing And Rejected Worlds

| World | Disposition |
| --- | --- |
| eleven-row diagnostic observation contract | documented candidate model |
| all CSV columns are default observables | rejected |
| observation map plus covariance implies likelihood readiness | rejected |
| production state-space model | blocked |
| raw-source/vintage parity world | blocked |

## `.mod` Disposition

Not a `.mod` candidate. It supplies a data-contract badge input to future `.mod` promotion. The
current badge is partial diagnostic only.

## Next-Test Ladder

1. Emit solved-state manifest from a trusted model representation.
2. Expand helper rows into state/loadings/lead-lag contracts.
3. Connect covariance policy to solved observation matrix.
4. Add raw-source/vintage parity manifest.
5. Define a reference likelihood target only after the previous gates pass.

## Falsification Or Pruning Rule

Demote this candidate if a later source or YAML audit shows the default observable vector is not the
intended measurement target, or if helper expansion contradicts the row classifications.

## Forbidden Claims

No production observation matrix, likelihood/filter readiness, raw-source parity, implementation
readiness, or TFP readiness.
