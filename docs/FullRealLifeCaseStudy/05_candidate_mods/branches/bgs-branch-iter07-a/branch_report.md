# Branch Report: bgs-branch-iter07-a

Date: 2026-05-16T00:05:00+08:00

Status: diagnostic_actual_household_labor_frontier_survived. Diagnostic only.

## Salvage Hypothesis

The actual-side household, labor, production, resource, wage-Phillips, technology, and wage-markup block can be added to the Iteration 6 frontier while preserving equation-count parity.

## Included Equations

- Iteration 6c branch
- actual household consumption and H2M rule
- actual wage MRS equations
- actual labor and consumption aggregation
- actual marginal cost/resource/production/wage Phillips equations
- technology, price-markup, wage-markup, and investment shock processes

## Excluded Or Untested Layers

- full flexible household/resource/production closure
- helper/observable definitions
- OBC runtime
- data/likelihood/TFP

## Diagnostics

- Source parse: ok.
- Equation/variable count: 60/60.
- Timing: ok; forward-looking variables Pi, c_r, i, i_f, l_r, omeg, rb, rk, rkf, w.
- Residual smoke: 58 equations ok, 2 unsupported, max residual 0.0.

## Claim Limits

This branch does not prove paper correctness, code correctness, Dynare solve readiness, OBC runtime behavior, data readiness, likelihood readiness, or TFP readiness.
