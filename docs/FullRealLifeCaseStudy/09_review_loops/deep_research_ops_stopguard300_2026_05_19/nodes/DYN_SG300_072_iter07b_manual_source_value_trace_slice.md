# DYN-SG300-072: Iter07-b Manual Source-Value Trace Slice

Date: 2026-05-19
Operation id: `OP-072`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-02`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Research Question

Can a manual source-value trace slice show why iter07-b still lacks source-calibrated promotion?

## Trace Slice

| Object | YAML/source formula | Iter07-b placeholder | Badge implication |
| --- | --- | --- | --- |
| `gamma` | `trend/100+1` | `1.0` | source calibration blocked without `trend` value trace |
| `beta` / `betabar` | `beta=100/(tpr_beta+100)`, `betabar=beta*gamma^(-sig_c)` | `betabar=1.0` | steady vector blocked |
| `R` | `1/(beta*gamma^(-sig_c))` | `1.0` | deposit return source value blocked |
| `RB` | `R + mean_term_spread/100` | `1.005` | bond return source value blocked |
| `RCBL` | `1/PI` | `1.0` | CBL return source value blocked |
| `OM` | banker SDF steady object, not yet source-traced | `1.0` | C.75 source calibration blocked |

## Claim Delta

The branch's diagnostic parse/count/timing status remains useful, but placeholder values cannot be
treated as calibrated steady-state values. Source-value tracing is a prerequisite for steady-vector
or residual promotion.
