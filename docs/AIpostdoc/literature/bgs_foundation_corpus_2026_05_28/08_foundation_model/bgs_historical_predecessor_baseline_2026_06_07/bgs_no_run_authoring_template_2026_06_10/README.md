# BGS No-Run Authoring Template Package

Date: 2026-06-10

Status:

```text
NO_RUN_AUTHORING_TEMPLATE_PACKAGE_CREATED
```

## Scope

This package is a comments-only, model-file-shaped authoring template surface. It preserves branch
metadata from the accepted candidate variant dossier without creating a `.mod`, editing YAML,
running pydsge/Dynare, or selecting a singleton BGS model.

First template worlds:

```text
VAR-BASE-C
VAR-L64A
VAR-L64B
```

## Upstream Artifacts

| artifact | role |
| --- | --- |
| `docs/plans/bgs_no_run_authoring_template_plan_2026_06_10.md` | execution plan and boundary |
| `../bgs_candidate_variant_dossier_2026_06_10/close_record.md` | accepted no-run dossier close |
| `../bgs_candidate_variant_dossier_2026_06_10/branch_vector.md` | variant and branch metadata |
| `../bgs_candidate_variant_dossier_2026_06_10/row_coverage.md` | NRP row coverage and branch quarantine rows |
| `../bgs_candidate_variant_dossier_2026_06_10/source_anchor_map.md` | source-anchor provenance |
| `../bgs_no_run_candidate_authoring_protocol_2026_06_10.md` | candidate-authoring protocol with no-run limits |

## Package Files

| file | purpose |
| --- | --- |
| `no_run_authoring_template.md` | non-executable comment blocks for the three variants |
| `branch_metadata_schema.md` | metadata fields and allowed values |
| `row_to_template_comment_map.md` | NRP rows mapped to comment-only template sections |
| `branch_survival_checklist.md` | branch/variant survival checks |
| `source_anchor_comment_map.md` | comment blocks tied to accepted source anchors |
| `blocked_actions.md` | blocked authoring/runtime/claim actions |
| `non_claims.md` | no-run/template-only non-claims |
| `close_record.md` | diagnostics, decision table, next frontier |

## Hard Boundary

Allowed:

```text
comment-only branch metadata
row IDs
source anchors
retained alternatives
blocked-action markers
```

Blocked:

```text
.mod files
YAML files or edits
Dynare or pydsge declarations
calibration values
initial values
simulation settings
runtime commands
singleton BGS model claims
corrected-model claims
thesis/product/implementation/funding readiness claims
```

## Non-Claims

```text
NO_BGS_CORRECTNESS
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
