# HH-DEEP-16 Packet: C.52 Multiplier Normalization Ladder

Date: 2026-05-19
Operation id: `OP-111`
Primary node: `HH-DEEP-01`
Selected node: `CH-HH-MULTIPLIER-NORMALIZATION-02`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation turns the household multiplier blocker into a stepwise normalization ladder. It does
not complete the nonlinear household derivation. It records which pieces are source-admitted, which
are locally supported, and which remain missing before C.52 can be fully primitive-derived.

## Source Witnesses

- Household utility C.1:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1673-1689`.
- Household budget C.2:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1708-1714`.
- Euler/SDF and MRS conditions C.3-C.6:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1718-1728`.
- Linearized C.52-C.54:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2228-2242`.
- YAML C.52/C.53/C.54 witnesses:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:26-30,46-48`.
- Prior household primitive boundary:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_09_primitive_multiplier_boundary_packet.md`.

## Ladder

| Step | Status | Evidence / missing object |
| --- | --- | --- |
| utility with external habit | `admitted_source` | C.1 contains `C_i,t - h C_{t-1}`. |
| real budget with deposits and portfolio assets | `admitted_source` | C.2 contains deposits, capital claims, bonds, taxes, wages, profits. |
| multiplier route from budget to Euler/SDF | `admitted_route` | C.3 gives the Euler/SDF condition. |
| deposit return and Fisher decomposition | `source_mapped` | C.53-C.54 and YAML lines 47-48. |
| `h/gamma` Euler convention | `locally_supported` | C.52 rendered witness and YAML line 27. |
| labor-gap term in C.52 | `partially_mapped` | C.52 contains `(l_t - E_t l_{t+1})`; exact RANK/H2M scaling remains open. |
| complete multiplier normalization | `blocked` | needs full balanced-growth derivation of marginal utility and aggregation. |

## Rejected Shortcut

The following shortcut is rejected:

```text
C.52 and YAML both use h/gamma -> full household multiplier derivation is complete
```

The convention is strong local evidence, but it does not derive the full coefficient on labor or the
RANK/H2M aggregation split.

## Chapter Readiness Delta

Household readiness improves to:

```text
C52_multiplier_normalization_ladder_materialized_with_labor_and_aggregation_debt
```

The chapter can now state why `h/gamma` is the leading Euler convention while preserving the exact
remaining multiplier work.
