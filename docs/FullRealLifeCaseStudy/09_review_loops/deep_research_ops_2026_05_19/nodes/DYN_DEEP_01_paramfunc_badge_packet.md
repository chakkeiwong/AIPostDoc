# DYN-DEEP-01 Packet: Parameter-Function Parity And `.mod` Badge Limits

Date: 2026-05-19
Primary node: `DYN-DEEP-01`
Child nodes: `CH-DYN-SS-01a-PARAMFUNC-PARITY`, `CH-DYN-SS-01b-STEADY-VECTOR`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation compares the source YAML `calibration: parafunc` formulas and parameter values
against the lead broad diagnostic branch `bgs-branch-iter07-b`. It creates a stricter badge
interpretation:

```text
source-parity text branch != source-calibrated branch != admitted steady-state branch
```

The lead branch remains useful as a diagnostic `.mod` world, but it cannot be promoted through the
steady-state or implementation ladder on the basis of parse/count/timing and zero-placeholder
residuals.

## Source Witnesses

- YAML observables and constraints:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- YAML parameter functions:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:160-218`.
- YAML calibrated/estimated parameter values:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:220-295`.
- YAML shock covariance declarations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:296-307`.
- Lead branch report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.
- Lead branch `.mod` file:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`.
- UCB150 portfolio badge update:
  `docs/FullRealLifeCaseStudy/09_review_loops/overnight_ucb150_2026_05_19/mod_candidate_portfolio_update.md`.

## Parameter-Function Evaluation

Using the YAML parameter block and the YAML `parafunc` formulas, this operation evaluated a bounded
source-implied calibration subset. The calculation was done directly from source witnesses; it is
not a Dynare solve, not pydsge execution, and not a steady-state proof.

| Object | YAML formula source | Source-implied value | `iter07-b` placeholder | Badge implication |
| --- | --- | ---: | ---: | --- |
| `gamma` | `trend/100+1` | `1.004123` | `1.0` | placeholder differs from YAML source value |
| `beta` | `100/(tpr_beta+100)` | `0.9975062344` | not assigned directly | source parameter function exists but branch does not preserve formula |
| `betabar` | `beta*gamma^(-sig_c)` | `0.9913687988` | `1.0` | placeholder differs from YAML source value |
| `R` | `1/(beta*gamma^(-sig_c))` | `1.008706347` | `1.0` | placeholder differs from YAML source value |
| `RB` | `R + mean_term_spread/100` | `1.010681347` | `1.005` | placeholder differs from YAML source value |
| `RK` | `RB + mean_spread/100` | `1.016420347` | `1.01` | placeholder differs from YAML source value |
| `k_1` | `1-(1-delta)/gamma` | `0.0290034189` | `0.1` | placeholder differs from YAML source value |
| `K_Y` | `Phi_p*(L_K)^(alpha-1)` | `4.589531754` | `10.0` | placeholder differs from YAML source value |
| `KB_Y` | `K_Y*0.5` | `2.294765877` | `5.0` | placeholder differs from YAML source value |
| `BB_Y` | `B_Y*0.25` | `0.788` | `0.25` | placeholder differs from YAML source value |
| `N_Y` | `(KB_Y + QB*BB_Y)/LEV` | `1.589070294` | `3.0` | placeholder differs from YAML source value |
| `OM` | `(1-theta)/(1-betabar*theta*asset_growth)` | `1.448846766` | `1.0` | placeholder differs from YAML source value |
| `LAMB_K` | YAML banking `parafunc` | `0.9243600414` | `0.5` | placeholder differs from YAML source value |
| `MU` | `NU_K/(LAMB_K-NU_K)` | `0.01213202622` | `0.3` | placeholder differs from YAML source value |
| `NU_CBL` | YAML liquidity `parafunc` | `1.336732407` | `0.05` | placeholder differs from YAML source value |
| `x_bar` | lower-bound object | `-1.372901473` | absent | OBC bound not represented as source-calibrated parameter |

## Proposition: `iter07-b` Is Text-Source Diagnostic, Not Source-Calibrated

### Statement

The `bgs-branch-iter07-b` `.mod` file should remain ranked as the lead broad diagnostic source
branch, but it is not a source-calibrated branch.

### Proof

The branch report states that `iter07-b` survives source parsing, equation/variable count, timing,
and a bounded zero-placeholder residual smoke. The `.mod` file itself says its parameter assignments
are placeholders included for static source parsing and optional residual experiments, not
calibrated to the paper or YAML package. The bounded YAML evaluation above shows that many
source-implied values differ materially from those placeholders.

Therefore, parse/count/timing badges can remain `pass_static`, but source-calibration,
steady-state, determinacy, and implementation-readiness badges cannot be promoted from this branch
without a separate parameter-function materialization and steady-vector operation.

### Status

`proved_by_source_placeholder_text_and_parameter_function_comparison`.

## `.mod` Badge Delta

| Badge | Before this operation | After this operation | Claim limit |
| --- | --- | --- | --- |
| parse | `pass_static` | unchanged | source parsing only |
| count | `pass_static` | unchanged | 75/75 text count, not closure proof |
| timing | `pass_static` | unchanged | static timing only |
| parameter_function_materialization | implicit child | `partial_source_evaluated` | bounded YAML formulas evaluated outside Dynare; no branch rewrite |
| source_calibration_parity | unclear | `fail_for_iter07b_placeholders` | branch values are placeholders, not YAML values |
| residual | `partial_static` | unchanged | zero-placeholder smoke, not source residual |
| steady_state | `blocked` | `blocked_pending_source_calibrated_steady_vector` | zero initvals are not an admitted steady state |
| determinacy | `blocked_downstream` | unchanged | cannot attempt before steady state |
| OBC_runtime | `blocked` | unchanged | OBC semantics separate from text-source branch |
| data_contract | `blocked_child_open` | unchanged | data/order/covariance remain separate |
| likelihood_readiness | `blocked` | unchanged | no solved state-space/reference likelihood |

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `DYN-W1-ITER07B-TEXT-SOURCE-PARITY` | strengthened for diagnostic source inventory. |
| `DYN-W2-ITER07B-SOURCE-CALIBRATED` | rejected for current branch file because placeholder parameters differ from YAML `parafunc`. |
| `DYN-W3-PARAFUNC-MATERIALIZED-BRANCH` | expanded as child: create a branch or parameter ledger that materializes YAML formulas without claiming solve readiness. |
| `DYN-W4-STEADY-VECTOR-ADMITTED` | remains blocked pending source-calibrated parameter values and steady equations. |
| `DYN-W5-IMPLEMENTATION-READY-MOD` | remains rejected for current evidence. |

## Chapter Readiness Delta

Dynare portfolio readiness improves from:

```text
source_parity_diagnostic_with_blocked_promotion_badges
```

to:

```text
source_parity_diagnostic_with_parameter_function_parity_child_and_source_calibration_demoted
```

The chapter gains a concrete promotion-gate reason: the lead broad branch is not source-calibrated.
This is useful because it prevents the next agent from treating static parse/count/timing survival
as evidence of an admitted steady state.

## Next Research Operations

1. Materialize a machine-readable YAML `parafunc` value ledger for all parameters used in the lead
   branch.
2. Compare branch-required parameters to YAML `parafunc` coverage and mark absent objects.
3. Derive a candidate steady vector only after parameter materialization and equation closures are
   explicit.
4. Do not create a new `.mod` branch unless it encodes a clearly stated hypothesis world and
   improves at least one badge beyond text-source parity.
