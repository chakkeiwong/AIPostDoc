# DATA-DEEP-02 Packet: Observable Transformation Contract From MATLAB Script

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child nodes: `CH-DATA-COV-IMPLEMENT-01`, `CH-DATA-TRANSFORM-CONTRACT-01`
Target chapter: Data, measurement, and likelihood diagnostics
Target class: `chapter_package`

## Operation Summary

This operation turns the MATLAB data-construction script into a source-level transformation
contract for the final CSV variables. It does not reproduce the raw-data pipeline and does not
claim raw-source parity. It does identify which observables are growth rates, levels, de-meaned
objects, auxiliary columns, and QE ratios.

## Source Witnesses

- MATLAB script observable construction:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m:139-242`.
- Final CSV:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.
- YAML observable block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:146-157`.

## Transformation Contract

| CSV variable | Script witness | Transformation class | YAML status |
| --- | --- | --- | --- |
| `GDP` | line 144 | per-capita real GDP log growth, percent | included as `trend + dy` |
| `Cons` | line 147 | per-capita real nondurable/service consumption log growth, percent | included as `trend + dc` |
| `Inv` | line 150 | per-capita real investment plus durables log growth, percent | included as `trend + di` |
| `Lab` | lines 153-155 | log quarterly hours, demeaned | included as `mean_l + l` |
| `Infl` | line 158 | GDP-deflator inflation, log growth percent | included as `mean_Pi + Pi` |
| `Wage` | line 161 | real wage log growth percent | included as `trend + dw` |
| `FFR` | lines 164-165 | quarterly federal funds rate | included as policy-rate observable |
| `CB_Bonds_10Y` | lines 167-169 | 10-year equivalent Treasury holdings over GDP, percent | included as `eps_qe_b_GDP` |
| `CB_Loans` | lines 171-173 | corporate-bond/liquidity-related Fed holdings over GDP scaling | included as `eps_qe_k_GDP` |
| `CBL` | lines 175-177 | liquidity injection over GDP scaling | included as `cbl` |
| `BAASpread` | lines 179-181 | quarterly BAA-10Y spread | auxiliary, not YAML observable |
| `R10obs` | lines 183-185 | quarterly 10-year Treasury rate | auxiliary, not YAML observable |
| `CB_Bonds` | lines 187-190 | Fed Treasury holdings over GDP, shifted by pre-2003 baseline | auxiliary distinct from `CB_Bonds_10Y` |
| `GZSpread` | lines 192-202 | quarterly GZ spread from external EBP CSV | included as `mean_spread + excessreturnkb` |
| `ACMTP10` | lines 207-217 | quarterly ACM term premium | auxiliary, not YAML observable |

## Proposition: Static Transformation Contract Is Not Raw-Source Parity

### Statement

The MATLAB script supplies a transformation contract for final variables, but it does not by itself
prove that the raw-source pipeline has been reproduced.

### Proof

The script identifies transformation formulas and final table construction. However, runtime raw
parity requires the raw files, source vintages, frequency conversion results, missingness decisions,
and output equality:

```text
T(raw_sources, script_policy) = BGS_est_data.csv.
```

This operation did not execute the MATLAB script or fetch raw sources. Therefore it admits static
transformation semantics, not production data reproduction.

### Status

`proved_static_contract_not_raw_parity`.

## Claim Deltas

| Claim | Status after this operation |
| --- | --- |
| final CSV delimiter/shape | inherited admitted witness |
| observable transformation classes | `admitted_static_script_contract` |
| auxiliary columns | `explicitly_classified` |
| raw-source transform parity | `blocked_not_attempted_in_safe_scope` |
| likelihood readiness | `blocked_by_model_state_measurement_and_raw_parity_gates` |

## Tool-Design Requirement

Owner MCP or skill: `ResearchAssistant` plus `DynareMCP`.

Capability needed: `script_to_measurement_contract_extractor`.

Acceptance test:

Given a script and a final CSV, extract a table with:

```text
csv_variable,
source_script_lines,
transformation_class,
units_or_scaling,
frequency_policy,
yaml_observable_status,
raw_parity_status
```

and require a separate runtime parity artifact before promoting data readiness.

## Chapter Readiness Delta

Data chapter readiness improves from:

```text
partial_data_contract_with_structural_shock_covariance_admitted_and_measurement_covariance_blocked
```

to:

```text
partial_data_contract_with_static_transformation_contract_and_raw_parity_blocked
```

This adds reader-facing substance: the chapter can now explain what each observed series means while
remaining honest about what was not reproduced.
