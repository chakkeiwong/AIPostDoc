# DATA-DEEP-05 Packet: Observable Alignment Across Paper, YAML, And Final CSV

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child node: `CH-DATA-OBSERVABLE-ALIGNMENT-01`
Target chapter: Data, measurement, and likelihood diagnostics
Target class: `chapter_package`

## Operation Summary

This operation aligns the paper's eleven measurement equations with the YAML observable block and
the final CSV. It sharpens the auxiliary-column policy and prevents a common overclaim: treating
every final CSV column as a model observable.

## Source Witnesses

- Paper Appendix A measurement equations:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:2126-2154`.
- YAML observables:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- Final CSV header:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.
- MATLAB data construction script:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m:139-242`.

## Alignment Decision

The paper measurement equations list eleven observables:

```text
GDP, consumption, investment, wage growth, labor, inflation, FFR,
GZ spread, government bond purchases, corporate bond purchases, liquidity injections.
```

The YAML observable block lists the corresponding eleven model observables:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

The final CSV has additional columns that are construction witnesses or auxiliary variants:

```text
date, Hours, CB_Bonds, BAASpread, ACMTP10, R10obs
```

Therefore:

| Column class | Decision |
| --- | --- |
| paper/YAML eleven observables | `model_observable_candidate` |
| `date` | `index_not_observable` |
| `Hours` | `auxiliary_labor_construction_witness` |
| `CB_Bonds` | `auxiliary_treasury_holdings_variant` |
| `BAASpread` | `auxiliary_spread_variant` |
| `ACMTP10` | `auxiliary_term_premium_variant` |
| `R10obs` | `auxiliary_rate_variant` |

## Claim Status

| Claim | Status |
| --- | --- |
| YAML observable count matches paper measurement-equation count | `admitted_at_name_level` |
| final CSV contains auxiliary columns beyond model observables | `admitted` |
| final CSV auxiliary columns are state-space observables | `rejected_without_extra_contract` |
| production observation matrix | `blocked` |

## Tool-Design Requirement

`measurement_contract_builder` should emit an `observable_role` field with at least:

```text
model_observable_candidate,
index_not_observable,
auxiliary_construction_witness,
auxiliary_variant,
excluded_or_unmapped
```

Acceptance test: the builder must not fail merely because the final CSV has more columns than the
model observable block; it must classify the extra columns and prevent them from being silently
treated as model observables.

## Chapter Readiness Delta

Data readiness improves to:

```text
paper_yaml_csv_observable_alignment_admitted_with_auxiliary_column_policy
```

This supplies a reader-facing data contract rather than only a raw file inventory.
