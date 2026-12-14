# BANK-SG300-203: C.77 Runtime Trace Tool Requirement V2

Date: 2026-05-20
Operation id: `OP-203`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-TOOLS`
Operation type: `tool_design_harvesting_operation`
Target chapter: Tool design and banking mechanism
Review target: `postdoc_substance`

## Original Failure

C.77 paper, YAML, and diagnostic branches disagree on bank-held versus aggregate entry assets, but
runtime/source-generation behavior is unobserved in safe scope.

## Attempted Remedy

OP-189 to OP-202 built source maps, residual certificates, branch genealogy, candidate ranking, and
claim boundaries.

## Remaining Failure

No implemented inspector traces whether pydsge or a model-construction pipeline rewrites YAML C.77
into a bank-held or aggregate runtime equation.

## Owner MCP

`DynareMCP` plus future pydsge/source-generation inspector.

## Schema Need

```text
source_equation_id
yaml_equation_text
generated_internal_equation
branch_mod_equation
substitution_rule
substitution_provenance
residual_after_substitution
domain_status: bank_held | aggregate | restricted_alias | unknown
claim_limit
```

## Proposed Acceptance Test

Given BGS YAML C.77 and iter07-b C.77, emit whether aggregate `k,b` are intentionally substituted,
left unchanged, or externally patched; reject final bug/correction claims if provenance is absent.
