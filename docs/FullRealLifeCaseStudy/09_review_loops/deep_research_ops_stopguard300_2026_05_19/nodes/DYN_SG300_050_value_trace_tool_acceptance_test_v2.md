# DYN-SG300-050: Source Value-Trace Tool Acceptance Test V2

Date: 2026-05-19
Operation id: `OP-050`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-01`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Tool design and Dynare diagnostic portfolio
Review target: `postdoc_substance`

## Updated Acceptance Test

Given:

- YAML parafunc/parameter objects;
- iter07-b diagnostic `.mod`;
- required symbol list from `DYN_SG300_046`;
- candidate-model record `DCM-DYN-ITER07B-DIAGNOSTIC-SOURCE-PARITY`;

the tool must emit:

1. source formula;
2. dependency order;
3. source value;
4. branch value;
5. absolute/relative delta;
6. affected badge;
7. claim limit;
8. missing dependency certificate when needed.

It must reject source-calibrated `.mod` promotion if any gate-critical object lacks a trace.

## Claim Delta

The DynareMCP source-value trace requirement now has candidate-model-aware acceptance criteria.
