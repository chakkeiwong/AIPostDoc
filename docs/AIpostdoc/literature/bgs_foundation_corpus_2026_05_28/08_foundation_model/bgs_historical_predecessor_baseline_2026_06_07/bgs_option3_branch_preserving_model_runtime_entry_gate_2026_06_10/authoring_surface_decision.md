# Authoring Surface Decision

Date: 2026-06-10

Artifact class:

```text
option3_authoring_surface_decision
```

## Candidate Actions

| action | decision | reason |
| --- | --- | --- |
| create a corrected BGS `.mod` | `BLOCK_NOW` | would imply singleton/corrected model without source adjudication or executable contract |
| create a raw `.mod` transcription of the YAML | `BLOCK_NOW` | executable-looking artifact would mask unresolved C.75, C.77/EQ8 comparators, `cbl`, and OBC guards |
| edit official YAML | `BLOCK_NOW` | official YAML is an evidence witness, not a working copy for correction |
| create a branch-preserving sidecar for future authoring | `ALLOW_NOW_IF_REVIEWED` | sidecar can carry branch vector, row anchors, and non-claims without executable syntax |
| update comments-only template with option-1 provenance | `ALLOW_NOW_IF_REVIEWED` | accepted template can record that `L64-A` is now official-code-supported, while retaining `L64-B/C` |

## Decision

The safe option-3 first execution is not a `.mod` file. It is a branch-preserving future-authoring
sidecar that upgrades the existing no-run template with option-1 provenance.

## Authoring Verdict

```text
REAL_MODEL_FILE_AUTHORING_BLOCKED_NOW
COMMENTS_ONLY_BRANCH_SIDECAR_ALLOWED
OPTION3_FIRST_EXECUTION_SHOULD_BE_AUTHORING_SIDECAR_NOT_RUNTIME
```

