# BANK-DEEP-16 Packet: C.77 Runtime And Source-Generation V2

Date: 2026-05-19
Operation id: `OP-117`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C77-RUNTIME-CLOSURE-EVIDENCE-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation sharpens the C.77 bank-held versus aggregate branch with a direct residual form and a
source-generation ranking. It does not label the YAML aggregate world a bug.

## Source Witnesses

- Paper new-bank source C.25:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2019-2024`.
- YAML aggregate-entry line:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:67-68`.
- Market-clearing equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:75-77`.
- Prior C.77 special-case restriction certificate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_12_c77_special_case_restriction_certificate.md`.

## MathDevMCP Residual Certificate

MathDevMCP/SymPy certified:

```text
omega/g*(KB*(q+kb)+QB*BB*(qb+bb))
- omega/g*(KB*(q+k)+QB*BB*(qb+b))
= omega/g*(KB*(kb-k)+QB*BB*(bb-b))
```

under:

```text
g != 0
```

This is the direct residual between the paper bank-held source world and the YAML aggregate world
before substituting market-clearing restrictions.

## Runtime/Source Worlds

| World | Status | Evidence |
| --- | --- | --- |
| `C77-PAPER-BANK-HELD` | `dominant_source_world` | C.25 explicitly says new bankers receive a share of last-period banking-sector asset holdings. |
| `C77-YAML-AGGREGATE-RUNTIME-SHORTCUT` | `survives` | YAML line 68 uses aggregate `k` and `b`; branch reports preserve both worlds. |
| `C77-SPECIAL-CASE-ALIAS` | `admitted_as_restricted_world` | prior restriction certificate makes residual vanish under strong restrictions. |
| `C77-SOURCE-GENERATION-ARTIFACT` | `survives_as_review_debt` | possible if YAML generator substituted aggregate assets. |
| `C77-CODE-BUG` | `blocked` | not claimed without source-generation/runtime evidence. |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| aggregate and bank-held C.77 are generic aliases | `rejected` |
| direct residual form | `proved_algebraically` |
| paper bank-held world | `dominant_source_world` |
| YAML aggregate world | `restricted_or_runtime_world_not_finally_adjudicated` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C77_runtime_source_worlds_ranked_with_direct_residual_certificate
```

The chapter can now present the C.77 branch as a precise runtime/source-generation problem instead
of an unresolved label.
