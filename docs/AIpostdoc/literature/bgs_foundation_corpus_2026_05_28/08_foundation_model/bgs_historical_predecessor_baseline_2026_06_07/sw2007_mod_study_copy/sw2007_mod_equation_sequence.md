# SW2007 Pfeifer `.mod` Equation Sequence

Date: 2026-06-07

Scope:

```text
source-led study copy of Smets_Wouters_2007_45.mod, not a Dynare run
```

Code witness:

```text
CODE-SW2007-PFEIFER-MOD
local path: docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod
SHA-256: dd1c0498262cd546404e9bf7a2d533ba5d8044a792626269aa4bad935258efb4
```

Source witness:

```text
SRC-BGS-002 / SW2007_ECBWP722
existing source rows: SEQ-SW2007-001 through SEQ-SW2007-009
```

Target witness:

```text
CODE-BGS-YAML-LOCAL
local path: docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

## Equation Sequence

| study_id | source row | SW paper equation / block | SW `.mod` line anchor | code role | BGS YAML target anchor | reconstruction status |
| --- | --- | --- | --- | --- | --- | --- |
| `SWMOD-SEQ-001` | parameter dependencies | steady-state and composite coefficients | lines 204-226 | defines growth-adjusted discounting, ratios, shares, and steady nominal rate used by model equations | calibration `parafunc`, lines 159-165 and continuing below | `macro_calibration_alignment_required_before_candidate` |
| `SWMOD-SEQ-002` | flex counterpart to `SEQ-SW2007-005` | flexible-economy labor/productivity relation | lines 230-231 | flex marginal-cost/production condition | flex block lines 79-81 | `source_aligned_flex_target` |
| `SWMOD-SEQ-003` | flex counterpart to `SEQ-SW2007-005` | flexible capacity utilization | lines 232-233 | flex utilization FOC | flex block lines 82-83 | `source_aligned_flex_target` |
| `SWMOD-SEQ-004` | flex counterpart to `SEQ-SW2007-005` | flexible capital rental relation | lines 234-235 | flex rental rate / marginal product relation | flex block lines 84-85 | `source_aligned_flex_target` |
| `SWMOD-SEQ-005` | flex counterpart to `SEQ-SW2007-005` | flexible capital services | lines 236-237 | flex effective capital uses lagged installed capital plus utilization | flex block lines 86-87 | `source_aligned_flex_target` |
| `SWMOD-SEQ-006` | flex counterpart to `SEQ-SW2007-003` | flexible investment Euler | lines 238-239 | flex investment adjustment equation | flex block lines 88-89 | `source_aligned_flex_target` |
| `SWMOD-SEQ-007` | flex counterpart to `SEQ-SW2007-004` | flexible value of capital | lines 240-241 | flex capital-value arbitrage with risk-premium scaling warning | flex block lines 90-91 | `source_aligned_with_risk_premium_warning` |
| `SWMOD-SEQ-008` | flex counterpart to `SEQ-SW2007-002` | flexible consumption Euler | lines 242-243 | flex representative-household consumption equation | flex block lines 92-98 | `bgs_household_split_delta_required` |
| `SWMOD-SEQ-009` | flex counterpart to `SEQ-SW2007-001` | flexible resource constraint | lines 244-245 | flex output absorption | flex block lines 99-100 | `source_aligned_flex_target` |
| `SWMOD-SEQ-010` | flex counterpart to `SEQ-SW2007-005` | flexible production function | lines 246-247 | flex aggregate production | flex block lines 101-102 | `source_aligned_flex_target` |
| `SWMOD-SEQ-011` | flex counterpart to `SEQ-SW2007-007` / wage markup source block | flexible wage relation | lines 248-249 | flex labor-supply / wage relation | flex block lines 95-98 | `bgs_household_split_delta_required` |
| `SWMOD-SEQ-012` | flex counterpart to `SEQ-SW2007-005` | flexible capital law | lines 250-251 | flex installed-capital law of motion | flex block lines 103-104 | `source_code_discrepancy_warning_for_eq8` |
| `SWMOD-SEQ-013` | `SEQ-SW2007-005` and `SEQ-SW2007-006` | SW eq. (9), marginal cost / markup | lines 254-255 | sticky marginal-cost relation | lines 14-15 | `macro_backbone_match` |
| `SWMOD-SEQ-014` | `SEQ-SW2007-005` | SW eq. (7), capacity utilization | lines 256-257 | utilization FOC | lines 16-17 | `macro_backbone_match` |
| `SWMOD-SEQ-015` | `SEQ-SW2007-005` | SW eq. (11), firm FOC capital | lines 258-259 | rental-rate / capital-labor relation | lines 18-19 | `macro_backbone_match_with_symbol_rename` |
| `SWMOD-SEQ-016` | `SEQ-SW2007-005` | SW eq. (6), capital services | lines 260-261 | effective capital from lagged installed capital and utilization | lines 20-21 | `macro_backbone_match_with_symbol_rename` |
| `SWMOD-SEQ-017` | `SEQ-SW2007-003` | SW eq. (3), investment Euler | lines 262-263 | investment adjustment equation | lines 22-23 | `macro_backbone_match` |
| `SWMOD-SEQ-018` | `SEQ-SW2007-004` | SW eq. (4), value of capital | lines 264-268 | capital-value arbitrage / return relation | lines 24-25 | `bgs_return_timing_and_risk_premium_delta_required` |
| `SWMOD-SEQ-019` | `SEQ-SW2007-002` | SW eq. (2), consumption Euler | lines 269-273 | representative-household habit Euler with risk-premium scaling warning | lines 26-32 | `bgs_h2m_ricardian_split_delta_required` |
| `SWMOD-SEQ-020` | `SEQ-SW2007-001` | SW eq. (1), aggregate resource constraint | lines 274-275 | output absorption with consumption, investment, spending, utilization cost | lines 36-37 | `macro_backbone_match` |
| `SWMOD-SEQ-021` | `SEQ-SW2007-005` | SW eq. (5), aggregate production | lines 276-277 | fixed-cost adjusted Cobb-Douglas production | lines 38-39 | `macro_backbone_match` |
| `SWMOD-SEQ-022` | `SEQ-SW2007-006` | SW eq. (10), NK Phillips curve | lines 278-280 | Calvo/Kimball price Phillips curve | lines 40-41 | `macro_backbone_match` |
| `SWMOD-SEQ-023` | `SEQ-SW2007-007` | SW eq. (13), wage Phillips curve with eq. (12) markup inserted | lines 281-289 | wage inflation/real-wage relation | lines 42-43 | `macro_backbone_match_with_bgs_wh_split` |
| `SWMOD-SEQ-024` | `SEQ-SW2007-008` | SW eq. (14), Taylor rule | lines 290-295 | monetary policy rule responding to inflation and model-consistent output gap | lines 138-144 | `bgs_policy_spread_qe_zlb_delta_required` |
| `SWMOD-SEQ-025` | shock processes | productivity process | lines 296-297 | AR(1) TFP shock | lines 122-124 | `macro_shock_match_with_symbol_rename` |
| `SWMOD-SEQ-026` | shock processes | risk-premium process | lines 298-299 | AR(1) risk-premium shock | lines 127-129 and `rd=rr+u` lines 46-48 | `risk_premium_mapping_requires_explicit_contract` |
| `SWMOD-SEQ-027` | shock processes | spending process | lines 300-301 | AR(1) spending with productivity innovation feedback | line 124 | `macro_shock_match` |
| `SWMOD-SEQ-028` | shock processes | investment-specific technology process | lines 302-303 | AR(1) investment shock | line 128 | `macro_shock_match` |
| `SWMOD-SEQ-029` | shock processes | monetary policy process | lines 304-305 | AR(1) monetary shock | lines 127 and 139 | `bgs_policy_delta_required` |
| `SWMOD-SEQ-030` | shock processes | price markup ARMA process | lines 306-308 | price markup shock with MA auxiliary | line 125 | `macro_shock_match` |
| `SWMOD-SEQ-031` | shock processes | wage markup ARMA process | lines 309-311 | wage markup shock with MA auxiliary | line 126 | `macro_shock_match` |
| `SWMOD-SEQ-032` | `SEQ-SW2007-005` | SW eq. (8), capital law | lines 312-313 | installed-capital law, with header warning about missing factor | lines 44-45 and 103-104 | `source_code_discrepancy_active` |
| `SWMOD-SEQ-033` | `SEQ-SW2007-009` | SW eq. (15), measurement equations | lines 315-329 | seven macro observation equations | lines 146-157 | `bgs_observable_extension_delta_required` |
| `SWMOD-SEQ-034` | estimation block | SW estimation setup | lines 361-419 | priors, observables, estimation command, prior diagnostic, shock decomposition | no run target; BGS script is separate no-run witness | `runtime_and_empirical_layer_deferred` |

## Sequence Interpretation

The `.mod` file contains two macro systems:

```text
flexible economy lines 228-251
sticky price-wage economy lines 253-313
```

The SW paper presents the sticky model equations and explains that a flexible-price-and-wage version
is used to compute the model-consistent output gap. The `.mod` puts the flexible block first because
the sticky Taylor rule uses `yf`.

BGS YAML uses a different order:

```text
sticky macro block -> bank block -> fiscal / asset-market block -> flexible block -> policy / observables
```

This difference is an ordering and architecture issue, not evidence against the SW backbone. A future
candidate model should preserve the SW macro equation families but must add the GK/BGS bank, fiscal,
QE, liquidity, ZLB/OBC, and expanded observable deltas explicitly.

## Study-Copy Verdict

```text
SW2007_MOD_EQUATION_SEQUENCE_CAPTURED
MACRO_BACKBONE_LINEAGE_STRONG
CAPITAL_LAW_EQ8_SOURCE_CODE_DISCREPANCY_ACTIVE
BGS_YAML_USED_ONLY_AS_TARGET_ALIGNMENT_WITNESS
NO_DYNARE_RUN_OR_BGS_MODEL_CLAIM
```
