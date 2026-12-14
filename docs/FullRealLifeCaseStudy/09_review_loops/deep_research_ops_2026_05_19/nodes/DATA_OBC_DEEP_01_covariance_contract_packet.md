# DATA-OBC-DEEP-01 Packet: Observable And Covariance Contract

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child nodes: `CH-DATA-COV-IMPLEMENT-01`, `CH-DATA-AUX-COLUMNS-01`
Target chapter: Data, measurement, and likelihood diagnostics
Target class: `chapter_package`

## Operation Summary

This operation separates three objects that previous summaries tended to blur:

1. final CSV observables;
2. YAML model observables;
3. YAML structural shock covariance declarations.

The result is a sharper contract: the YAML supplies a structural shock standard-deviation map, but
it does not materialize a measurement-error covariance matrix for the final CSV observable vector.
Therefore data facts improve the measurement chapter, but likelihood readiness remains blocked.

## Source Witnesses

- Final CSV header:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.
- MATLAB data construction script:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m`.
- YAML observables:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.
- YAML shock covariances:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:296-307`.
- Trial-2 measurement/data package:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/chapter_package_candidate.md`.

## Observable Contract

The final CSV has 17 semicolon-delimited columns:

```text
date, GDP, Cons, Inv, Lab, Hours, Infl, Wage, FFR, CB_Bonds, CB_Loans, CBL,
CB_Bonds_10Y, BAASpread, GZSpread, ACMTP10, R10obs
```

The YAML observable block names 11 model observables:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

Therefore the contract is:

| CSV column | YAML observable status | Measurement claim |
| --- | --- | --- |
| `date` | index | not an observable |
| `GDP` | included | mapped to `trend + dy` |
| `Cons` | included | mapped to `trend + dc` |
| `Inv` | included | mapped to `trend + di` |
| `Lab` | included | mapped to `mean_l + l` |
| `Infl` | included | mapped to `mean_Pi + Pi` |
| `Wage` | included | mapped to `trend + dw` |
| `FFR` | included | mapped to policy-rate expression plus `r` |
| `CB_Bonds_10Y` | included | mapped to `eps_qe_b_GDP` |
| `CBL` | included | mapped to `cbl` |
| `CB_Loans` | included | mapped to `eps_qe_k_GDP` |
| `GZSpread` | included | mapped to `mean_spread + excessreturnkb` |
| `Hours` | auxiliary/variant | not in YAML observable block |
| `CB_Bonds` | auxiliary/variant | distinct from `CB_Bonds_10Y` |
| `BAASpread` | auxiliary/variant | not in YAML observable block |
| `ACMTP10` | auxiliary/variant | not in YAML observable block |
| `R10obs` | auxiliary/variant | not in YAML observable block |

## Structural Shock Covariance Contract

The YAML `covariances` block maps model shocks to standard-deviation parameters:

| Shock | YAML scale parameter | Parameter value witness |
| --- | --- | --- |
| `e_z` | `sig_z` | `0.3` |
| `e_u` | `sig_u` | `1.0` |
| `e_g` | `sig_g` | `0.3` |
| `e_i` | `sig_i` | `0.3` |
| `e_r` | `sig_r` | `0.3` |
| `e_p` | `sig_p` | `0.3` |
| `e_w` | `sig_w` | `1.0` |
| `e_lk` | `sig_lk` | `0.5` |
| `e_qe_b` | `sig_qe_b` | `10` |
| `e_qe_k` | `sig_qe_k` | `10` |
| `e_cbl` | `sig_cbl` | `10` |

This is a structural shock covariance witness. It is not a measurement covariance witness for the
CSV observables.

## Proposition: Structural Shock Covariances Do Not Admit Likelihood Readiness

### Statement

The YAML shock covariance block is insufficient to admit a real-data likelihood/filter gate.

### Proof

A likelihood/filter contract needs at least:

```text
solved transition system,
ordered state vector,
ordered shock vector,
ordered observable vector,
observation equation or measurement function,
measurement-error covariance or explicit zero-error policy,
missingness/row-drop policy,
reference likelihood/filter target.
```

The YAML covariance block supplies only a shock-to-scale map. It does not specify measurement error
for the final CSV observables, does not order solved states, and does not create the observation
matrix. The final CSV and MATLAB script provide valuable evidence about the data panel and
transformations, but they do not replace the missing state-space contract.

### Status

`proved_by_contract_separation`.

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `DATA-W1-FINAL-CSV-WITNESS` | remains admitted as final-data witness. |
| `DATA-W2-YAML-OBSERVABLE-SUBSET` | strengthened with an explicit included/auxiliary table. |
| `DATA-W3-STRUCTURAL-SHOCK-COVARIANCE` | admitted as shock-scale witness. |
| `DATA-W4-MEASUREMENT-COVARIANCE-MATERIALIZED` | blocked; no observation-error matrix or zero-error policy is materialized. |
| `DATA-W5-LIKELIHOOD-READY` | rejected for current evidence; no solved state-space and no measurement contract. |

## Tool-Design Requirement

Owner MCP or skill: `DynareMCP` plus `ResearchAssistant`.

Capability needed: `measurement_contract_builder`.

Required schema fields:

```text
csv_path,
delimiter,
date_index,
included_observables,
auxiliary_columns,
excluded_columns,
yaml_observable_expression,
structural_shock_covariance,
measurement_error_policy,
state_vector_source,
observation_order,
missingness_policy,
likelihood_reference_target
```

Acceptance test:

The tool must reject likelihood readiness when a YAML model has structural shock covariances but no
measurement-error covariance, solved-state order, or observation matrix. It should return a
machine-readable contract with included and auxiliary CSV columns.

## Chapter Readiness Delta

Data/OBC readiness improves from:

```text
partial_data_contract_with_covariance_and_state_order_missing
```

to:

```text
partial_data_contract_with_structural_shock_covariance_admitted_and_measurement_covariance_blocked
```

The result is a real chapter contribution because it teaches the reader why final-data and shock
covariance witnesses are useful but still insufficient for likelihood claims.
