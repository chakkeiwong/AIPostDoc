# REAL-SG300-116: Joint Shock Trace Tool Requirement V2

Date: 2026-05-20
Operation id: `OP-116`
Selected node: `REAL-CAPITAL-PRODUCER-SHOCK-NORMALIZATION-04`
Primary node: `REAL-SG300-C58`
Target chapter: Tool design and real side
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-JOINT-SHOCK-TRACE-02`

## Acceptance Test

Given a primitive shock `v_i,t` and two target equations C.58/C.59, emit:

- shock term in each primitive equation;
- loglinear contribution;
- coefficient after steady-state substitutions;
- cross-equation consistency status;
- missing-normalization certificate if incomplete.

## Motivating Artifacts

- `nodes/REAL_SG300_087_c58_c59_shock_source_map.md`
- `nodes/REAL_SG300_088_c58_c59_shock_coefficient_algebra.md`
- `nodes/REAL_SG300_112_shock_normalization_source_gap.md`
