# Branch And Guard Implication Matrix

Date: 2026-06-13

## Core Lesson

```text
ZERO_RESIDUALS_DO_NOT_ADJUDICATE_BRANCHES_OR_GUARDS
```

Because the zero-residual result is mechanically expected for a homogeneous linearized model at
zero init/shocks, it has weak discriminatory power for L64/L68/EQ8 branch truth and guard validity.

## Branch Implications

| branch family | active branch in current draft | residual result | implication | still required |
| --- | --- | --- | --- | --- |
| L64 | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | rows 25-29 zero | no immediate mechanical residual blocker for L64-A | keep `L64-B` and `L64-C`; stress branch alternatives at nonzero diagnostic points before promotion |
| L68 | `L68-A_BANK_HELD_KB_BB` | row 30 zero | no immediate mechanical residual blocker for L68-A | keep `L68-B`; compare entrant net-worth variants under a branch-stress gate |
| EQ8 | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | rows 19 and 49 zero | no immediate mechanical residual blocker for EQ8-A | keep `EQ8-B`; compare capital-accumulation shock scaling under a branch-stress gate |

## Guard Implications

| guard | residual result | implication | still required |
| --- | --- | --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | rows 24, 29, 70, 71 zero | CBL terms do not create a zero-baseline residual blocker | level/GDP/unit convention review before promotion |
| `OBC_ZLB_NO_RUN_GUARD` | rows 72-75 zero | placeholder `r = rn` is mechanically residual-free | separate OBC/ZLB method semantics and solution evidence |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | rows 68-75 zero | QE measurement-facing variables are mechanically represented | observable/data/measurement contract before empirical work |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | no YAML edit and rows parse/run | YAML witness can generate a mechanically runnable draft | source-truth still requires paper/code/derivation comparison |
| `RUNTIME_NO_RUN_BOUNDARY` | crossed only for residual-only gate | residual-only gate is now complete | stronger runtime commands still need separate authorization |

## Negative Implication

The residual result should not be used to choose the active branch. At zero, many competing linear
branch equations would also be residual-free. A branch test needs either:

- source-led derivation adjudication;
- generated-equation delta comparison;
- nonzero diagnostic residual probes;
- or dynamic/determinacy checks across a documented branch portfolio.

## Matrix Verdict

```text
BRANCH_AND_GUARD_STATUS_UNCHANGED_BY_ZERO_RESIDUAL_SUCCESS
```

The current active branch remains a planning-leading candidate, not a certified BGS model.
