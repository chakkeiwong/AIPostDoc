# DYN-DEEP-02 Packet: Full Parameter-Function Comparison For `iter07-b`

Date: 2026-05-19
Primary node: `DYN-DEEP-01`
Child nodes: `CH-DYN-SS-01a-PARAMFUNC-PARITY`, `CH-DYN-SS-01b-STEADY-VECTOR`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation expands OP-006 from a sample comparison into a full branch-required parameter
comparison for `bgs-branch-iter07-b`. The result is a harder promotion veto: the branch is not just
partly uncalibrated; most branch parameter assignments differ from the source-implied YAML values.

This operation still does not run Dynare, pydsge, determinacy, or likelihood code. It is a source
calibration ledger for the diagnostic `.mod` portfolio.

## Sources

- YAML parameter and `parafunc` blocks:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:160-295`.
- Branch parameter assignments:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:274-351`.
- Branch static diagnostics:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.

## Comparison Ledger

| Parameter | YAML/source value | iter07-b value | Status |
| --- | ---: | ---: | --- |
| `LAMB_K` | 0.9243600414 | 0.5 | `diff` |
| `NU_K` | 0.01107993816 | 0.2 | `diff` |
| `NU_B` | 0.002836774418 | 0.1 | `diff` |
| `NU_N` | 1.448846766 | 1 | `diff` |
| `NU_CBL` | 1.336732407 | 0.05 | `diff` |
| `MU` | 0.01213202622 | 0.3 | `diff` |
| `OM` | 1.448846766 | 1 | `diff` |
| `betabar` | 0.9913687988 | 1 | `diff` |
| `theta` | 0.95 | 0.95 | `match` |
| `gamma` | 1.004123 | 1 | `diff` |
| `RK` | 1.016420347 | 1.01 | `diff` |
| `R` | 1.008706347 | 1 | `diff` |
| `RB` | 1.010681347 | 1.005 | `diff` |
| `QB` | 1.121033897 | 1 | `diff` |
| `BB_Y` | 0.788 | 0.25 | `diff` |
| `KB_Y` | 2.294765877 | 5 | `diff` |
| `RCBL` | 0.9945548124 | 1 | `diff` |
| `Y` | 0.2283780092 | 1 | `diff` |
| `D_Y` | 1.589070294 | 2 | `diff` |
| `N_Y` | 1.589070294 | 3 | `diff` |
| `N_N` | 0.05416451839 | 0.1 | `diff` |
| `omega` | 0.01711310032 | 0.02 | `diff` |
| `lamb_cbl` | 2 | 0.1 | `diff` |
| `lamb_b` | 0.2366620536 | 0.05 | `diff` |
| `pac` | 1 | 1 | `match` |
| `KH` | 0.5240740625 | 5 | `diff` |
| `BH` | 0.5398856137 | 2 | `diff` |
| `K` | 1.048148125 | 10 | `diff` |
| `B` | 0.719847485 | 8 | `diff` |
| `KB` | 0.5240740625 | 5 | `diff` |
| `BB` | 0.1799618712 | 2 | `diff` |
| `G_Y` | 0.18 | 0.18 | `match` |
| `B_Y` | 3.152 | 3 | `diff` |
| `kap_tau` | 0.1 | 0.1 | `match` |
| `mat` | 0.975 | 0.975 | `match` |
| `rho_lk` | 0.9 | 0.9 | `match` |
| `rho_cbl` | 0.5 | 0.5 | `match` |
| `rho_qe_b1` | 1.5 | 1.5 | `match` |
| `rho_qe_b2` | -0.5225 | -0.5 | `diff` |
| `rho_qe_k1` | 1.5 | 1.5 | `match` |
| `rho_qe_k2` | -0.5225 | -0.5 | `diff` |
| `K_Y` | 4.589531754 | 10 | `diff` |
| `rho` | 0.8 | 0.8 | `match` |
| `phi_pi` | 1.7 | 1.7 | `match` |
| `phi_y` | 0.125 | 0.125 | `match` |
| `phi_dy` | 0.125 | 0.125 | `match` |
| `phi_sprd` | 0 | 0 | `match` |
| `rho_u` | 0.8 | 0.85 | `diff` |
| `rho_g` | 0.8 | 0.85 | `diff` |
| `rho_gz` | 0.01 | 0 | `diff` |
| `rho_i` | 0.5 | 0.3 | `diff` |
| `rho_p` | 0.7 | 0.3 | `diff` |
| `rho_z` | 0.7 | 0.9 | `diff` |
| `rho_r` | 0.5 | 0.5 | `match` |
| `rho_w` | 0.7 | 0.3 | `diff` |
| `mu_p` | 0.01 | 0.1 | `diff` |
| `mu_w` | 0.01 | 0.1 | `diff` |
| `phiss` | 6 | 1 | `diff` |
| `MC` | 0.9 | 1 | `diff` |
| `MPK` | 0.04142034748 | 0.3 | `diff` |
| `delta` | 0.025 | 0.025 | `match` |
| `psi` | 0.8 | 0.5 | `diff` |
| `kappa` | 0.01443717388 | 0.05 | `diff` |
| `i_p` | 0.4 | 0.5 | `diff` |
| `k_1` | 0.0290034189 | 0.1 | `diff` |
| `alpha` | 0.1901 | 0.33 | `diff` |
| `Phi_p` | 1.8 | 1 | `diff` |
| `C_Y` | 0.6863390667 | 0.6 | `diff` |
| `I_Y` | 0.1336609333 | 0.22 | `diff` |
| `rkky` | 0.1901 | 0.02 | `diff` |
| `h` | 0.7 | 0.5 | `diff` |
| `sig_c` | 1.5 | 1.5 | `match` |
| `c_2` | 1.072753633 | 1 | `diff` |
| `sig_l` | 1.5 | 2 | `diff` |
| `lamda` | 0 | 0.25 | `diff` |
| `i_w` | 0.4 | 0.5 | `diff` |
| `kappa_w` | 0.03255760865 | 0.05 | `diff` |
| `LEV` | 2 | 4 | `diff` |

