# Stop Handoff

Date: 2026-06-12

## Current State

```text
BGS_CANDIDATE_MODEL_FILE_ENTRY_GATE_PASSED_FOR_SEPARATE_AUTHORIZATION_REQUEST
MODEL_FILE_AUTHORING_NOT_STARTED
RUNTIME_NOT_STARTED
```

## What Is Now Allowed

The next action may be a separate decision on whether to open:

```text
BGS_BRANCH_PRESERVING_MODEL_FILE_AUTHORING_GATE
```

That future gate must be document-first and must state:

```text
authoring objective
allowed file targets
branch portfolio to preserve
CBL convention and diagnostic
OBC/ZLB no-run boundary
QE observable measurement boundary
YAML witness-not-oracle boundary
runtime no-run boundary
non-claims
stop conditions
```

## Still Forbidden

```text
NO_MOD_AUTHORING
NO_EXECUTABLE_PSEUDOCODE
NO_YAML_EDIT
NO_PYDSGE_OR_DYNARE_RUNTIME
NO_CANDIDATE_MODEL_FILE_CREATED_BY_THIS_GATE
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_BRANCH_TRUTH_CERTIFIED
NO_GUARD_SOLVED_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_UNSUPERVISED_AUTONOMY_CERTIFICATION
```

## Exact Handoff

Ask the PI whether to authorize the next gate:

```text
BGS_BRANCH_PRESERVING_MODEL_FILE_AUTHORING_GATE
```

If authorized, begin with a skeptical plan audit and evidence contract before any file authoring.

