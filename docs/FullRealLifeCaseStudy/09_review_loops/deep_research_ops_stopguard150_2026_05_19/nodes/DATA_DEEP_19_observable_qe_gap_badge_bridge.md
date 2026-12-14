# DATA-DEEP-19 Packet: Observable QE Gap Badge Bridge

Date: 2026-05-19
Operation id: `OP-123`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-QE-GAP-BADGE-BRIDGE-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation links the observable QE rows to the OBC/QE and Dynare `.mod` badge blockers. It asks
what the measurement chapter must preserve before a candidate branch can support policy or
likelihood claims involving QE observables.

## Source Witnesses

- YAML observables:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- YAML QE transforms and aggregate QE:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:131-136`.
- YAML QE feedback equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-141`.
- Iter07-b QE transforms and branch AR(2) laws:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:234-254`.

## Observable Bridge

| Observable | Model object | Immediate transform source | Hidden badge dependency | Current claim limit |
| --- | --- | --- | --- | --- |
| `CB_Bonds_10Y` | `eps_qe_b_GDP` | `QB*B_Y/4*eps_qe_b` | source values for `QB`, `B_Y`; state-order; nonzero OBC gap if feedback world | diagnostic observation row only |
| `CB_Loans` | `eps_qe_k_GDP` | `K_Y/4*eps_qe_k` | source values for `K_Y`; state-order; nonzero OBC gap if feedback world | diagnostic observation row only |
| `CBL` | `cbl` | `0 + cbl` and AR(1) process | CBL source scale, data normalization, OBC/data bridge | diagnostic observation row only |
| `qe_all` | `eps_qe_b_GDP + eps_qe_k_GDP + cbl` | aggregate definition, not an observable row in YAML | all three component badges | chapter explanatory object only |

## Rejected Shortcuts

| Shortcut | Verdict | Reason |
| --- | --- | --- |
| observable row exists, therefore likelihood row is production-ready | `rejected` | solved state order and helper expansion remain blocked |
| baseline zero-phi means QE observables are measurement-only forever | `rejected` | nonzero policy-counterfactual worlds still require `r-rn` propagation |
| CBL observable proves CBL banking scale | `rejected` | source scale, data normalization, and OBC/steady badges remain distinct |
| AR(2) QE branch proves source policy semantics | `rejected` | direct feedback objects are absent from iter07-b |

## Badge Consequences

| Badge | Status after this operation |
| --- | --- |
| observation row candidate | `admitted_diagnostic` |
| production observation matrix | `blocked_state_order_and_helper_expansion` |
| QE policy measurement | `blocked_nonzero_feedback_world_trace` |
| CBL measurement normalization | `blocked_cross_chapter_scale_contract` |
| likelihood readiness | `rejected_current_evidence` |

## Chapter Readiness Delta

Data readiness improves to:

```text
observable_qe_gap_badge_bridge_materialized_data_obc_dynare_dependencies_explicit
```

This prevents the measurement chapter from treating observable availability as policy/OBC or
likelihood readiness.
