# BANK-DEEP-04 Packet: Primitive Source Alignment For C.69-C.77

Date: 2026-05-19
Primary node: `BANK-DEEP-01`
Child nodes: `CH-BANK-C75-SOURCE-ADJUDICATION`, `CH-BANK-C77-SOURCE-RUNTIME-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation aligns the banking primitive source equations with the YAML C.69-C.77 block. It does
not certify a final corrected banking model. It sharpens which disagreements are true branch
questions and which are supported by common primitive structure.

## Source Witnesses

- Bank balance sheet and value function source:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:2671-2805`.
- Linearized banking equations:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:3153-3228`.
- YAML banking block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:51-68`.
- YAML banking steady-state parameters:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:191-204`.

## Alignment Table

| Source object | YAML/linearized object | Status |
| --- | --- | --- |
| bank balance sheet `QK + QbB = N + D + Lq` | C.71/C.76 balance-sheet terms | `source_origin_admitted` |
| incentive constraint with divertible capital/bonds and liquidity term | C.69-C.71, `mu`, `lamb_k`, `lamb_b`, `cbl` terms | `source_origin_admitted` |
| banker SDF/value recursion | C.72-C.75 | `source_origin_admitted_with_C75_sign_debt` |
| old-bank net worth law | C.76 | `source_origin_admitted` |
| new-bank entry proportional to last-period bank-held assets | paper-style C.77 | `source_origin_admitted` |
| YAML aggregate C.77 using aggregate `k,b` | YAML C.77 line 68 | `source_runtime_gap` |

## New Research Delta

Earlier banking packets proved local algebra or sign branches. This packet adds a primitive-source
map showing that:

1. C.69-C.76 are not isolated YAML inventions; they have paper primitive roots.
2. C.77 is the main unresolved source/runtime fork because the paper source describes new banks'
   starting capital as a share of last-period banking-sector asset holdings, while YAML line 68 uses
   aggregate `k(-1)` and `b(-1)`.
3. C.75 remains a sign/source-adjudication problem, not a reason to discard the whole banking
   primitive structure.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `BANK-C69-C76-HAVE-PRIMITIVE-ROOTS` | admitted. |
| `BANK-C77-PAPER-BANK-HELD-SOURCE` | strengthened. |
| `BANK-C77-YAML-AGGREGATE-RUNTIME-CHOICE` | survives as implementation/runtime world requiring explanation. |
| `BANK-C75-PAPER-PLUS-FINAL-TYPO` | still blocked. |
| `BANK-WHOLE-BLOCK-UNSUPPORTED` | rejected. |

## Chapter Readiness Delta

Banking readiness improves to:

```text
banking_primitive_source_map_with_C75_C77_forks_isolated
```

The banking chapter is closer to a partial thesis section because it now has a clean primitive
origin map and a smaller set of unresolved forks.
