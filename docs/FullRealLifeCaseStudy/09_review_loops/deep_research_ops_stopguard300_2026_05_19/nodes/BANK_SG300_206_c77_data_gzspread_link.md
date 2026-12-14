# BANK-SG300-206: C.77 Link To Data And GZSpread

Date: 2026-05-20
Operation id: `OP-206`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Banking and data bridge
Review target: `chapter_package`

## Research Question

Does C.77 affect the measurement/data frontier?

## Link

C.77 does not directly define `GZSpread`, but the banking block uses bond and capital return objects
`rb` and `rk`; the data observable `GZSpread` depends on `rk(+1)-rb(+1)`. A coherent banking domain
and timing convention therefore supports later state/lead semantics for spread observables.

## Claim Delta

C.77 is not only an accounting equation. It is part of the banking-state coherence needed before the
data/likelihood branch can interpret lead-dependent spread observables.

## Claim Limit

This does not solve the data lead-policy gate. It only records a dependency.
