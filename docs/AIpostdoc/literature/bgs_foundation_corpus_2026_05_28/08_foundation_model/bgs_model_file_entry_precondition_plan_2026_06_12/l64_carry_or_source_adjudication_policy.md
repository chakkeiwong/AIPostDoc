# L64 Carry-Or-Source-Adjudication Policy

Date: 2026-06-12

## Current Status

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG = planning-leading, not source-certified
L64-B_PRINTED_C75_POSITIVE_RD_LAG = retained printed-source stress branch
L64-C_C75_IDENTITY_TIMING_HAZARD = retained fallback boundary
```

## Future Entry Rule

A future model-file entry gate has exactly two valid L64 policies:

| policy | allowed only if | consequence |
| --- | --- | --- |
| carry all branches | no new source/erratum adjudication exists | future artifact must keep L64A/B/C in metadata and diagnostics |
| source-adjudicate before entry | new public/author/source-generation/erratum evidence exists | new evidence must be captured durably and reviewed before any branch can be demoted |

## Invalid Policies

```text
choose L64A because YAML says so
choose L64B because printed C.75 says so
delete L64C because it is inconvenient
call any L64 branch the corrected BGS model
hide the L64 choice inside model syntax
```

## Future Diagnostic Requirement

Any later diagnostic involving L64 must state whether it is:

```text
source adjudication
static row residual check
parser/runtime feasibility check
economic plausibility check
```

These diagnostics cannot be merged into one proxy criterion.
