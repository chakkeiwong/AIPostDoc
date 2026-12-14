# D32 Future Work Separation

Date: 2026-06-18

The current branch-promotion loop should stop. Future work must choose a
different target class explicitly.

## Source-Authority Work

Only reopen branch promotion if new direct source authority appears:

```text
source TeX/source-generation evidence
author erratum or official note
line-level repository rationale
official revised equation source
public/private author-code explanation
```

Without that evidence, repeating source search is not justified by default.

## Validation Work

Policy/OBC and QE/CBL validation remain separate targets. They require their own
evidence contracts:

```text
policy target
method comparator
observable/unit mapping
validation criterion
veto diagnostics
```

The D17-D24 runtime diagnostics do not already provide policy or transmission
validation.

## Implementation Alignment Work

A final implementation package would need an explicit decision to encode either:

1. the planning-leading candidate with retained non-identifiability notes; or
2. the entire finite-family comparator set.

It must not silently collapse the retained branches.

## Recommended Next Non-Branch Work

If work continues, the next useful target should be either:

```text
BGS_POLICY_QE_CBL_VALIDATION_CONTRACT
```

or:

```text
BGS_FINITE_FAMILY_ENDPOINT_REPORT_FOR_READER
```

The former is a validation project. The latter is a reader-facing report
project. Neither is a final BGS model claim.
