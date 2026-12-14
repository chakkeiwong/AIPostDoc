# BANK-SG300-191: C.77 Branch Genealogy Census

Date: 2026-05-20
Operation id: `OP-191`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Banking and Dynare diagnostic portfolio
Review target: `node_execution`

## Research Question

Which local diagnostic branches carry bank-held versus aggregate C.77?

## Census

| Branch | C.77 form | Evidence |
| --- | --- | --- |
| `iter02-a` | bank-held `kb(-1), bb(-1)` | branch `.mod` line 15 under grep evidence |
| `iter02-b` | aggregate `k(-1), b(-1)` | branch `.mod` line 15 under grep evidence |
| `iter03-c` | bank-held `kb(-1), bb(-1)` | branch `.mod` line 37 under grep evidence |
| `iter05-a` | bank-held `kb(-1), bb(-1)` | branch `.mod` line 75 under grep evidence |
| `iter06-b` | bank-held `kb(-1), bb(-1)` | branch `.mod` line 109 under grep evidence |
| `iter06-c` | bank-held `kb(-1), bb(-1)` | branch `.mod` line 143 under grep evidence |
| `iter07-b` | bank-held `kb(-1), bb(-1)` | branch `.mod` line 218 under grep evidence |

## Claim Delta

The current diagnostic branch family mostly converged toward bank-held C.77 after early branch
exploration. The aggregate world survives as a YAML/runtime-source hypothesis, not as the dominant
diagnostic branch choice.

## Claim Limit

This is a local branch-census result. It does not prove the pydsge source generator would or would
not transform aggregate YAML into bank-held runtime code.
