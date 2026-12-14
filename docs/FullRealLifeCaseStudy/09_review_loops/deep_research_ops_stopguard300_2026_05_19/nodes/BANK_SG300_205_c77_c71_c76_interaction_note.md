# BANK-SG300-205: C.77 Interaction With C.71/C.76

Date: 2026-05-20
Operation id: `OP-205`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `chapter_writing_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

How does C.77 affect the already refreshed C.71/C.76 local propositions?

## Interaction

C.71 and C.76 can be locally coefficient-supported while C.77 remains unresolved. However, a full
banking chapter must choose a coherent domain convention:

- C.71/C.76 use bank-held `kb,bb` in balance-sheet and net-worth rows.
- Paper C.77 and iter07-b preserve the same bank-held convention.
- YAML aggregate C.77 would require either a domain switch or a source-generated substitution rule.

## Chapter Delta

The bank-held C.77 candidate makes C.71/C.76/C.77 more internally coherent as a local banking
component portfolio, but C.75 and runtime/source-generation blockers still prevent full acceptance.
