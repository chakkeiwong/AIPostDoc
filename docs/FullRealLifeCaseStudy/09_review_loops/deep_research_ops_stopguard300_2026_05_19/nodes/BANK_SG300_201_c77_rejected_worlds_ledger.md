# BANK-SG300-201: C.77 Rejected Worlds Ledger

Date: 2026-05-20
Operation id: `OP-201`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Banking mechanism
Review target: `node_execution`

## Rejected Or Demoted Worlds

| World | Disposition | Reason |
| --- | --- | --- |
| `C77-TIMING-ONLY-DIFFERENCE` | rejected | both worlds use lagged positions; domain differs |
| `C77-AGGREGATE-GENERIC-ALIAS` | rejected | OP-190 residual nonzero generically |
| `C77-BANK-HELD-PROVES-FULL-BANKING` | rejected | C.75, CBL, timing, and runtime gates remain |
| `C77-YAML-BUG-NOW` | rejected as final claim | runtime/source-generation evidence absent |
| `C77-BRANCH-PRESENCE-PROMOTES-MOD` | rejected | component presence is diagnostic only |

## Claim Delta

The C.77 branch is now better pruned: it preserves useful candidate worlds while blocking common
overclaim paths.
