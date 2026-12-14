# DYN-DEEP-15 Packet: Banking Balance-Sheet Source Trace Slice

Date: 2026-05-19
Operation id: `OP-087`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-BANKING-BALANCE-SOURCE-TRACE-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation materializes a second manual source trace slice for the banking balance-sheet and
incentive objects that determine whether a diagnostic `.mod` branch can support the banking chapter.
It deepens the source-calibration failure from a parameter list into an economic dependency trace.

## Source Witnesses

- YAML banking `parafunc` rows:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:186-204`.
- Iter07-b branch assignments:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:274-351`.
- Full parameter-function ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_02_full_paramfunc_ledger.md`.
- Banking chapter section:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_14_banking_chapter_section_integration.md`.

## Trace Slice

| Symbol | YAML formula or source | Source value | Iter07-b value | Status | Downstream chapter implication |
| --- | --- | ---: | ---: | --- | --- |
| `KB_Y` | `K_Y*0.5` | 2.294765877 | 5.0 | `diff` | bank capital exposure scale differs |
| `BB_Y` | `B_Y*0.25` | 0.788 | 0.25 | `diff` | bank bond exposure scale differs |
| `N_Y` | `(KB_Y+QB*BB_Y)/LEV` | 1.589070294 | 3.0 | `diff` | bank net-worth scale differs |
| `D_Y` | `(KB_Y+QB*BB_Y)*(1-1/LEV)` | 1.589070294 | 2.0 | `diff` | deposit scale differs |
| `N_N` | `N_Y-N_O` | 0.05416451839 | 0.1 | `diff` | new-banker net-worth scale differs |
| `OM` | `(1-theta)/(1-betabar*theta*asset_growth)` | 1.448846766 | 1.0 | `diff` | banker SDF/value recursion differs |
| `LAMB_K` | incentive-divertibility ratio | 0.9243600414 | 0.5 | `diff` | incentive constraint scale differs |
| `MU` | `NU_K/(LAMB_K-NU_K)` | 0.01213202622 | 0.3 | `diff` | multiplier dynamics differ |
| `NU_CBL` | CBL shadow-value expression | 1.336732407 | 0.05 | `diff` | CBL/liquidity contribution scale differs |

## Dependency Trace

```text
K_Y, B_Y, QB, LEV -> KB_Y, BB_Y, N_Y, D_Y
theta, gamma, RK, RB, R, KB_Y, BB_Y, D_Y -> N_O, N_N, omega, asset_growth
betabar, theta, asset_growth -> OM
OM, R, RB, RK -> NU_N, NU_B, NU_K
NU_K, NU_B, NU_N, KB_Y, BB_Y, QB, N_Y -> LAMB_K
LAMB_K, NU_K -> MU
MU, lamb_cbl, OM, R, theta, rho_cbl -> NU_CBL
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| banking branch scale differences are cosmetic | `rejected` |
| banking balance-sheet trace slice exists | `admitted_with_manual_limit` |
| iter07-b can support corrected banking quantitative claims | `rejected_current_evidence` |
| banking source-calibrated `.mod` branch | `blocked_pending_full_trace_and_steady_vector` |

## `.mod` Badge Delta

| Badge | Status after this operation |
| --- | --- |
| banking_source_calibration | `fail_gate_critical_deltas` |
| CBL_liquidity_scale | `blocked_by_source_branch_delta_and_measurement_normalization` |
| source_value_trace | `partial_manual_slice_only` |
| implementation_ready_mod | `rejected_current_evidence` |

## Chapter Readiness Delta

Dynare readiness improves to:

```text
banking_balance_source_trace_slice_materialized_banking_mod_promotion_blocked
```

The diagnostic `.mod` portfolio now has an economic reason, not just a numeric reason, for refusing
banking-block promotion.
