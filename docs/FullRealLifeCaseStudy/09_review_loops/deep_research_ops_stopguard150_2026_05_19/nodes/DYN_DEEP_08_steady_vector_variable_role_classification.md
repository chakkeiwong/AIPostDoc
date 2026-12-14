# DYN-DEEP-08 Packet: Steady-Vector Variable Role Classification

Date: 2026-05-19
Operation id: `OP-052`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-STEADY-VECTOR-CANDIDATE-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation classifies the lead branch variables by steady-vector role. It does not admit a
steady vector. It separates variables that are naturally zero-deviation objects from variables whose
absolute level, normalization, or OBC regime must be supplied before a residual/steady badge can be
meaningful.

## Source Witnesses

- Lead branch symbol table:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/extract_symbol_table.json`.
- Lead branch report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.
- YAML variable declarations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:9-10`.
- Steady-vector promotion gate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_06_steady_vector_promotion_gate_packet.md`.

## Role Classes

| Role class | Examples | Steady-vector requirement |
| --- | --- | --- |
| log-deviation real variables | `y`, `c`, `i`, `w`, `mc`, `keff`, `k`, `l` | zero deviation may be plausible but must be tied to source normalization |
| helper growth variables | `dy`, `dc`, `di`, `dw` | zero only if balanced-growth path and helper equations are active |
| financial deviations | `n`, `nn`, `nu_k`, `nu_b`, `nu_n`, `omeg`, `mu`, `q`, `qb`, `rk`, `rb`, `rd` | zero-deviation convention must be reconciled with source-calibrated steady levels |
| QE/OBC variables | `r`, `rn`, `cbl`, `eps_qe_b_GDP`, `eps_qe_k_GDP`, `x_bar` as parameter object | requires regime assumption and baseline `phi_qe` policy |
| flexible-side variables | `yf`, `cf`, `i_f`, `kf`, `wf`, `rrf` | require separate flexible-equilibrium normalization |
| shocks and exogenous processes | `eps_p`, `eps_w`, `eps_r`, `eps_i`, `z`, `g`, `u`, `lamb_k` | zero-deviation status depends on shock process means |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| all zero initvals are an admitted steady vector | `rejected` |
| variable role classification for steady-vector candidate | `specified` |
| source-calibrated steady-vector candidate | `blocked_pending_value_emitter` |
| residual badge under source calibration | `blocked` |

## Next Child Node

```text
CH-DYN-STEADY-VECTOR-VALUE-TRACE-01
```

This child must assign each branch variable either a source-zero deviation convention, a nonzero
absolute steady value, or an explicit blocker.

