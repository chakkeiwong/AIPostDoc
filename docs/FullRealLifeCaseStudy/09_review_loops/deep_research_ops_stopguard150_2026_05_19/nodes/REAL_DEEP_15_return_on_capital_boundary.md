# REAL-DEEP-15 Packet: Return-On-Capital Boundary

Date: 2026-05-19
Operation id: `OP-078`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-RETURN-ON-CAPITAL-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation records the exact boundary for the return-on-capital equation C.62. The paper and
YAML share the same local structure, but the full primitive derivation requires the rental return,
capital price, utilization, and marginal product normalization. This packet prevents the chapter from
mistaking a source/YAML structural match for a full derivation.

## Source Witnesses

- Paper C.62:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2272-2276`.
- YAML return-on-capital equation:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:20-21`.
- Effective-capital/marginal-cost packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_13_effective_capital_marginal_cost_mapping.md`.
- Utilization/MPK packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/REAL_DEEP_14_utilization_mpk_inversion_certificate.md`.

## Local Structure

YAML writes:

```text
RK*rk = MC*MPK*(mc+y-keff) + (1-delta)*q - RK*q(-1).
```

Paper C.62 has the same objects:

```text
R^k r^k_t = MC*MPK(mc_t + y_t - k_t) + (1-delta)q_t - R^k q_{t-1}.
```

The structural source/YAML match is admitted, with the effective-capital mapping from OP-076.

## Tool Diagnostic

MathDevMCP again did not apply an equation assumption as a rewrite when asked to prove the
return-on-capital equation from the same equation as an assumption. This is the same assumption-
rewrite limitation recorded in earlier household and real-side packets, not evidence against the
source/YAML match.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| return-on-capital source/YAML structural match | `admitted_with_effective_capital_mapping` |
| full primitive rental-return derivation | `blocked` |
| equation-assumption rewrite tool gap | `reaffirmed` |
| return equation ready for implementation badge | `rejected_current_evidence` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
return_on_capital_structure_admitted_primitive_derivation_blocked
```

This gives the chapter a precise return-on-capital subclaim without overstating primitive proof.
