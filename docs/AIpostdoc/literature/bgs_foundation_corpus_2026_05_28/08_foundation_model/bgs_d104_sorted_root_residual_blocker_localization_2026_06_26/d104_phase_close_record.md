# D104 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D104_QE_CAPITAL_ROOT_COMPANION_NODE_NOMINATED
```

D104 was a deterministic residual-blocker localization after the D103 sorted
bond-root repair. It compared D103 sorted-root diagnostics against the D94
baseline, mapped remaining offenders to source/YAML roles, and selected the
next safe source-backed runtime node.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| D103 entry verdict | `D103_SORTED_ROOT_WINS_FOR_NEXT_PROTOCOL` |
| top residual parameter | `sig_i`, R-hat `1.6163023460378547`, worsened by `0.2878049703160994` versus D94 |
| top residual family | `investment_nominal_policy` |
| companion QE-root evidence | `rootk2` rank `8`, R-hat `1.5002440806321924`, worsened by `0.08411263524339652` versus D94 |
| source anchor | YAML has parallel `rootk1/rootk2 -> rho_qe_k1/rho_qe_k2` and `CB_Loans = eps_qe_k_GDP` block |
| loan-quality block | improved versus D94 (`rho_lk`, `sig_lk`) |
| bond-QE roots | improved versus D94 (`rootb1`, `rootb2`) but `sig_qe_b` remains high |

## Interpretation

D104 does not claim the largest remaining issue is the capital-QE root block.
The largest family is investment/nominal-policy. However, the capital-QE root
block is the closest legitimate delta from D103: it is structurally parallel to
the just-tested bond-QE root block, has direct source/YAML anchors, and has a
top-10 residual offender (`rootk2`) that worsened when only bond roots were
sorted.

The next frontier is therefore a bounded dual-QE sorted-root runtime diagnostic:

```text
D105_DUAL_QE_SORTED_ROOT_RUNTIME_DIAGNOSTIC
```

If D105 does not materially improve the residual surface, the next fallback is
the investment/nominal-policy source audit and runtime delta rather than
another blind sampler-length rung.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No source YAML/data/model edit.
No final BGS truth.
No final code/doc gate pass.
No shock extraction.
No counterfactual.
No overall project completion.
```
