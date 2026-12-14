# Branch Closure Scorecard: Iteration 4

Date: 2026-05-15T21:00:25+08:00

Status: closure mapped; no full prototype promoted.

| Branch | Base | Closure Result | Diagnostic Result | Score Summary | Decision |
| --- | --- | --- | --- | --- | --- |
| bgs-branch-iter04-a | iter03-a: primitive/YAML-minus C.75 + paper-bank-held C.77 | Requires household portfolio, asset-market/QE, fiscal/bond, real-side, policy/OBC, and shock closure | source/timing/residual smoke ok after lamb_b correction | witness 5, algebra 5, diagnostic 3, closure 2, economics 5, minimal assumptions 3, TFP 2 | dominant surviving world for next closure slice |
| bgs-branch-iter04-b | iter03-b: primitive/YAML-minus C.75 + YAML aggregate C.77 | Does not remove closure burden; aggregate k/b pulls in market clearing and QE assumptions directly | source/timing/residual smoke ok after lamb_b correction | witness 5, algebra 3, diagnostic 3, closure 2, economics 2, minimal assumptions 2, TFP 1 | shortcut/special-case branch only |
| bgs-branch-iter04-c | reduced banking map | Can be made testable only by exogenizing prices, returns, policy, and QE paths | no new .mod; source evidence from sub-block only | witness 3, algebra 4, diagnostic 2, closure 3 as toy, economics 2, minimal assumptions 1, TFP 2 | useful unit-test microscope, not DSGE closure |

## Interpretation

Iteration 4 strengthens the dominant path but does not create a full model. The
right next move is not to force Dynare; it is to build a bounded surrounding
closure slice around C.71-C.83 and the YAML portfolio/market-clearing/policy/QE
equations.

## Pruning

No branch is fully pruned. iter04-a dominates for mechanism reconstruction.
iter04-b remains an implementation-shortcut/special-case witness. iter04-c
remains a deliberately reduced diagnostic instrument for future unit testing.
