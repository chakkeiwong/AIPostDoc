# HH-DEEP-14 Packet: RANK/H2M Aggregation Contract

Date: 2026-05-19
Operation id: `OP-064`
Primary node: `HH-DEEP-01`
Selected node: `CH-HH-RANK-H2M-AGGREGATION-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation isolates the aggregation bridge between the Ricardian household block, the hand-to-
mouth household block, and aggregate consumption/labor. The household chapter was previously blocked
partly because local C.52/C.57 claims did not explain how `c_r`, `c_h2m`, `l_r`, and `l_h2m` feed
the aggregate variables used elsewhere.

It does not prove the full heterogeneous-agent household problem. It creates a precise YAML-backed
aggregation contract and certified algebraic identities for the aggregate mixture.

## Source Witnesses

- YAML household block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:27-33`.
- YAML variable list:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:9`.
- Primitive multiplier boundary:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_09_primitive_multiplier_boundary_packet.md`.

## Contract Rows

| Object | YAML witness | Contract role |
| --- | --- | --- |
| Ricardian consumption | `c_r` Euler equation | forward-looking household subblock |
| H2M consumption | `c_h2m = w + l_h2m` | hand-to-mouth current-income rule |
| Ricardian wage/MRS | `wh` equation with `c_r`, `l_r` | labor MRS for Ricardian block |
| H2M wage/MRS | `wh` equation with `c_h2m`, `l_h2m` | labor MRS for H2M block |
| aggregate labor | `l = lamda*l_h2m+(1-lamda)*l_r` | weighted mixture |
| aggregate consumption | `c = lamda*c_h2m+(1-lamda)*c_r` | weighted mixture |

## Certified Algebraic Identities

MathDevMCP certified:

```text
lamda*c_h2m+(1-lamda)*c_r == c_r + lamda*(c_h2m-c_r)
```

and:

```text
lamda*l_h2m+(1-lamda)*l_r == l_r + lamda*(l_h2m-l_r).
```

Backend: `sympy`.
Status: `equivalent`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| YAML contains explicit RANK/H2M aggregation rows | `admitted` |
| aggregate `c` and `l` are pure Ricardian variables | `rejected` |
| aggregation bridge is sufficient for full household primitive derivation | `rejected_current_evidence` |
| chapter can state aggregate-mixture contract | `admitted_with_limits` |

## Chapter Readiness Delta

Household readiness improves to:

```text
rank_h2m_aggregation_contract_admitted_primitive_derivation_still_blocked
```

This contract prevents the chapter from treating local Ricardian C.52/C.57 proofs as aggregate
household proofs.
