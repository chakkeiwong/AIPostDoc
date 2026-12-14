# BANK-SG300-103: C.77 Restriction-To-Market-Clearing Map

Date: 2026-05-20
Operation id: `OP-103`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-02`
Primary node: `BANK-SG300-C77`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

What exact market-clearing restrictions would make the YAML aggregate C.77 world coincide with the
paper bank-held world?

## Residual

The generic residual between bank-held and aggregate worlds is proportional to:

```text
KB_Y*(kb-k) + QB*BB_Y*(bb-b).
```

Using market clearing:

```text
k = KH/K*kh + KB/K*kb + eps_qe_k
b = BH/B*bh + BB/B*bb + eps_qe_b
```

the residual vanishes only if household holdings and QE wedges offset the bank-held/aggregate
differences.

## Interpretation

This makes the YAML aggregate world a closure-restriction hypothesis, not a generic model identity.
The next runtime test would need actual closure/regime evidence showing those restrictions hold in
the diagnostic branch or the intended pydsge execution world.

## Claim Delta

C.77 special-case alias status remains admitted only as a restricted world. It should not be used to
promote a corrected banking block.
