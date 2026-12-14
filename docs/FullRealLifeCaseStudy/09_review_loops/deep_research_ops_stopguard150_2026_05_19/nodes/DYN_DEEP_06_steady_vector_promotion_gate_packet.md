# DYN-DEEP-06 Packet: Steady-Vector Promotion Gate

Date: 2026-05-19
Operation id: `OP-043`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-STEADY-VECTOR-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation sharpens the steady-state blocker for the diagnostic `.mod` portfolio. Existing
branches can pass source/timing/residual smoke at placeholder values, but that is not an admitted
source-calibrated steady vector. A source-calibrated branch requires a steady-vector object tied to
YAML `parafunc`, closure assumptions, OBC semantics, and measurement/data claim limits.

No new `.mod` file is created.

## Source Witnesses

- Lead branch report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.
- Materialized-branch no-mod certificate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_03_materialized_branch_no_mod_certificate.md`.
- YAML dependency graph:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_04_parafunc_dependency_graph_packet.md`.
- Materializer preflight:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_05_materializer_preflight_coverage_packet.md`.
- Observation-map candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.

## Steady-Vector Gate

| Badge | Current status | Promotion implication |
| --- | --- | --- |
| parse/count/timing smoke | `available_for_iter07_b` | diagnostic only |
| zero-placeholder residual smoke | `available_with_limitations` | not a source-calibrated steady state |
| YAML parameter-function materialization | `specified_not_implemented` | required before source-calibrated branch |
| steady vector in source-calibrated units | `absent` | blocks residual/steady promotion |
| OBC steady regime declaration | `absent` | blocks constrained model promotion |
| data/observation contract | `diagnostic_candidate_only` | blocks likelihood promotion |
| determinacy | `not_attempted` | not allowed before honest branch/steady vector |

## No-Mod Decision

Status:

```text
no_mod_continue_steady_vector_gate_first
```

Creating a new `.mod` candidate now would mostly rename the same unresolved steady-state and OBC
issues. The next honest diagnostic artifact is a machine-readable steady-vector candidate or
certificate, not a new branch file.

## Required Steady-Vector Candidate Schema

```text
branch_id,
hypothesis_world,
parameter_source,
parafunc_materialization_hash,
endogenous_variable,
steady_value,
source_formula_or_normalization,
zero_deviation_status,
absolute_level_status,
OBC_regime_assumption,
data_observable_implication,
residual_badge_target,
claim_limit
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| `iter07-b` remains useful diagnostic branch | `admitted_diagnostic_only` |
| zero-placeholder residual smoke is steady-state proof | `rejected` |
| source-calibrated `.mod` candidate can be generated now | `rejected_local_completion_risk` |
| steady-vector gate for `.mod` promotion | `specified` |

## Tool-Design Requirement

Owner MCP: `DynareMCP`.

Capability needed: `steady_vector_candidate_emitter`.

Acceptance test: given a YAML `parafunc` materialization and a candidate branch, emit the schema
above and refuse promotion if any branch variable lacks a source formula, normalization, or explicit
zero-deviation convention.

## Chapter Readiness Delta

Dynare readiness improves from:

```text
materializer_preflight_ready_no_mod_continues
```

to:

```text
steady_vector_promotion_gate_specified_no_mod_continues
```

This is a `.mod` portfolio improvement because it explains exactly why diagnostic branch existence
does not imply implementation readiness.

