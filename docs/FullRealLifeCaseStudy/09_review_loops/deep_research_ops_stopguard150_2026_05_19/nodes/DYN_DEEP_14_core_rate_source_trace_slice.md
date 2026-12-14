# DYN-DEEP-14 Packet: Core Rate Source Trace Slice

Date: 2026-05-19
Operation id: `OP-086`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-CORE-RATE-SOURCE-TRACE-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation manually materializes a source-value trace slice for the core rate and growth objects
that control household Euler coefficients, real-side coefficients, banking spreads, and OBC lower
bound normalization. It is not a machine-emitted trace and does not replace the DynareMCP
`source_value_trace_emitter` requirement. It gives the chapter a concrete trace example and blocks
the claim that `iter07-b` is source-calibrated up to harmless rounding.

## Source Witnesses

- YAML `parafunc` block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:160-205`.
- YAML calibration block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:226-263`.
- Iter07-b branch assignments:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:274-351`.
- Full parameter-function ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_02_full_paramfunc_ledger.md`.

## Trace Slice

| Symbol | YAML formula or source | Source value | Iter07-b value | Status | Badge implication |
| --- | --- | ---: | ---: | --- | --- |
| `gamma` | `trend/100+1` | 1.004123 | 1.0 | `diff` | trend normalization differs |
| `betabar` | `beta*gamma^(-sig_c)` | 0.9913687988 | 1.0 | `diff` | Euler/Calvo coefficients differ |
| `R` | `1/(beta*gamma^(-sig_c))` | 1.008706347 | 1.0 | `diff` | deposit-return scale differs |
| `RB` | `R + mean_term_spread/100` | 1.010681347 | 1.005 | `diff` | bond-return scale differs |
| `RK` | `RB + mean_spread/100` | 1.016420347 | 1.01 | `diff` | capital-return scale differs |
| `QB` | `r_c/(RB-mat)` | 1.121033897 | 1.0 | `diff` | long-bond price differs |
| `RCBL` | `1/PI` | 0.9945548124 | 1.0 | `diff` | CBL return normalization differs |

## Dependency Trace

```text
trend -> gamma
tpr_beta -> beta
beta, gamma, sig_c -> betabar, R
R, mean_term_spread -> RB
RB, mean_spread -> RK
r_c, RB, mat -> QB
PI -> RCBL
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| core rate branch values are harmless placeholders | `rejected` |
| manual source trace slice exists for core rates | `admitted_with_manual_limit` |
| machine-emitted source value trace | `still_required` |
| source-calibrated branch promotion | `blocked` |

## `.mod` Badge Delta

| Badge | Status after this operation |
| --- | --- |
| source_calibration_core_rates | `fail_gate_critical_deltas` |
| steady_vector | `blocked_pending_full_trace` |
| residual_under_source_values | `not_attempted_and_not_allowed` |
| implementation_ready_mod | `rejected_current_evidence` |

## Chapter Readiness Delta

Dynare readiness improves to:

```text
core_rate_source_trace_slice_materialized_source_calibration_failed
```

The chapter can now show a concrete trace slice rather than merely saying that source calibration is
missing.
