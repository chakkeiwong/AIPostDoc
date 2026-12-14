# BGS D111 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D111_MEAN_L_MEASUREMENT_CONTRACT_NODE_NOMINATED
```

D111 audited the D110 top residual family against BGS paper/YAML/data,
D75/D76 restricted bridge artifacts, and the SW/Pfeifer executable SW2007
baseline before authorizing any runtime variant.

## Evidence

| item | value |
| --- | --- |
| D110 verdict | `D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE` |
| D110 max smoke R-hat | `1.3999056134183565` |
| D110 top residuals | `rho_r`, `rho_p`, `mean_l`, `rho`, `phi_pi`, `sig_l` |
| BGS labor measurement | `Lab = mean_l + l` in source YAML |
| BGS `mean_l` source comment | `mean_l : 0 # demeaned pre-estimation` |
| BGS `Lab` data mean | `-5.34760535207345e-12` |
| BGS `Lab` data standard deviation | `3.4850106781725816` |
| SW/Pfeifer labor observation | `labobs = lab + constelab` |
| SW/Pfeifer `constelab` treatment | estimated parameter in executable SW2007 `.mod` |

The D111 audit finds no small source-backed Taylor-rule, policy-shock, or
price-markup equation edit. BGS and SW/Pfeifer use the same broad nominal-policy
and markup-process structures:

```text
BGS: eps_r = rho_r eps_r(-1) + e_r
BGS: eps_p = rho_p eps_p(-1) + e_p - mu_p e_p(-1)
BGS: rn = rho rn(-1) + (1-rho)(phi_pi Pi + ...)
SW:  ms = crhoms ms(-1) + em
SW:  spinf = crhopinf spinf(-1) + epinfma - cmap epinfma(-1)
SW:  r = crpi(1-crr)pinf + ... + crr r(-1) + ms
```

## Interpretation

The most concrete new issue is not that `mean_l` should be fixed or changed.
Rather, D111 shows that `mean_l` is a live residual dimension despite BGS
labor data being already demeaned. That makes `mean_l` a measurement-contract
or redundant-normalization preflight node, not an immediate repair.

## Non-Claims

```text
no sampler runtime in D111
no source YAML/data/model edit
no posterior convergence
no posterior validity
no final BGS truth
no final code/doc gate pass
```

This is a phase close only. It is not overall project completion.

## Next Frontier

```text
D112_CURRENT_BEST_CONSOLIDATION_AND_MEAN_L_NORMALIZATION_PREFLIGHT
```

D112 should preserve D110 as current-best mechanics evidence, then run a
bounded source-backed preflight that tests whether `mean_l` is harmlessly
redundant, source-required active, or a runtime geometry nuisance. It must not
silently freeze or remove `mean_l` as a model truth claim.
