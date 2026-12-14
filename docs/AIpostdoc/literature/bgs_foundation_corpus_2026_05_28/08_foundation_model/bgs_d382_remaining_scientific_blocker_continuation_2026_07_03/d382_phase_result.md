# D382 Phase Result: Remaining Scientific Blocker Continuation

Date: 2026-07-03 HKT

Verdict:

```text
D382_SELECTED_BLOCKER_NARROWED_WITH_NEXT_NODE
```

D382 corrects the premature stop after D379-D381. The restricted package is
not the end of the BGS submission project. D382 inspected the live blockers,
confirmed that local OBC reopening is exhausted unless a new same-object
official-mask comparator is built, and selected the synthetic/posterior ridge
as the next executable scientific blocker.

The theta/sig_i/sig_r ridge is classified as:

```text
IDENTIFICATION_OR_MODEL_DESIGN_RIDGE_WITH_RESTRICTED_VALIDATION_LIMITS
```

The coding-mismatch explanation is weak because D296 same-surface pydsge-Dynare
generated-data parity passes with worst residual `3.8259173607002595e-11`.
The harmless finite-sample-noise explanation is also weak: D298 has material
profile winners in `8/8`
accepted paths, D299 classifies `7/8`
paths as combined theta/sigma ridges, and D301 shows holdout transfer in
`3/4` paths. Actual-data
alignment is weaker at `2/4` anchors, so the ridge
does not justify surface revision by itself.

The next node is D383: ridge-aware posterior protocol design or a
nonidentification certificate. It should derive the economic role of theta and
the shock-scale directions, then decide whether a bounded posterior protocol
can be meaningful without changing the surface.

Nonclaims: no final BGS completion, no publication-grade posterior convergence,
no clean known-DGP recovery, no exact OBC validation, and no structural QE/CBL
effect-size validation.
