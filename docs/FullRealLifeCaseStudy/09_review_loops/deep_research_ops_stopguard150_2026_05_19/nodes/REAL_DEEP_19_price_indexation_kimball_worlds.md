# REAL-DEEP-19 Packet: Price Indexation And Kimball Worlds

Date: 2026-05-19
Operation id: `OP-107`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CALVO-PRICE-INDEXATION-KIMBALL-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation separates the price Phillips curve into two hypothesis families that were previously
blurred: indexation timing and Kimball curvature. The goal is to prevent the proved `kappa` algebra
from being overread as a complete Calvo derivation.

## Source Witnesses

- Non-adjusting firms index prices to a weighted average of last-period inflation and steady-state
  inflation:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1841-1847`.
- The relative-price demand object is governed by `G`:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1869-1875`.
- Kimball assumptions on `G` imply non-constant elasticity:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1910-1913`.
- YAML price Phillips curve:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:40-41`.
- YAML coefficient:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:184`.

## Hypothesis Worlds

| World | Status | Evidence / blocker |
| --- | --- | --- |
| `PRICE-INDEXATION-BGS` | `admitted_as_source_world` | paper and YAML both contain lagged inflation/indexation terms. |
| `PRICE-NO-INDEXATION` | `rejected_for_BGS_yaml` | YAML line 41 contains `i_p*Pi(-1)` and denominator `1+betabar*gamma*i_p`. |
| `PRICE-KIMBALL-CURVATURE` | `admitted_as_required_mapping` | paper invokes `G` and Kimball assumptions; YAML `kappa` denominator contains curvature/markup terms. |
| `PRICE-DIXIT_STIGLITZ_ONLY` | `rejected_as_default_for_BGS` | would omit the Kimball denominator objects that BGS explicitly retains. |
| `PRICE-COEFFICIENT-PROOF-SUFFICIENT` | `rejected` | coefficient equality does not derive the reset problem or aggregate index. |

## Chapter Claim Boundary

The chapter may now say:

```text
The BGS price equation is not a generic textbook Calvo equation pasted into the model.
It uses BGS-specific indexation and a Kimball curvature denominator. The YAML coefficient
matches the rendered coefficient algebraically, but the primitive derivation must still
show how C.12-C.14 generate the reset-price FOC and the aggregate index law.
```

The chapter may not say:

```text
The price Phillips curve has been derived from primitives.
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| no-indexation price world | `rejected_for_BGS` |
| constant-elasticity-only price world | `rejected_for_BGS` |
| BGS indexation/Kimball world | `admitted_as_required_child_world` |
| primitive price derivation | `blocked_pending_reset_FOC_and_index_law` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
price_calvo_hypothesis_worlds_ranked_with_indexation_and_kimball_boundaries
```

This gives Phase 10 a sharper prose section: the reader can see which price-Calvo worlds are
already excluded and which primitive mapping remains.
