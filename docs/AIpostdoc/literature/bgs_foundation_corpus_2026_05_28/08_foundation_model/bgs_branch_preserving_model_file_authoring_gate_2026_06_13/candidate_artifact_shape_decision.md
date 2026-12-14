# Candidate Artifact Shape Decision

Date: 2026-06-13

## Options Considered

| option | description | strengths | failure mode | verdict |
| --- | --- | --- | --- | --- |
| `SHAPE-0` | no model-file drafting yet | maximally safe | wastes the current branch/guard substrate and keeps PI in tiny-gate loop | reject |
| `SHAPE-1` | one planning-leading first draft plus mandatory branch/guard sidecars | focuses effort while preserving uncertainty | could be misread as singleton truth unless sidecars are mandatory | recommended |
| `SHAPE-2` | three branch-specific drafts for L64A/L64B/L64C immediately | maximally symmetric | too much syntax before one first draft teaches us anything | defer |
| `SHAPE-3` | one composite file with all branches selectable by switches | branch-preserving in one file | risks executable pseudo-design and parser complexity before first draft | reject for first package |

## Recommended Shape

```text
SHAPE-1_PRIMARY_L64A_FIRST_DRAFT_WITH_MANDATORY_BRANCH_AND_GUARD_SIDECARS
```

## What The Future Drafting Package May Create If Separately Authorized

The future package may request permission to create:

| future artifact class | role | current status |
| --- | --- | --- |
| primary planning-leading model draft | first `.mod` draft using `L64-A`, `L68-A`, and `EQ8-A` as planning branches | not created here |
| branch-retention sidecar | explicit `L64-B`, `L64-C`, `L68-B`, and `EQ8-B` retained-branch metadata | not created here |
| guard sidecar | CBL, OBC/ZLB, QE observable, YAML witness, runtime boundaries | not created here |
| row-coverage sidecar | NRP row coverage, source authority, interface, witness, and diagnostic metadata | not created here |
| no-run close record | proves the first draft was authored without runtime | not created here |

## Why Not Three Drafts First?

Three immediate drafts would look more symmetric, but it would multiply syntax before the first
source-led draft exposes practical row/interface problems. The safer senior-PI path is:

```text
first planning-leading draft with sidecars
-> static document review
-> only then decide whether L64B/L64C stress drafts are worth authoring
```

## Non-Claim

The `L64-A` first draft is a planning-leading stress artifact, not the corrected BGS model.

## Shape Verdict

```text
AUTHORING_SHAPE_DECIDED_PRIMARY_L64A_FIRST_DRAFT_WITH_SIDECARS
NO_MODEL_FILE_CREATED_BY_THIS_GATE
```

