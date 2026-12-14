# Branch Promotion Table

Date: 2026-06-12

## Decision Question

After fully re-deriving the continuation-bracket term and propagating L64A through NRP-012 to
NRP-016, should L64A remain the first expansion branch?

## Evidence Table

| evidence | effect on L64A | effect on L64B | effect on L64C |
| --- | --- | --- | --- |
| continuation bracket re-derived | supports the shared non-`rd` term in all branches | supports the same bracket term | supports placeholder with same bracket |
| deposit Euler reconstruction | supports negative lagged `rd` | conflicts with literal positive sign | explains why fallback remains needed |
| C.35/C.36 forward rows | shifted L64A makes current `rd_t` appear in `omeg(+1)` naturally | creates stress because SDF and direct deposit channels have opposite intended logic | can carry unresolved sign but less informative |
| C.37/NRP-014 | strongest timing support; current `rd_t` and shifted SDF piece are complementary | loses the simple complement/cancellation pattern | fallback if source conflict cannot be carried |
| C.24/C.76/NRP-016 | old-bank deposit repayment supports lagged timing | does not directly certify positive sign | keeps timing hazard visible |
| printed/public C.75 positive witness | prevents certification | supports retention | supports fallback retention |
| official public/local YAML line 64 | supports L64A as code branch | contradicts L64B | supports need to record code/source conflict |

## Decision

```text
PASS_L64A_REMAINS_FIRST_EXPANSION_WITH_L64B_L64C_RETAINED
```

## Branch Status After Package

| branch | status | reason | next use |
| --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `FIRST_EXPANSION_BRANCH_PLANNING_LEADING_NOT_SOURCE_CERTIFIED` | coherent with deposit Euler, shifted SDF dependence, NRP-012--NRP-016 timing, and official/local YAML | use in the next no-runtime candidate-surface repair/extension packet with explicit branch metadata |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `RETAINED_PRINTED_SOURCE_STRESS_BRANCH` | visible C.75 still supports it, but dependency propagation stresses it | keep as stress branch in all downstream line-64-dependent rows |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | `RETAINED_FALLBACK_BOUNDARY` | source-generation/erratum evidence is still absent | keep as fallback when certification is asked or branch metadata cannot survive |

## Promotion Boundary

This is not a promotion to truth. It is only a first-expansion planning decision:

```text
L64A_PLANNING_LEADING
L64A_NOT_SOURCE_CERTIFIED
L64B_RETAINED
L64C_RETAINED
NO_SINGLETON_BGS_MODEL
```
