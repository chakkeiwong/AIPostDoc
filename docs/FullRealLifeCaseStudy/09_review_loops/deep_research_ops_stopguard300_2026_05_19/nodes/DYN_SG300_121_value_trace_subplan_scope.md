# DYN-SG300-121: Value Trace Subplan Scope

Date: 2026-05-20
Operation id: `OP-121`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMITTER-IMPLEMENTATION-SUBPLAN-04`
Primary node: `DYN-SG300-TRACE`
Target chapter: Dynare diagnostic portfolio and tool design
Review target: `postdoc_substance`

## Scope

The next tool-design step is not to hand-write more value traces. It is to specify an executable
subplan for a source-value trace emitter.

## In Scope

- YAML `parafunc` parser;
- dependency ordering;
- baseline parameter extraction;
- candidate `.mod` parameter-assignment parser;
- source/branch delta table;
- badge implication table;
- missing-dependency certificate.

## Out Of Scope

- editing source code in this research run;
- running pydsge;
- claiming implementation-ready `.mod`.
