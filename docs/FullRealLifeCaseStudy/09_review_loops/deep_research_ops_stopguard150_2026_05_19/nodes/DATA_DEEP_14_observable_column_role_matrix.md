# DATA-DEEP-14 Packet: Observable Column Role Matrix

Date: 2026-05-19
Operation id: `OP-096`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-OBSERVABLE-COLUMN-ROLE-MATRIX-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation refines the final CSV witness by separating YAML observables, construction
auxiliaries, robustness candidates, and unused local columns. It does not prove raw-source parity or
likelihood readiness. It prevents the observation vector from silently expanding from eleven YAML
observables to all CSV columns.

## Source Witnesses

- Final CSV header:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.
- YAML observable block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- Auxiliary-column role packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_10_auxiliary_column_role_packet.md`.
- Observation-map candidate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DATA_DEEP_07_observation_map_candidate_packet.md`.

## Column Role Matrix

| CSV column | YAML observable role | Current decision | Promotion implication |
| --- | --- | --- | --- |
| `date` | index | `sample_index` | not an observation row |
| `GDP` | `GDP` | `admitted_observable` | row enters observation contract |
| `Cons` | `Cons` | `admitted_observable` | row enters observation contract |
| `Inv` | `Inv` | `admitted_observable` | row enters observation contract |
| `Lab` | `Lab` | `admitted_observable` | row enters observation contract |
| `Hours` | none | `auxiliary_labor_construction_or_robustness` | must not enter default observation vector |
| `Infl` | `Infl` | `admitted_observable` | row enters observation contract |
| `Wage` | `Wage` | `admitted_observable` | row enters observation contract |
| `FFR` | `FFR` | `admitted_observable` | row enters observation contract with special measurement variance scaling |
| `CB_Bonds` | none | `auxiliary_source_variant` | must not replace `CB_Bonds_10Y` silently |
| `CB_Loans` | `CB_Loans` | `admitted_observable` | row enters observation contract |
| `CBL` | `CBL` | `admitted_observable` | row enters observation contract |
| `CB_Bonds_10Y` | `CB_Bonds_10Y` | `admitted_observable` | row enters observation contract |
| `BAASpread` | none | `auxiliary_spread_variant` | must not replace `GZSpread` silently |
| `GZSpread` | `GZSpread` | `admitted_observable` | row enters observation contract |
| `ACMTP10` | none | `auxiliary_term_premium_variant` | requires separate robustness/world label |
| `R10obs` | none | `auxiliary_rate_variant` | requires separate robustness/world label |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| every CSV column is a model observable | `rejected` |
| default observation vector has eleven YAML rows | `admitted_contract` |
| auxiliary columns may support robustness worlds | `admitted_with_explicit_world_label` |
| likelihood readiness from CSV header alone | `rejected` |

## Chapter Readiness Delta

Data readiness improves to:

```text
observable_column_roles_matrixed_default_vector_protected
```

The chapter can now state why the local CSV has more columns than the model observation vector
without treating extra columns as errors or hidden observations.
