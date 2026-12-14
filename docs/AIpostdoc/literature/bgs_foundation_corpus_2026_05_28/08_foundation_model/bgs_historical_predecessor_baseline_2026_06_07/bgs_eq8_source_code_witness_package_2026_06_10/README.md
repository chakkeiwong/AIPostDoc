# BGS EQ8 Source/Code Witness Package

Date: 2026-06-10

Status:

```text
LOCAL_EQ8_WITNESS_PACKAGE_CREATED
```

## Scope

This package consolidates local source/code witnesses for the BGS/SW/Pfeifer capital-law
investment-shock coefficient branch. It is a no-run, documentation-only witness package. It does
not create or edit `.mod` files, edit YAML, run pydsge/Dynare, call the SW/Pfeifer code wrong, or
certify BGS correctness.

## Question

```text
Do local witnesses support a source-static BGS/YAML EQ8 factor branch while preserving the
SW/Pfeifer executable no-factor comparator?
```

## Package Files

| file | purpose |
| --- | --- |
| `witness_registry.md` | local witness inventory |
| `witness_comparison_table.md` | side-by-side BGS source/YAML, SW/Pfeifer, static-diagnostic, and historical comparison |
| `branch_consequence_table.md` | consequence for `EQ8-A` and `EQ8-B` |
| `non_claims.md` | explicit non-claims and blocked actions |
| `close_record.md` | diagnostics, decision table, next frontier |

## Upstream Artifacts

| artifact | role |
| --- | --- |
| `../node_derivations_2026_06_09/BGS-NODE-EQ8-CAPITAL-LAW/source_anchor_card.md` | node-level source anchor card |
| `../sw2007_mod_study_copy/sw2007_mod_to_bgs_macro_alignment.md` | SW/Pfeifer macro alignment and EQ8 warning |
| `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/source_anchor_table.md` | consolidated source/code anchor table |
| `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/diag_001_eq8_capital_law.md` | no-runtime EQ8 static residual diagnostic |
| `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/static_residual_result_summary.md` | no-runtime static diagnostic result summary |
| `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/REAL_SG300_087_c58_c59_shock_source_map.md` | historical real-side shock source map |
| `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/REAL_SG300_088_c58_c59_shock_coefficient_algebra.md` | historical C.59 coefficient algebra note |
| `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/REAL_SG300_244_real_side_mod_badge_boundary_v2.md` | historical `.mod` badge boundary |
| `../bgs_branch_quarantine_rules_2026_06_10.md` | branch preservation rules |

## Boundary

Allowed:

```text
local witness inventory
source/code comparison table
branch consequence table
non-claims
```

Blocked:

```text
.mod creation
YAML edit
pydsge/Dynare execution
empirical replication
SW code bug claim
EQ8 executable certification
singleton BGS model claim
corrected BGS model claim
thesis/product/implementation/funding readiness claim
```
