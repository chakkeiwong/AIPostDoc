# D28 Endpoint-Backward Decision

Date: 2026-06-18

## Endpoint

The endpoint we are working backward from is a possible future final BGS model
claim. D27 shows the current state is not there:

```text
BGS_DOCUMENTED_PLANNING_LEADING_CANDIDATE_WITH_FINITE_COMPARATOR_FAMILY
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
```

## Decision

The next discriminating action should be:

```text
BGS_D29_SOURCE_AUTHORITY_TRIAGE_FOR_BRANCH_PROMOTION
```

The reason is simple. The runtime diagnostics already did their useful job for
the current family: they showed that the eight finite candidates run under the
covered diagnostics, that branch differences are real, and that the OBC
threshold pattern is branch-invariant under the covered ladder. More broad
runtime now would mostly produce more path signatures without resolving the
main promotion blocker.

The first blocker for a final BGS model claim is source/economic branch truth:

```text
L64-A versus L64-B/L64-C
L68-A versus L68-B
EQ8-A versus EQ8-B
```

L64 is the strongest source-adjudication candidate because the repository
already contains a deep dependency derivation, branch promotion table, and L64-C
demotion conditions. L68 and EQ8 also have witness packages but still require a
single source-authority ledger that asks whether the retained comparator can be
demoted or must remain.

## What D29 Must Decide

D29 should not run a new ladder by default. It should inspect local source,
code, derivation, and witness artifacts and classify each branch:

| branch | possible D29 outcomes |
| --- | --- |
| L64 | promote L64-A for final implementation, retain planning-only, or declare external-source blocked |
| L64-C | demote only if demotion conditions are satisfied; otherwise preserve as source-boundary blocker |
| L68 | promote L68-A, retain L68-B as mandatory comparator, or declare implementation-intent blocked |
| EQ8 | promote EQ8-A, retain EQ8-B as investment comparator, or declare predecessor-source blocked |

If D29 cannot demote any comparator without overclaiming, the honest endpoint
becomes a final finite-family/non-identifiability report or a request for
external source/author evidence, not another broad debug ladder.

## Why Not OBC/QE/CBL Next?

OBC and QE/CBL are real blockers, but they are validation-contract blockers.
They require a policy or transmission target before runtime can be meaningful.
Starting them before branch-source triage risks validating a path signature for
a model whose branch truth is still unresolved.

## Non-Claims

```text
NO_NEW_RUNTIME_IN_D28
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
