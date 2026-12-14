# DYN-SG300-098: Iter07-b Badge Delta After Core Rate Trace

Date: 2026-05-19
Operation id: `OP-098`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-03`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Badge Delta

| Badge | Delta |
| --- | --- |
| source calibration | remains blocked; now has concrete source-vs-placeholder numeric deltas |
| steady vector | remains blocked; placeholder initvals cannot be promoted |
| residual | remains diagnostic only; zero-placeholder residuals do not test source steady state |
| determinacy | remains not attempted; prerequisite steady/residual badges fail/block |
| OBC runtime | remains blocked; no inequality/regime metadata |
| data contract | remains partial diagnostic; solved-state mapping absent |

## Claim Delta

The Dynare portfolio now has numeric evidence for why iter07-b cannot be treated as a
source-calibrated `.mod` despite parse/count/timing success.
