# BGS Equation To Foundation Map

Date: 2026-06-06

Purpose:

```text
map BGS/SW/method rows to the accepted GK2013 foundation without promoting BGS to primary
```

| map_id | source row / equation family | BGS extension role | GK2013 or SW foundation anchor | derivation obligation anchor | code/no-run anchor | package verdict |
| --- | --- | --- | --- | --- | --- | --- |
| `BGS-MAP-001` | `SEQ-BGS-001`; `SEQ-BGS-002` | model composition and Appendix C scope | `PF-BGS-001`; selected primary remains GK2013 | `DER-DU-001`; `DER-DU-002` | `ALIGN-001` | `framing_only_not_derivation` |
| `BGS-MAP-002` | `SEQ-SW2007-001`; BGS C.66 | resource constraint/imported macro closure | GK closure `SEQ-GK2013-040`; SW source row `SEQ-SW2007-001` | `DER-DU-046`; `BGS-EXT-DER-002` | `ALIGN-020` | `mapped_static` |
| `BGS-MAP-003` | `SEQ-SW2007-002`; BGS C.52 | habit consumption Euler | GK household SDF `SEQ-GK2013-004`; SW source row `SEQ-SW2007-002` | `DER-DU-047`; `BGS-EXT-DER-003` | `ALIGN-008` | `blocked_pending_primitive_derivation` |
| `BGS-MAP-004` | `SEQ-SW2007-003`; `SEQ-SW2007-004`; BGS C.58-C.59 | investment and q dynamics | GK capital producer rows `SEQ-GK2013-033`; `SEQ-GK2013-034` | `DER-DU-048`; `DER-DU-049`; `BGS-EXT-DER-004` | `ALIGN-016`; `ALIGN-015` | `mapped_static_needs_SW_derivation` |
| `BGS-MAP-005` | `SEQ-SW2007-005`; BGS C.60-C.66 | production/utilization/marginal cost | GK production rows `SEQ-GK2013-029` to `SEQ-GK2013-032` | `DER-DU-050`; `BGS-EXT-DER-005` | `ALIGN-014`; `ALIGN-020` | `mapped_static_needs_parameter_mapping` |
| `BGS-MAP-006` | `SEQ-SW2007-006`; `SEQ-SW2007-007`; BGS C.67-C.68 | price/wage Calvo/Kimball block | GK retail/Calvo row `SEQ-GK2013-035`; SW source rows | `DER-DU-051`; `DER-DU-052`; `BGS-EXT-DER-006` | `ALIGN-017`; `ALIGN-021` | `mapped_static_needs_full_price_wage_derivation` |
| `BGS-MAP-007` | `SEQ-SW2007-008`; BGS C.39-C.40, C.80 | notional policy and ZLB | GK Taylor/Fisher rows `SEQ-GK2013-037`; `SEQ-GK2013-038`; method rows for OBC | `DER-DU-053`; `DER-DU-061`; `BGS-EXT-DER-010` | `ALIGN-019`; `ALIGN-024`; `ALIGN-026`; `ALIGN-027` | `mapped_static_no_run` |
| `BGS-MAP-008` | `SEQ-BGS-003`; BGS C.22-C.38 | BGS bank block | GK bank rows `SEQ-GK2013-007` to `SEQ-GK2013-019`; GK2011 lineage `SEQ-GK2011-001` | `DER-DU-057`; `BGS-EXT-DER-007` to `BGS-EXT-DER-009` | `ALIGN-002` to `ALIGN-010`; `ALIGN-023` | `mapped_static_primitive_derivation_blocked` |
| `BGS-MAP-009` | `SEQ-BGS-004`; BGS C.39-C.43 and C.81 | policy, ZLB, QE, CBL | GK LSAP/policy rows `SEQ-GK2013-020` to `SEQ-GK2013-024`; GK policy rows | `DER-DU-058`; `DER-DU-061`; `BGS-EXT-DER-010` to `BGS-EXT-DER-012` | `ALIGN-012`; `ALIGN-019`; `ALIGN-023`; `ALIGN-024` | `mapped_static_no_run_for_ZLB` |
| `BGS-MAP-010` | `SEQ-BGS-005`; BGS C.52-C.68 | BGS nonfinancial linearized block | SW rows `SEQ-SW2007-001` to `SEQ-SW2007-008`; GK closure anchors | `DER-DU-059`; `BGS-EXT-DER-002` to `BGS-EXT-DER-006` | `ALIGN-008`; `ALIGN-014` to `ALIGN-021` | `mapped_static_needs_derivation_expansion` |
| `BGS-MAP-011` | `SEQ-BGS-006`; BGS C.69-C.77 | BGS financial linearized block | GK bank FOC/SDF/net-worth anchors | `DER-DU-060`; `BGS-EXT-DER-008`; `BGS-EXT-DER-009` | `ALIGN-003` to `ALIGN-010` | `mapped_static_needs_linearization_derivation` |
| `BGS-MAP-012` | `SEQ-BGS-008`; BGS C.82-C.85 | QE-to-GDP observable scaling | GK LSAP balance-sheet and market-clearing anchors | `DER-DU-062`; `BGS-EXT-DER-009`; `BGS-EXT-DER-011` | `ALIGN-012`; `ALIGN-022` | `mapped_static_not_empirical_validation` |
| `BGS-MAP-013` | `SEQ-BGS-009`; BGS C.86-C.96 | shock processes | SW/BGS measurement and shock-process extension | `DER-DU-063`; `BGS-EXT-DER-011` | `ALIGN-025` | `mapped_static_not_posterior_evidence` |
| `BGS-MAP-014` | `SEQ-GI2015-001`; `SEQ-BS2020-001`; `SEQ-BS2020-002`; `SEQ-BOEHL2021-001`; `SEQ-CODE-001` | OBC/EnKF/posterior method layer | method boundary only, not economic foundation | `DER-DU-064` to `DER-DU-068`; `BGS-EXT-DER-010`; `BGS-EXT-DER-013` | `ALIGN-026` to `ALIGN-029`; no-run certificates | `blocked_no_run` |

Map verdict:

```text
BGS_EQUATION_TO_FOUNDATION_MAP_CREATED
BGS_EXTENSION_NOT_PROMOTED_TO_PRIMARY_FOUNDATION
```
