# DATA-DEEP-08 Packet: State-Order No-Likelihood Certificate

Date: 2026-05-19
Operation id: `OP-042`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-STATE-ORDER-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation turns the missing solved-state order into an executable blocker rather than a vague
likelihood-readiness failure. The observation-map candidate is now available, but it cannot become a
state-space observation matrix until the model exposes an ordered solved-state vector and helper
variable expansion policy.

## Source Witnesses

- Observation-map candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.
- Lead diagnostic branch report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.
- Lead branch symbol table:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/extract_symbol_table.json`.
- Lead branch timing inspection:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/inspect_timing.json`.

## No-Likelihood Certificate

No likelihood/filter-readiness claim is admitted.

Reason:

```text
The run has a row-level observation-map candidate and diagnostic diagonal measurement covariance,
but lacks the ordered solved-state vector, transition system, shock covariance in solved-state
coordinates, and observation-row expansion into state columns.
```

The lead diagnostic branch report records source/timing smoke, not a solved transition system.

## Required State-Space Contract

| Required object | Why needed |
| --- | --- |
| ordered endogenous state vector | tells observation rows which columns exist |
| jump/state classification with solution output | source timing is not enough for Kalman filtering |
| helper expansion policy | maps `dy`, `dc`, `di`, `dw`, and `excessreturnkb` to solved variables |
| constants/intercepts policy | separates `trend`, `mean_l`, `mean_Pi`, and `mean_spread` from state loadings |
| lead/expectation treatment | `GZSpread` uses `rk(+1)` and `rb(+1)` through `excessreturnkb` |
| OBC regime state policy | required if constrained dynamics alter observation equations |
| measurement covariance candidate | already diagnostic, not production |
| reference likelihood target | required for promotion beyond contract drafting |

## Tool-Design Requirement

Owner MCP: `DynareMCP` plus future likelihood/state-space MCP.

Capability needed: `observation_matrix_contract_builder`.

Acceptance test:

Given a source model, observable block, and solved-state manifest, emit:

```text
observable_name,
measurement_expression,
constant_terms,
state_loadings,
lead_lag_resolution_status,
helper_expansion_status,
measurement_variance_status,
claim_limit
```

and return `likelihood_readiness=blocked` if any observable cannot be mapped into solved-state
columns.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| observation-map candidate | `admitted_diagnostic` |
| state-order blocker | `converted_to_schema_requirement` |
| production likelihood readiness | `rejected_current_evidence` |
| future tool acceptance test | `specified` |

## Chapter Readiness Delta

Data readiness improves to:

```text
observation_map_candidate_with_state_order_no_likelihood_certificate
```

This prevents the common overclaim that a CSV, observable block, and covariance policy are enough
for likelihood work.

