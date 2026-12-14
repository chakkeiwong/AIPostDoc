# DYN-DEEP-09 Packet: Iter07-b Source/Branch Delta By Promotion Gate

Date: 2026-05-19
Operation id: `OP-066`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-ITER07B-SOURCE-BRANCH-DELTA-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation converts the broad parameter mismatch ledger into a promotion-gate delta for the
lead diagnostic branch `bgs-branch-iter07-b`. It does not run Dynare and does not create a new
`.mod` file. It answers a narrower question: which gate-critical source objects prevent the existing
branch from being promoted from diagnostic YAML-parity branch to source-calibrated candidate?

## Source Witnesses

- Full parameter-function comparison:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_02_full_paramfunc_ledger.md`.
- Branch report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.
- Branch `.mod` parameter assignments:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:274-351`.
- YAML `parafunc` and parameter blocks:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:160-260`.

## Gate-Critical Delta Table

| Gate layer | Object | YAML/source value | iter07-b value | Gate implication |
| --- | --- | ---: | ---: | --- |
| growth/discount | `gamma` | 1.004123 | 1.0 | trend-normalization and C.52/C.57 coefficients differ |
| growth/discount | `betabar` | 0.9913687988 | 1.0 | Euler, Calvo, investment coefficients differ |
| returns | `R` | 1.008706347 | 1.0 | household portfolio and banking SDF scale differ |
| returns | `RB` | 1.010681347 | 1.005 | bond returns and banking net worth differ |
| returns | `RK` | 1.016420347 | 1.01 | capital return and banker incentive equations differ |
| bonds | `QB` | 1.121033897 | 1.0 | long-bond level and government/banking equations differ |
| balance sheet | `KB_Y` | 2.294765877 | 5.0 | bank capital exposure scale differs |
| balance sheet | `BB_Y` | 0.788 | 0.25 | bank bond exposure scale differs |
| balance sheet | `N_Y` | 1.589070294 | 3.0 | net-worth scale differs |
| banking multiplier | `LAMB_K` | 0.9243600414 | 0.5 | incentive constraint scale differs |
| banking multiplier | `MU` | 0.01213202622 | 0.3 | banker multiplier dynamics differ |
| banking value | `OM` | 1.448846766 | 1.0 | banker SDF/value recursion differs |
| household portfolio | `KH` | 0.5240740625 | 5.0 | household capital portfolio equation scale differs |
| household portfolio | `BH` | 0.5398856137 | 2.0 | household bond portfolio equation scale differs |
| real-side coefficients | `kappa` | 0.01443717388 | 0.05 | price Phillips slope differs |
| real-side coefficients | `kappa_w` | 0.03255760865 | 0.05 | wage Phillips slope differs |
| resource shares | `C_Y` | 0.6863390667 | 0.6 | resource equation steady share differs |
| household preference | `h` | 0.7 | 0.5 | habit coefficients differ |
| household mix | `lamda` | 0.0 | 0.25 | RANK/H2M aggregation differs |
| OBC/liquidity | `NU_CBL` | 1.336732407 | 0.05 | CBL shadow-value scale differs |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| iter07-b is source-calibrated up to harmless rounding | `rejected` |
| iter07-b is still useful as broad YAML-parity diagnostic branch | `preserved` |
| source-calibrated branch can be made by changing a few constants | `rejected` |
| materializer must emit gate-critical deltas by layer | `required` |

## Badge Delta

| Badge | Status after this operation |
| --- | --- |
| parse | `pass_diagnostic_from_branch_report` |
| count | `pass_diagnostic_75_75` |
| timing | `pass_diagnostic_static` |
| source_calibration | `fail_gate_critical_deltas` |
| steady_state | `blocked_until_source_calibrated_value_trace` |
| determinacy | `not_attempted_not_allowed_before_steady_vector` |
| OBC_runtime | `blocked` |
| data_contract | `partial_diagnostic_only` |
| likelihood_readiness | `blocked` |

## Chapter Readiness Delta

Dynare readiness improves to:

```text
iter07b_gate_critical_source_branch_deltas_specified
```

The chapter can now explain why the broadest diagnostic branch is not merely "almost calibrated":
its placeholder values change objects that feed household, real-side, banking, OBC, and data gates.
