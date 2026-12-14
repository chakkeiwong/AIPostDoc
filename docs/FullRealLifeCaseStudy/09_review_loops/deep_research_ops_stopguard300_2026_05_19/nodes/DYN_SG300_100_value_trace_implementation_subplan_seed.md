# DYN-SG300-100: Value Trace Implementation Subplan Seed

Date: 2026-05-19
Operation id: `OP-100`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-03`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Tool design and Dynare diagnostic portfolio
Review target: `postdoc_substance`

## Subplan Seed

Future governance-only or implementation run should create a DynareMCP source-value trace emitter
with these minimum tests:

1. parse YAML `calibration.parafunc`;
2. resolve ordered dependencies for core objects;
3. evaluate source values under a declared baseline parameter world;
4. parse candidate `.mod` parameter assignments;
5. emit source value, branch value, absolute/relative delta, and badge implication;
6. fail closed when a dependency is missing or a value is a placeholder.

## Motivating Artifact

This run's manual core-rate trace:

```text
nodes/DYN_SG300_097_parafunc_value_trace_core_rates.md
```

## Acceptance Test

For iter07-b, the tool must flag at least `gamma`, `betabar`, `R`, `RB`, `RK`, `RCBL`, and `k_1` as
not source-calibrated under the local baseline.

## Claim Delta

The Dynare chapter now has a concrete bridge from research artifact to executable MCP subplan.
