# D29 L64 / L64-C Demotion Test

Date: 2026-06-18

## Question

Can local source authority promote:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
```

over:

```text
L64-B_PRINTED_C75_POSITIVE_RD_LAG
L64-C_C75_IDENTITY_TIMING_HAZARD
```

for a final BGS model claim?

## Evidence Supporting L64-A

Local artifacts support L64-A as the planning-leading branch:

- `branch_promotion_table.md` says L64-A is coherent with deposit Euler,
  shifted SDF dependence, NRP-012--NRP-016 timing, and official/local YAML.
- C.35/C.36 forward rows and C.37/NRP-014 provide timing-complement support
  for lagged deposit-return timing.
- Official/local YAML line 64 supports the negative lagged deposit-return code
  branch.
- D17/D19/D23 show L64-B is dynamically consequential, which strengthens the
  need to preserve it as a stress comparator but does not select it as truth.

## Evidence Preventing Demotion Of L64-B

L64-B cannot be demoted locally because printed/public C.75 remains a visible
positive-sign witness. The L64 dependency package and local review explicitly
say that no source-generation or erratum evidence adjudicates the conflict.

## L64-C Demotion Conditions

`l64c_fallback_boundary.md` says L64-C can be demoted only by stronger evidence
such as:

- source TeX/source-generation evidence showing the printed sign is a typo;
- author erratum or official note explaining the sign;
- repository history with line-level sign rationale;
- reviewed derivation showing the positive printed sign is compatible with the
  Euler identity under a stated normalization;
- authorized runtime/model-file gate that carries both branches and shows one
  is infeasible for a reason not reducible to solver noise.

D29 found no local artifact satisfying these demotion conditions.

## Verdict

```text
FAIL_TO_DEMOTE_L64B
FAIL_TO_DEMOTE_L64C
L64A_REMAINS_PLANNING_LEADING_NOT_SOURCE_CERTIFIED
L64B_RETAINED_PRINTED_SOURCE_STRESS_BRANCH
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
```

## Consequence

L64 remains the binding source-authority blocker for a singleton final BGS
model. A final implementation can use L64-A as a planning-leading branch only
if it preserves L64-B and L64-C as unresolved comparator/source-boundary items,
or if a later external/source-generation package resolves C.75.
