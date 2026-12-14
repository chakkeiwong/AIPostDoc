# Line-64 Witness Comparison Table

Date: 2026-06-10

Artifact class:

```text
line64_witness_comparison_table
```

## Comparison

| comparison row | printed/PDF witness | YAML/code witness | local source/TeX witness | diagnostic branch witness | consequence |
| --- | --- | --- | --- | --- | --- |
| sign on lagged deposit-rate term | positive in rendered C.75 per `L64W-PDF-C75` | negative in YAML line 64 per `L64W-YAML-L64` | no local TeX/source witness found per `L64W-TEX-ABSENCE` | mostly YAML-minus with one plus branch per `L64W-DIAG-MOD-CENSUS` | conflict remains live |
| lag/timing | C.24 and C.75 support lagged deposit-rate context; C.34/C.37 support SDF timing context | YAML lines 64/66 use lagged `rd(-1)` context | no author source to adjudicate source-generation path | diagnostic branches encode sign worlds, not source proof | lag plausible; sign unresolved |
| source authority | visible paper is direct print witness | YAML is code/spec witness | local source absence blocks TeX adjudication | diagnostic `.mod` portfolio is downstream/local | no single witness class dominates |
| branch preservation | supports `L64-B` and hazard `L64-C` | supports `L64-A` and timing context | supports keeping unresolved `L64-C` | supports ranking YAML-minus without deleting plus | retain `L64-A/B/C` |
| readiness implication | no model-file readiness | no YAML edit authorization | no source-erratum resolution | no runtime/executable readiness | no-run planning only |

## Branch Evidence Matrix

| branch_id | supporting witnesses | contradicting or limiting witnesses | current status |
| --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L64W-YAML-L64`; `L64W-YAML-L66`; `L64W-PDF-C24-C34-C37`; `L64W-DIAG-MOD-CENSUS` | `L64W-PDF-C75`; no local TeX/source adjudication | leading no-run code/Euler hypothesis, uncertified |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `L64W-PDF-C75`; plus branch in `L64W-DIAG-MOD-CENSUS` | YAML line 64 and diagnostic majority are negative; no source-generation proof | retained paper-print stress branch |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | C.75 sentence/timing hazard; `L64W-TEX-ABSENCE`; node card unresolved certificate | none resolves it locally | conservative unresolved placeholder |

## Witness Table Verdict

```text
LINE64_WITNESS_COMPARISON_COMPLETE_FOR_LOCAL_NO_RUN_SCOPE
L64_A_STRENGTHENED_AS_CODE_EULER_HYPOTHESIS_ONLY
L64_B_RETAINED_AS_PRINTED_SOURCE_WITNESS
L64_C_RETAINED_AS_UNRESOLVED_SOURCE_TIMING_HAZARD
NO_CLEAN_SOURCE_CERTIFICATION
```
