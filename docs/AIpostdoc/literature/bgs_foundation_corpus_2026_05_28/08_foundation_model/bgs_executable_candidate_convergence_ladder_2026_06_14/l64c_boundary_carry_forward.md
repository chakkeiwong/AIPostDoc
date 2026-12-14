# L64-C Boundary Carry-Forward

Date: 2026-06-14

## Verdict

```text
L64C_REMAINS_SOURCE_BOUNDARY_BLOCKER_NOT_EXECUTABLE_CANDIDATE
```

`L64-C` was not included in the eight finite executable candidates. This is intentional.

## Reason

The current finite executable family is:

```text
L64 A/B x L68 A/B x EQ8 A/B
```

`L64-C` is a fallback boundary over unresolved source ambiguity, not a precise third source
equation. Turning it into a `.mod` file now would fake precision that the source record does not
yet provide.

## What Would Be Needed To Promote L64-C

One of the following must exist before `L64-C` can become executable:

| route | requirement |
| --- | --- |
| precise source equation | an exact equation from paper/code/erratum/predecessor source with sign, timing, variables, and role |
| parameterized branch-family treatment | an explicit authorized parameterization such as `s64 in {-1,+1}` with a source/economic contract and finite candidate policy |
| final-report boundary | if unresolved, carry `L64-C` as a named non-identifiability boundary rather than as a candidate |

## Carry-Forward Instruction

The next BGS gate must continue to report:

```text
BRANCH_COMPARATOR_BLOCKED_PENDING_SOURCE_PRECISE_EQUATION
```

for `L64-C` unless it has new source evidence. It must not silently drop, promote, or author
`L64-C`.

