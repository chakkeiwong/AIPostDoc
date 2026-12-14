# BGS D110 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE
```

D110 reran the D107 package-local SW/Pfeifer executable capital-shock
convention candidate at a bounded longer smoke length, retaining the D105
dual-QE sorted-root coordinate wrapper.

## Evidence

| item | value |
| --- | --- |
| runner | `run/d110_d107_confirmatory_longer_protocol.py` |
| backend | `run/output/d110_d107_confirmatory_longer_64w256.h5` |
| chain shape | `256 x 64 x 45` |
| finite log probabilities | `16384 / 16384` |
| accepted moves | `5230` |
| D105 max smoke R-hat | `1.6163023460378547` |
| D107 max smoke R-hat | `1.498722706485617` |
| D110 max smoke R-hat | `1.3999056134183565` |
| D110 minus D107 max | `-0.0988170930672605` |
| D110 minus D105 max | `-0.2163967326194982` |
| D110 investment-family max | `1.3354961481599312` |
| D110 `sig_i` smoke R-hat | `1.2735385308521865` |

The D110 top residual ordering is:

```text
rho_r, rho_p, mean_l, rho, phi_pi, sig_l, rho_u, rho_lk, phiss, sig_lk
```

This differs from D107's top ordering:

```text
i_p, rho_u, LEV, sig_l, phiss, phi_sprd, Phi_p, sig_g, phi_pi, rho_p
```

## Interpretation

D110 supports retaining the D107 capital-shock executable-code convention as
the current best package-local mechanics candidate. The investment block moved
again in the right direction under the longer diagnostic, so the next justified
frontier is not another investment-shock runtime edit.

The remaining high residuals now concentrate in the nominal-policy,
price-markup, and labor-observation spine. The most natural D111 frontier is a
source/code/measurement audit of `rho_r`, `rho_p`, `mean_l`, `rho`, `phi_pi`,
and `sig_l` against BGS paper/YAML, the D75/D76 restricted code, and the
SW/Pfeifer executable baseline.

## Non-Claims

```text
no posterior convergence
no posterior validity
no final BGS truth
no source YAML/data/model edit
no BGS paper typo claim
no final code/doc gate pass
no shock extraction
no counterfactual readiness
```

This is a phase close only. It is not overall project completion.

## Next Frontier

```text
D111_NOMINAL_POLICY_LABOR_RESIDUAL_SOURCE_AUDIT
```

D111 must inspect source/code/measurement evidence before any package-local
runtime variant. In particular, it should determine whether `mean_l` is a
harmless normalization because the BGS labor data are already demeaned, or
whether it reveals a measurement-contract mismatch relative to the inherited
SW/Pfeifer `constelab` convention.
