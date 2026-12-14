# HH-DEEP-19 Packet: RANK/H2M Multiplier Bridge

Date: 2026-05-19
Operation id: `OP-114`
Primary node: `HH-DEEP-01`
Selected node: `CH-HH-RANK-H2M-MULTIPLIER-BRIDGE-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation connects the multiplier-normalization work to the RANK/H2M split visible in YAML. It
does not claim that the benchmark paper's main household block is fully two-agent in primitives; it
records how the implementation equations split and aggregate household objects.

## Source Witnesses

- Household primitive structure:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1673-1728`.
- YAML Ricardian and H2M consumption/wage equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:26-32,92-98`.
- Prior aggregation contract:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_14_rank_h2m_aggregation_contract.md`.

## Bridge

| Object | YAML evidence | Status |
| --- | --- | --- |
| Ricardian consumption Euler `c_r` | line 27 | `source_mapped_to_saver_Euler` |
| H2M consumption `c_h2m` | line 28 | `current_income_rule_in_implementation` |
| Ricardian wage MRS `wh` | line 29 | `uses_h_over_gamma_world` |
| H2M wage MRS `wh` | line 30 | `uses_h_over_gamma_world` |
| aggregate labor `l` | line 31 | `lamda_weighted_mixture` |
| aggregate consumption `c` | line 32 | `lamda_weighted_mixture` |

## Rejected Shortcuts

| Shortcut | Reason rejected |
| --- | --- |
| aggregate `c` is pure Ricardian consumption | YAML line 32 mixes `c_h2m` and `c_r`. |
| C.52 proof for `c_r` proves aggregate C.52 for all households | H2M current-income rule is distinct. |
| C.57 branch can be decided from aggregate variables alone | both Ricardian and H2M MRS rows use the same implementation convention. |

## Chapter Readiness Delta

Household readiness improves to:

```text
rank_h2m_multiplier_bridge_materialized_with_aggregation_limits
```

This gives the chapter a cleaner implementation-vs-primitive boundary: the YAML household block is
a split implementation system, while the primitive paper source still needs exact aggregation and
normalization assumptions before thesis-grade admission.
