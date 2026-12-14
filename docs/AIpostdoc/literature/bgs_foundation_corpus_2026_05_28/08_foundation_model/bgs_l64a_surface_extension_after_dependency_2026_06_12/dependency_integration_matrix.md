# Dependency Integration Matrix

Date: 2026-06-12

## Purpose

Map the L64A dependency package outputs into the V3 candidate surface rows.

## Matrix

| dependency artifact | result | V3 surface rows updated | effect |
| --- | --- | --- | --- |
| `continuation_bracket_full_derivation.md` | bracket term re-derived under local scaled-deviation convention | `NRP-015A`; referenced by `NRP-012`--`NRP-014` through `omeg(+1)` | removes inherited-bracket limitation from `0.859AA` |
| `sdf_dependency_source_sequence.md` | C.24/C.34/C.35/C.36/C.37/C.75/C.76 sequence mapped | `NRP-012`; `NRP-013`; `NRP-014`; `NRP-015A`; `NRP-016` | gives source/YAML provenance for the dependency chain |
| `l64a_dependency_derivation.md` | L64A propagated through named rows | `NRP-012`; `NRP-013`; `NRP-014`; `NRP-015A`; `NRP-016` | supports L64A as first expansion branch for no-runtime planning |
| `l64b_stress_derivation_notes.md` | printed-positive branch stressed but retained | `NRP-015B`; retained notes on `NRP-012`--`NRP-014` | prevents deletion of printed C.75 branch |
| `l64c_fallback_boundary.md` | unresolved placeholder boundary stated | `NRP-015C`; retained notes on `NRP-012`--`NRP-014` | prevents source-certification overclaim |
| `branch_promotion_table.md` | L64A remains first expansion only | header; `NRP-012`--`NRP-016`; surface verdict | provides package-level decision used by V3 |

## Row-Level Delta From V2 To V3

| row | V2 status | V3 change | branch effect |
| --- | --- | --- | --- |
| `NRP-012` | selected L64A with L64B/L64C retained | adds dependency annotation for shifted `omeg(+1)` under L64A | strengthens L64A planning coherence; does not certify |
| `NRP-013` | selected L64A with L64B/L64C retained | same as NRP-012 for long bonds | strengthens L64A planning coherence; does not certify |
| `NRP-014` | selected L64A with L64B/L64C retained | adds C.37/YAML line 62 timing explanation | strongest timing support for L64A |
| `NRP-015A` | selected branch row | adds bracket derivation and dependency package anchor | repairs inherited-bracket limitation |
| `NRP-015B` | retained stress branch | adds dependency-stress note | retained, not selected |
| `NRP-015C` | retained unresolved branch | adds fallback-boundary note | retained, not selected |
| `NRP-016` | shared guard row in V2 context | promoted into V3 explicit timing-context row with separate CBL flag | supports deposit timing; CBL remains unresolved |

## Integration Verdict

```text
DEPENDENCY_PACKAGE_INTEGRATED_INTO_SURFACE_L64A_V3
NO_BRANCH_DELETED
NO_MODEL_AUTHORING_OR_RUNTIME_AUTHORIZED
```
