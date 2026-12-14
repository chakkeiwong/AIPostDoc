# L64C Source Blocker Record

Date: 2026-06-13

## Comparator

```text
L64-C_C75_IDENTITY_TIMING_HAZARD
```

## Verdict

```text
BRANCH_COMPARATOR_BLOCKED_PENDING_SOURCE_PRECISE_EQUATION
```

## Reason

`L64-C` is a fallback boundary, not a distinct single-equation branch. The accepted local
representation is:

```text
OM * omeg_t
= s64 * OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t),

s64 in {-1,+1}.
```

That representation collapses to:

```text
s64 = -1 -> L64-A
s64 = +1 -> L64-B
```

Creating a third Dynare `.mod` file would therefore either duplicate L64A, duplicate L64B, or invent
a new source equation not present in the current baseline text. This gate preserves L64C as a live
source/timing hazard and non-overclaiming boundary instead of authoring a fake comparator.

## What Would Unblock It

Any of the following could justify a later authored `L64-C` comparator:

```text
source TeX/source-generation evidence with a third precise equation
author erratum or official note explaining the C.75 sign/timing conflict
repository history with line-level sign rationale
reviewed derivation showing a positive printed sign is compatible under a stated normalization
authorized parameterized/model-family runtime gate that can carry s64 as a symbolic branch safely
```

## Non-Claims

```text
L64C_NOT_DELETED
L64C_NOT_AUTHORABLE_AS_SINGLE_DYNARE_FILE_IN_THIS_GATE
L64A_NOT_SOURCE_CERTIFIED
L64B_NOT_SOURCE_CERTIFIED
NO_BRANCH_TRUTH_CERTIFIED
NO_CORRECTED_BGS_MODEL_CLAIM
```
