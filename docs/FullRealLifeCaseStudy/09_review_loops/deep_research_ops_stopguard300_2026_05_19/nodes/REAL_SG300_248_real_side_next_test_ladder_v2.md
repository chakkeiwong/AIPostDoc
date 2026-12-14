# REAL-SG300-248: Real-Side Next-Test Ladder V2

Date: 2026-05-20
Operation id: `OP-248`
Selected node: `CH-REAL-CHAPTER-INTEGRATION-04`
Primary node: `REAL-SG300-CHAPTER`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Real side
Review target: `node_execution`

## Next-Test Ladder

| Test | Capability needed | Expected decision |
| --- | --- | --- |
| `T1-price-reset-objective` | primitive price setting source/proof tool | decide C.67 primitive proof |
| `T2-wage-reset-objective` | labor union reset proof with C.57 dependency | decide C.68 primitive proof |
| `T3-investment-adjustment-cost` | investment FOC linearizer | decide C.58 primitive proof |
| `T4-shock-normalization` | joint shock trace | decide C.59 shock placement |
| `T5-mod-residual-badge` | allowed branch diagnostics | update diagnostic badges only |

## Claim Delta

The real-side frontier is now a sequenced proof/tool ladder.
