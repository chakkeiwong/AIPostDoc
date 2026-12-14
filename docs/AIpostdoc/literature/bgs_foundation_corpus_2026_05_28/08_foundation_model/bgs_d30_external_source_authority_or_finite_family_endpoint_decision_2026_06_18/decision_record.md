# D30 Decision Record

Date: 2026-06-18

## Decision

D30 chooses:

```text
RUN_ONE_BOUNDED_EXTERNAL_SOURCE_AUTHORITY_FRESHNESS_PROBE
```

not:

```text
ENDLESS_PUBLIC_SEARCH
BROAD_RUNTIME_DEBUGGING
IMMEDIATE_SINGLETON_FINAL_MODEL
```

## Rationale

D29 shows that local source authority cannot demote L64-B, L64-C, L68-B, or
EQ8-B. The existing L64 external retrieval already found official public YAML
but no erratum or source-generation note.

The only remaining possible route to singleton branch promotion is direct
external source-authority evidence. A single bounded freshness probe is
reasonable because public sources could contain updated repository history,
author notes, revised files, or errata that local artifacts do not capture.

If the probe finds no direct source-authority evidence, the next honest endpoint
is finite-family non-identifiability with a documented planning-leading
candidate.

## Next Frontier

```text
BGS_D31_BOUNDED_EXTERNAL_SOURCE_AUTHORITY_FRESHNESS_PROBE
```

## Non-Claims

```text
NO_RUNTIME_IN_D30
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH_WITHOUT_SOURCE_AUTHORITY
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
