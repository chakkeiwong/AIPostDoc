# Phase 01 Subplan: Comments-Only Authoring Surface

Date: 2026-06-12

## Phase Objective

Create one Markdown-only BGS comments-and-tables authoring surface that carries the full branch and
guard payload.

## Entry Conditions

| condition | status |
| --- | --- |
| phase 00 precheck passed | `PASS_PHASE_00_ENTRY_PRECHECK` |
| surface ID assigned | `SURFACE-BGS-COMMENTS-ONLY-AUTHORING-V1-BRANCH-GUARDED` |
| no-runtime boundary inherited | `PASS` |

## Required Artifacts

| artifact | required content |
| --- | --- |
| `surface_bgs_comments_only_authoring_v1_branch_guarded.md` | header, branch vector, guard vector, row-family metadata, non-claims |
| `same_artifact_veto_checklist.md` | VETO-001--VETO-010 filled |
| `phase_01_result.md` | gate result and handoff to phase 02 |

## Required Checks

```text
surface_exists
branch_vector_complete
guard_vector_complete
row_family_payload_complete
veto_checklist_filled
no_mod_yaml_runtime_files
no_executable_pseudocode
no_forbidden_claims
```

## Forbidden Actions

```text
no .mod
no YAML
no pydsge/Dynare runtime
no executable pseudo-code
no calibration assignments
no solver commands
no singleton/corrected BGS model claim
```

## Next-Phase Handoff

Phase 02 may start only if the phase 01 result is:

```text
PASS_PHASE_01_COMMENTS_ONLY_SURFACE_WITH_LIMITS
```
