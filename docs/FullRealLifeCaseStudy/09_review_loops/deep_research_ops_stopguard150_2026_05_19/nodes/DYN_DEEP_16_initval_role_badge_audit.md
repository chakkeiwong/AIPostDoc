# DYN-DEEP-16 Packet: Initval Role Badge Audit

Date: 2026-05-19
Operation id: `OP-088`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-INITVAL-ROLE-BADGE-AUDIT-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation audits the iter07-b `initval` block against the variable-role classification and the
new OBC evidence. It does not evaluate residuals or run Dynare. It records which zeros are plausible
log-deviation conventions and which zeros are regime/data/source-trace blockers.

## Source Witnesses

- Iter07-b `initval` block:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:353-390`.
- Variable-role classification:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_08_steady_vector_variable_role_classification.md`.
- Source steady-value trace contract:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_10_source_steady_value_trace_contract.md`.
- OBC no-runtime promotion certificate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/OBC_DEEP_09_no_runtime_promotion_certificate.md`.

## Initval Role Audit

| Initval class | Examples | Current evidence | Badge implication |
| --- | --- | --- | --- |
| plausible log-deviation zeros | `c`, `i`, `y`, `w`, `mc`, `mpk`, `keff`, `l` | zero may be meaningful under explicit log-deviation normalization | `diagnostic_zero_convention_possible` |
| financial deviation zeros | `rk`, `rb`, `rd`, `q`, `qb`, `n`, `omeg`, `mu` | source levels and spreads differ; zero needs source-value trace and convention | `blocked_for_steady_badge` |
| household/banking portfolio zeros | `kh`, `bh`, `kb`, `bb`, `b`, `k` | source/branch portfolio scales differ sharply | `blocked_for_source_calibrated_residual` |
| OBC/QE zeros | `r`, `rn`, `cbl`, `eps_qe_b_GDP`, `eps_qe_k_GDP` | regime and downstream gap semantics now explicit but runtime trace absent | `blocked_for_OBC_runtime` |
| shock/process zeros | `eps_p`, `eps_w`, `eps_i`, `eps_r`, `z`, `g`, `u` | zero-mean process convention plausible, but not a solved steady vector | `diagnostic_only` |
| flexible-side zeros | `yf`, `cf`, `i_f`, `kf`, `wf`, `rrf`, `qf`, `rkf` | flexible equilibrium normalization not separately admitted | `blocked_for_full_steady_vector` |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| all zero initvals are a valid steady vector | `rejected` |
| some zero initvals may be valid log-deviation conventions | `admitted_with_normalization_requirement` |
| OBC/QE zeros are harmless in all branches | `rejected` |
| source-calibrated steady badge | `blocked` |

## `.mod` Badge Delta

| Badge | Status after this operation |
| --- | --- |
| initval_zero_convention | `partial_diagnostic` |
| source_calibrated_steady_vector | `blocked` |
| OBC_regime_initval | `blocked_pending_typed_runtime_or_trace` |
| determinacy | `not_attempted_blocked_before_steady_badge` |

## Chapter Readiness Delta

Dynare readiness improves to:

```text
initval_zero_roles_audited_steady_badge_blocked_precisely
```

This prevents zero-placeholder residual smoke from being promoted while preserving the useful parts
of log-deviation initialization.
