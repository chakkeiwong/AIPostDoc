# BANK-DEEP-17 Packet: C.71 Rewrite Boundary After Source Review

Date: 2026-05-19
Operation id: `OP-118`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C71-REWRITE-BOUNDARY-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation revisits C.71 after the branch timing audit. It records the source-supported static
FOC status and the remaining proof-tool rewrite boundary. It does not upgrade C.71 to full global
banking admission.

## Source Witnesses

- Incentive-compatibility constraint C.27 and value-function guess C.28:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2040-2058`.
- Linearized C.69-C.71:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2320-2336`.
- YAML C.71-like equation:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:50-56`.
- Branch timing audit:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c71_c76_timing_normalization_audit.md`.

## MathDevMCP Rewrite Attempt

I attempted a direct residual check of the C.71-style equation under an equation-form assumption.
MathDevMCP/SymPy returned `unverified` because the equation assumption was not applied as a rewrite.

This is a proof-tool boundary, not evidence against C.71. It matches the equation-assumption rewrite
gap observed in real-side and household proof work.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| C.71 is represented as a static incentive-constraint FOC in branch diagnostics | `source_heuristic_supported` |
| C.71 source objects exist in C.27-C.28/C.69-C.71 | `admitted_source` |
| direct residual proof via equation-assumption rewrite | `blocked_by_tool_gap` |
| full C.71 global banking admission | `blocked_pending_rewrite_and_timing_admission` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C71_static_FOC_source_supported_rewrite_boundary_materialized
```

This packet prevents C.71 from remaining a vague gate while preserving the distinction between local
source support and full banking-chapter proof.
