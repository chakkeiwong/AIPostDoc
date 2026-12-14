# Same-Artifact Repair Log

Date: 2026-06-13

## Repair 01

Issue:

```text
ATTEMPT_01_BLOCKED_BY_SOURCE_NEUTRAL_FILENAME_LENGTH_PACKAGE_BLOCKER
```

Repair:

```text
copy run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_resid_only.mod
to   run/bgs_resid.mod
```

Hash check:

```text
553f27c302772277b5617107fa4c2744534b065688d1367791c0a62f9a5b9cf4  run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_resid_only.mod
553f27c302772277b5617107fa4c2744534b065688d1367791c0a62f9a5b9cf4  run/bgs_resid.mod
```

The repair changed only the filename used to satisfy Dynare's filename-length constraint. It did
not change equations, parameters, initvals, shocks, branches, guards, YAML, or scientific content.

## Repair Verdict

```text
SOURCE_NEUTRAL_PACKAGING_REPAIR_COMPLETED
```
