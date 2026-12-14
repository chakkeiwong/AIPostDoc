# Symmetry Verdict

Date: 2026-06-12

## Decision

```text
SYMMETRIC_V3_STRESS_AND_FALLBACK_SURFACES_REQUIRED
```

## Reason

`SURFACE-L64A-V3-DEPENDENCY-ANNOTATED` now has row-level dependency evidence for `NRP-012` to
`NRP-016`. The retained stress and fallback surfaces still exist only as V2 metadata surfaces.
That would make the portfolio visually and procedurally unbalanced in any future no-runtime
authoring discussion.

The safe repair is not to demote L64A and not to author a model. The safe repair is to annotate the
retained branches with the same dependency evidence:

```text
SURFACE-L64B-V3-STRESS-DEPENDENCY-ANNOTATED
SURFACE-BASE-C-V3-FALLBACK-DEPENDENCY-ANNOTATED
```

## What Symmetry Means Here

Symmetry does not mean the branches have equal evidentiary strength. It means every branch has an
equally inspectable control surface:

| branch | evidentiary role | V3 treatment |
| --- | --- | --- |
| `L64-A` | first-expansion planning branch | dependency evidence supports coherence but not truth |
| `L64-B` | printed-source stress branch | dependency evidence shows stress channels but not elimination |
| `L64-C` | unresolved fallback branch | dependency evidence shows why placeholder remains needed |

## Boundary

This verdict does not authorize:

```text
.mod authoring
YAML edits
pydsge/Dynare runtime
singleton line-64 model
branch-truth claim
```

## Next Action Inside This Package

Create the two V3 surfaces before closing the cross-surface comparison package.
