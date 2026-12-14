# BANK-SG300-195: C.77 Omega Steady-State Source Map

Date: 2026-05-20
Operation id: `OP-195`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `source_witness_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

How does the steady-state definition of `omega` interact with the C.77 fork?

## Source Map

The YAML parafunction block defines:

```text
N_N   : N_Y-N_O
omega : N_N/(KB_Y/gamma+QB*BB_Y/gamma)
```

This denominator is bank-sector asset scale: `KB_Y + QB*BB_Y`, not aggregate `K_Y + QB*B_Y`.

## Claim Delta

The steady-state `omega` definition supports the bank-held reading of C.77 more naturally than the
aggregate-stock reading. If aggregate stocks appear in C.77, the denominator/scale convention needs
an explicit source-generation or closure explanation.

## Claim Limit

This is supporting evidence, not a final adjudication. It strengthens the rank of the bank-held
world but does not prove the YAML aggregate form is erroneous.
