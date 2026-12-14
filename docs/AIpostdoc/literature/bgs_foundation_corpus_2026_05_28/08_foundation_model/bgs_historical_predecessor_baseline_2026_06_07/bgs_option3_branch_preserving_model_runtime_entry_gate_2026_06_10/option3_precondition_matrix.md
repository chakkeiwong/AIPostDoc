# Option 3 Precondition Matrix

Date: 2026-06-10

Artifact class:

```text
option3_precondition_matrix
```

## Precondition Rows

| precondition_id | target action | required condition | current evidence | status |
| --- | --- | --- | --- | --- |
| `O3-PRE-001` | any option-3 action | option 1 retrieval completed and reviewed | `bgs_line64_external_source_erratum_retrieval_2026_06_10/close_record.md`; Claude `ACCEPT_LINE64_EXTERNAL_RETRIEVAL` | `PASS` |
| `O3-PRE-002` | model-file authoring | branch contract defines primary and retained branches | option-1 verdict plus row-level plan and candidate dossier | `PASS_FOR_GATE` |
| `O3-PRE-003` | real `.mod` authoring | every model row has executable syntax target, source row, branch metadata, and sidecar review | no executable sidecar exists yet; only no-run row plan/template exists | `BLOCK_NOW` |
| `O3-PRE-004` | YAML edit | source witness can be edited without corrupting evidence | official YAML is a witness; edit would imply correction | `BLOCK_NOW` |
| `O3-PRE-005` | pydsge/Dynare runtime | predecessor-derived candidate artifact exists | no real candidate `.mod`/YAML variant has been authored under branch sidecar | `BLOCK_NOW` |
| `O3-PRE-006` | pydsge install/debug | runtime question is specific and candidate-bound | current question would still be environment/parser before candidate artifact | `BLOCK_NOW` |
| `O3-PRE-007` | comments-only authoring-surface repair | no-run template can be updated with external-retrieval provenance and branch labels | accepted template exists; option-1 verdict gives useful provenance | `ALLOW_NOW_IF_REVIEWED` |
| `O3-PRE-008` | candidate sidecar for future `.mod` | sidecar can be written without executable syntax | row plan, dossier, template, retrieval verdict exist | `ALLOW_NOW_IF_REVIEWED` |

## Gate Interpretation

The entry gate does not authorize immediate pydsge or Dynare work. The only option-3 action that is
safe now is a non-executable candidate-authoring sidecar or comments-only surface that prepares for
a future model-file artifact while preserving all branches.

## Matrix Verdict

```text
MODEL_FILE_AUTHORING_NOT_READY
RUNTIME_REVIVAL_NOT_READY
BRANCH_PRESERVING_SIDECAR_ALLOWED
```

