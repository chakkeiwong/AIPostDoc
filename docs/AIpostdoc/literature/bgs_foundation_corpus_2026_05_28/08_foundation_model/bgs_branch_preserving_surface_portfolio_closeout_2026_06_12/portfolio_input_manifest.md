# Portfolio Input Manifest

Date: 2026-06-12

## Purpose

Record the inputs used by the closeout gate so the authoring-readiness decision cannot float free
of the current branch-preserving machinery.

## Input Manifest

| input_id | path | inspected role | authority boundary |
| --- | --- | --- | --- |
| `INP-AUTHCTRL-V2` | `../bgs_branch_preserving_no_run_candidate_authoring_2026_06_11/authoring_metadata_schema_v2.md` | required row fields and controlled branch-status vocabulary | controls metadata only; no executable syntax |
| `INP-BPG-V2` | `../bgs_branch_preserving_no_run_candidate_authoring_2026_06_11/branch_preservation_gate.md` | branch-preservation pass/fail rows | rejects branch deletion and guard promotion |
| `INP-ROWS-V2` | `../bgs_branch_preserving_no_run_candidate_authoring_2026_06_11/row_authoring_control_matrix.md` | row-family map for NRP groups | control matrix for future authoring, not model equations |
| `INP-SURFACES-V2` | `../bgs_v2_comments_tables_candidate_surfaces_2026_06_11/` | predecessor `SURFACE-BASE-C-V2`, `SURFACE-L64A-V2`, `SURFACE-L64B-V2` | comments-and-tables only |
| `INP-L64A-DECISION` | `../bgs_v2_surface_reader_audit_branch_decision_2026_06_11/branch_decision_docket.md` | first-expansion branch selection and overturn conditions | planning-leading only |
| `INP-L64A-DEP` | `../bgs_l64a_sdf_dependency_propagation_2026_06_12/branch_promotion_table.md` | L64A remains first expansion after dependency propagation | not source-certified |
| `INP-L64A-V3` | `../bgs_l64a_surface_extension_after_dependency_2026_06_12/surface_L64A_V3_dependency_annotated.md` | dependency-annotated first-expansion surface | no runtime/model authoring |
| `INP-L64B-V3` | `../bgs_l64_cross_surface_dependency_comparison_2026_06_12/surface_L64B_V3_stress_dependency_annotated.md` | dependency-annotated printed-source stress surface | retained stress branch only |
| `INP-L64C-V3` | `../bgs_l64_cross_surface_dependency_comparison_2026_06_12/surface_BASE_C_V3_fallback_dependency_annotated.md` | dependency-annotated unresolved fallback surface | no sign certification |
| `INP-CROSS-CLOSE` | `../bgs_l64_cross_surface_dependency_comparison_2026_06_12/close_record.md` | three-surface portfolio balance verdict | local pass with limits |

## Authority Summary

The closeout gate may use these inputs to authorize only a future comments-only
authoring-readiness docket. It may not authorize:

```text
.mod authoring
YAML edits
pydsge/Dynare runtime
candidate model files
branch truth
corrected BGS model claims
```

## Manifest Verdict

```text
INPUT_MANIFEST_COMPLETE_FOR_NO_RUNTIME_PORTFOLIO_CLOSEOUT
```
