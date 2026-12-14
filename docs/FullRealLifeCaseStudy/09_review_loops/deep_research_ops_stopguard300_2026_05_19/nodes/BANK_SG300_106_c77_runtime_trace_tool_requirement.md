# BANK-SG300-106: C.77 Runtime Trace Tool Requirement

Date: 2026-05-20
Operation id: `OP-106`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-02`
Primary node: `BANK-SG300-C77`
Target chapter: Tool design and banking mechanism
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-BANK-C77-RUNTIME-SOURCE-TRACE-01`

## Original Failure

C.77's paper bank-held world and YAML aggregate world are not generically equivalent, but the current
workflow cannot inspect pydsge/source-generation semantics under safe documentation-only scope.

## Attempted Remedy

The run created source/ranking/restriction packets and clarified runtime evidence needs.

## Needed Capability

Owner MCP/skill: `DynareMCP` plus future pydsge/source-generation inspector.

Schema/API need:

```text
paper_equation
yaml_equation
expanded_runtime_equation
substitution_rule
market_clearing_dependencies
restriction_status
behavior_delta_test
claim_limit
```

## Acceptance Test

Given BGS C.77 and YAML C.77, emit whether aggregate `k,b` are generated from bank-held variables by
a source/runtime substitution, or return a certificate that no such substitution evidence exists.