## Result

Only 15 of the 78 compared branch-required parameter assignments match the source-implied YAML
values at this precision:

```text
theta, pac, G_Y, kap_tau, mat, rho_lk, rho_cbl, rho_qe_b1, rho_qe_k1,
rho, phi_pi, phi_y, phi_dy, phi_sprd, rho_r, delta, sig_c
```

The remaining branch values either use deliberate placeholders or simplified diagnostic values.
This confirms that the branch report's caveat is not cosmetic: `iter07-b` is a static source-parity
diagnostic branch, not a source-calibrated candidate.

## Badge Delta

| Badge | Status | Evidence |
| --- | --- | --- |
| parameter_inventory | `pass_static` | 78 branch-required parameters compared. |
| source_calibration_parity | `fail_for_iter07b_placeholders` | most branch assignments differ from YAML-implied values. |
| parameter_function_materialization | `partial_source_evaluated` | YAML formulas evaluated outside Dynare; not written into a branch. |
| steady_state | `blocked_pending_source_calibrated_steady_vector` | no source-calibrated vector has been admitted. |
| residual | `demoted_to_placeholder_residual_only` | zero-placeholder residual cannot be interpreted under source parameters. |
| implementation_ready_mod | `rejected` | source calibration, steady state, determinacy, OBC, data, and likelihood gates do not pass. |

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `DYN-W1-ITER07B-TEXT-SOURCE-PARITY` | survives as lead broad diagnostic source branch. |
| `DYN-W2-ITER07B-SOURCE-CALIBRATED` | rejected for the existing branch file. |
| `DYN-W3-YAML-PARAFUNC-MATERIALIZED-BRANCH` | expanded as the next honest diagnostic candidate if `.mod` work resumes. |
| `DYN-W4-ZERO-PLACEHOLDER-STEADY-STATE` | rejected as a steady-state claim. |

## Tool-Design Requirement

Owner MCP: `DynareMCP`.

Capability needed: `yaml_parafunc_materializer`.

Acceptance test:

Given the BGS YAML and a candidate `.mod`, the tool should emit a machine-readable table:

```text
parameter_name,
yaml_source_formula_or_value,
candidate_assignment,
match_status,
relative_error,
dependency_chain,
badge_implication
```

and reject source-calibration promotion when required branch parameters differ from YAML-implied
values without an explicit hypothesis-world reason.

## Chapter Readiness Delta

Dynare portfolio readiness improves from:

```text
source_parity_diagnostic_with_parameter_function_parity_child_and_source_calibration_demoted
```

to:

```text
source_parity_diagnostic_with_full_parameter_mismatch_ledger_and_materialized_branch_child
```

This is thesis-useful because it prevents future synthesis from quietly treating the broadest
diagnostic `.mod` as a calibrated model candidate.
