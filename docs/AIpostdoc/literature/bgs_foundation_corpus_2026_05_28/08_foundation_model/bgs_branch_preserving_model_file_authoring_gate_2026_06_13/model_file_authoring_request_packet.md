# Model-File Authoring Request Packet

Date: 2026-06-13

## Request

Ask the PI whether to authorize:

```text
BGS_FIRST_BRANCH_PRESERVING_MOD_DRAFTING_PACKAGE_NO_RUNTIME
```

## Requested Scope If Authorized Later

| item | requested later action |
| --- | --- |
| primary draft | create one planning-leading BGS `.mod` draft using L64A/L68A/EQ8A as planning branches |
| branch sidecar | create adjacent branch-retention sidecar for L64B/L64C/L68B/EQ8B |
| guard sidecar | create adjacent guard sidecar for CBL/OBC/QE/YAML/runtime |
| row sidecar | create NRP row coverage sidecar with source-authority/interface/witness metadata |
| runtime | explicitly not authorized |
| YAML edit | explicitly not authorized unless separately requested later |

## Why This Is The Right Next Request

The current no-run substrate has enough structure to avoid the old wild-goose-chase failure: the
first draft would not pretend to be the corrected BGS model. It would be a planning-leading syntax
artifact with required sidecars and no runtime. That is the smallest useful next artifact for
learning whether the row/interface contract can survive model-file form.

## Why This Is Not Yet Runtime

Runtime would mix at least four unresolved layers:

```text
CBL executable scaling
OBC/ZLB method semantics
QE observable measurement/data mapping
parser/solver feasibility
```

Those require a later runtime evidence contract after a first draft exists.

## Request Verdict

```text
REQUEST_PI_AUTHORIZATION_FOR_BGS_FIRST_BRANCH_PRESERVING_MOD_DRAFTING_PACKAGE_NO_RUNTIME
CURRENT_GATE_DOES_NOT_AUTHOR_MODEL_FILE
```

