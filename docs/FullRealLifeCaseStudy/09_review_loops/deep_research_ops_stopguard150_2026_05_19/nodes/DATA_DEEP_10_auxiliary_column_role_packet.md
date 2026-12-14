# DATA-DEEP-10 Packet: Auxiliary Column Role And Exclusion Policy

Date: 2026-05-19
Operation id: `OP-057`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-AUXILIARY-COLUMNS-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation deepens the auxiliary-column policy. The final CSV contains columns beyond the eleven
paper/YAML observables. This packet records their roles and prevents accidental promotion into the
state-space observation vector.

## Source Witnesses

- Final CSV header and bounded statistics:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.
- MATLAB construction script:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m:153-217`.
- Observation-map candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.

## Auxiliary Columns

| Column | Local panel role | Model-observable status |
| --- | --- | --- |
| `Hours` | labor construction witness before demeaning/scaling policy | `excluded_auxiliary` |
| `CB_Bonds` | Treasury holdings variant shifted by pre-2003 baseline | `excluded_auxiliary_variant` |
| `BAASpread` | alternative spread witness | `excluded_auxiliary_variant` |
| `ACMTP10` | term-premium auxiliary | `excluded_auxiliary_variant` |
| `R10obs` | 10-year Treasury rate auxiliary | `excluded_auxiliary_variant` |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| all final CSV columns are model observables | `rejected` |
| final CSV contains auxiliary construction/variant witnesses | `admitted` |
| observation vector dimension is eleven under paper/YAML contract | `strengthened` |
| auxiliary columns can be used in robustness/world branches | `possible_with_explicit_contract` |

## Chapter Readiness Delta

Data readiness improves to:

```text
auxiliary_column_roles_explicit_observation_dimension_protected
```

This protects the model/data contract from silent dimensional drift.

