# BANK-SG300-197: C.77 World Ranking V4

Date: 2026-05-20
Operation id: `OP-197`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Banking mechanism
Review target: `node_execution`

## Research Question

How should the C.77 worlds rank after the new source, residual, branch, and scale evidence?

## Ranking

| Rank | World | Status | Reason |
| ---: | --- | --- | --- |
| 1 | `C77-PAPER-BANK-HELD-ENTRY` | documented dominant candidate | paper/rendered equation, iter07-b branch, branch genealogy, and `omega` scale support bank-held assets |
| 2 | `C77-YAML-AGGREGATE-ENTRY-AS-SOURCE-WITNESS` | live but lower rank | YAML explicitly uses aggregate `k,b` |
| 3 | `C77-AGGREGATE-RESTRICTED-ALIAS` | admitted only under residual-zero restriction | OP-190/192 specify restriction |
| 4 | `C77-RUNTIME-SOURCE-GENERATION-SUBSTITUTION` | review-pending | cannot be tested in safe scope |
| 5 | `C77-YAML-BUG` | forbidden final claim | no runtime/source-generation adjudication |

## Claim Delta

The ranking is strong enough for documented candidate-model commitment, but not for a final paper
or implementation verdict.
