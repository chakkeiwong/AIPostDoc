# BANK-SG300-207: C.77 Government Budget Domain Link

Date: 2026-05-20
Operation id: `OP-207`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `source_witness_operation`
Target chapter: Banking and fiscal block boundary
Review target: `chapter_package`

## Research Question

Where does the aggregate bond variable `b` clearly belong?

## Evidence

The YAML fiscal equation uses aggregate `b`:

```text
RB*QB*B_Y/gamma*(rb+qb(-1)+b(-1)) + G_Y*g - kap_tau*b(-1)*B_Y/gamma
= QB*B_Y*(qb+b)
```

This is conceptually different from bank-held `bb` in the banking balance sheet and C.77.

## Claim Delta

The aggregate `b` variable has a natural role in the fiscal/government budget block. Its appearance
in YAML C.77 is therefore a genuine cross-domain issue, not a harmless notation change.
