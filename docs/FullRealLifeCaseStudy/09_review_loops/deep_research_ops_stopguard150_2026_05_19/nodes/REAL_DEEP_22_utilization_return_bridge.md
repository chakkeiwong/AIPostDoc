# REAL-DEEP-22 Packet: Utilization And Return-On-Capital Bridge

Date: 2026-05-19
Operation id: `OP-110`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-UTILIZATION-RETURN-PRIMITIVE-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation connects the utilization cost source, the utilization FOC, and the return-on-capital
equation into one bridge packet. It certifies the local utilization/MPK inverse again with explicit
domain restrictions and states what remains missing for the full return primitive.

## Source Witnesses

- Utilization costs in the intermediate-firm operating profit:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1760-1768`.
- Capital return problem and ex-post return formula C.8:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1771-1783`.
- Labor and utilization FOCs C.9-C.10:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1785-1792`.
- Linear return and utilization equations C.62-C.64:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2272-2285`.
- YAML utilization, MPK, effective capital, and return equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:16-25`.

## Certified Local Identity

MathDevMCP/SymPy certified:

```text
psi/(1-psi) * ((1-psi)/psi * mpk) = mpk
```

under assumptions:

```text
psi != 0
psi != 1
```

This verifies the inverse convention between paper C.64 and YAML line 17. It does not derive the
utilization cost primitive.

## Bridge Map

| Link | Status | Remaining blocker |
| --- | --- | --- |
| utilization cost appears in firm profit | `admitted_source` | source function curvature not parameterized. |
| utilization FOC links marginal utilization cost to marginal product | `admitted_source` | elasticity mapping to `psi/(1-psi)` not derived from a named cost function. |
| paper C.64 and YAML utilization equation are inverse conventions | `proved_algebraically` | requires `psi` domain restrictions. |
| ex-post return formula C.8 feeds linear C.62 | `source_mapped_boundary` | full loglinearization of `Pm`, `Y/K`, utilization cost, q, and depreciation terms is not completed. |
| C.62/YAML return equation | `structural_match_with_boundary` | primitive rental-return coefficient derivation remains open. |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| utilization equation unmapped | `rejected` |
| utilization inverse convention | `proved_algebraically` |
| return-on-capital source bridge | `admitted_as_boundary` |
| full utilization-cost primitive derivation | `blocked` |
| full C.62 return loglinearization | `blocked` |

## Tool Requirement Delta

This packet creates a sharper MathDevMCP requirement:

```text
given a named utilization cost function and parameter-domain assumptions, derive the local
elasticity mapping from C.10 to C.64 and return a typed proof trace, or report the exact
missing cost-function curvature.
```

## Chapter Readiness Delta

Real-side readiness improves to:

```text
utilization_return_bridge_materialized_with_inverse_certificate_and_cost_function_debt
```

The chapter can now connect the utilization and return subclaims without pretending the return
equation has been fully derived from C.8.
