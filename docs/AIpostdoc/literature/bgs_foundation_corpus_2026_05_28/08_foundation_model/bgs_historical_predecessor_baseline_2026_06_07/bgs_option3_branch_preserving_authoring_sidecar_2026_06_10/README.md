# BGS Option 3 Branch-Preserving Authoring Sidecar

Date: 2026-06-10

Artifact class:

```text
option3_branch_preserving_authoring_sidecar
```

## Purpose

This sidecar prepares future model-file authoring without creating a model file. It inherits the
accepted option-3 entry-gate verdict:

```text
MODEL_FILE_AUTHORING_BLOCKED_NOW
RUNTIME_BLOCKED_NOW
BRANCH_PRESERVING_AUTHORING_SIDECAR_ALLOWED_AFTER_REVIEW
```

## Files

| file | role |
| --- | --- |
| `future_authoring_sidecar.md` | candidate metadata and row obligations |
| `branch_metadata_contract.md` | exact branch vector and retained branches |
| `runtime_revival_checklist.md` | what must exist before pydsge/Dynare work |
| `non_claims.md` | forbidden claims |
| `close_record.md` | checks and decision |

## Boundary

No `.mod`, YAML, pydsge, Dynare, package install, empirical replication, singleton model, or
corrected-model claim is created or authorized.

