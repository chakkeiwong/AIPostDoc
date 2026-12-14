# BANK-SG300-192: C.77 Restriction Certificate V4

Date: 2026-05-20
Operation id: `OP-192`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Banking mechanism
Review target: `node_execution`

## Research Question

Under what restrictions can aggregate C.77 coincide with bank-held C.77?

## Restriction

The residual from OP-190 vanishes only if:

```text
KB_Y*(k-kb) + QB*BB_Y*(b-bb) = 0.
```

After market clearing this means household capital/bond holdings and QE wedges must offset the
bank-held/aggregate differences:

```text
KB_Y*(KH/K)*kh + KB_Y*(KB/K - 1)*kb + KB_Y*eps_qe_k
+ QB*BB_Y*(BH/B)*bh + QB*BB_Y*(BB/B - 1)*bb + QB*BB_Y*eps_qe_b = 0.
```

## Status

`C77-AGGREGATE-RESTRICTED-ALIAS` is admitted only under this residual-zero restriction.

## Rejected Shortcut

`C77-AGGREGATE-GENERIC-ALIAS` is rejected. Market clearing explains how aggregate and bank-held
objects relate, but it does not erase household and QE terms generically.
