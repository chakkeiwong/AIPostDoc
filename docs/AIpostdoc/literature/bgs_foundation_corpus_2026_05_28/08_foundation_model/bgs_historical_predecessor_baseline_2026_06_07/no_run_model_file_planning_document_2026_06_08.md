# No-Run Model-File Planning Document

Date: 2026-06-08

Bundled execution:

```text
JPI-BGS-NEXT-NO-RUN-MODEL-FILE-PLAN
```

## Purpose

This document is the planning surface for a future model-file author. It is not a `.mod`, not a YAML
edit, and not a runtime plan. It says what a future candidate model file would need to encode, which
branches must be explicit, and which rows cannot be certified cleanly from source-static evidence.

## Evidence Contract

| field | value |
| --- | --- |
| question | What would a future BGS candidate model-file plan need to specify, given the source-static spine? |
| baseline/comparator | row-level source-static planning table after PDW-012, source-static readiness gate, static diagnostics |
| primary criterion | produce a planning document with row groups, branch policy, unresolved-row policy, runtime gate, and non-claims |
| veto diagnostics | creating or editing `.mod`/YAML files, silently certifying line 64, dropping YAML-faithful line-68 comparator, treating `cbl` scaling as runtime-validated |
| non-claims | no corrected model, no executable model file, no solver validation, no empirical claim |

## Candidate Model-File Planning Units

| unit_id | future model-file block | planning status | required policy |
| --- | --- | --- | --- |
| `MFP-001` | declarations and symbol taxonomy | `PLAN_READY` | separate total stocks, holder-specific stocks, returns, policy rates, observables, and shocks |
| `MFP-002` | SW-style macro block | `PLAN_READY_WITH_EQ8_BRANCH` | include source-favored capital-law factor; retain Pfeifer executable discrepancy note |
| `MFP-003` | household split and direct holdings | `PLAN_READY` | use MS00C3I direct-holdings rows and market-clearing interpretation |
| `MFP-004` | rate taxonomy | `PLAN_READY` | keep `rn`, `r`, `rr`, `rd`, `rk`, `rb`, and `u` distinct |
| `MFP-005` | bank balance-sheet/incentive block | `PLAN_READY_WITH_CBL_FLAG` | include liquidity support term but flag executable scaling convention |
| `MFP-006` | bank shadow values | `PLAN_READY_EXCEPT_LINE64` | rows 58, 60, 62 plannable; line 64 requires two-branch quarantine after C.75 PDF-layout reinspection |
| `MFP-007` | old/new banker net worth | `PLAN_READY_WITH_LINE68_BRANCH` | line 66 plannable with `cbl` flag; line 68 must use explicit branch policy |
| `MFP-008` | fiscal and long-bond block | `PLAN_READY` | preserve BGS fiscal/long-bond static rows |
| `MFP-009` | capital/bond market clearing and QE quantities | `PLAN_READY` | use total/holder split from MS00C3I |
| `MFP-010` | flex block and output gap | `PLAN_READY_WITH_BOUNDARY_NOTE` | preserve as static target; no runtime claim about bank frictions in flex block |
| `MFP-011` | shocks and observables | `PLAN_READY_STATIC_MEASUREMENT_ONLY` | no likelihood/posterior/counterfactual claim |
| `MFP-012` | OBC/ZLB method layer | `PLAN_NOT_EXECUTABLE_READY` | planning document may name method hooks only; runtime semantics deferred |

## Unresolved-Row Policy For Line 64

Line 64 must not be silently copied into a future candidate as certified source truth.

Allowed planning representation:

```text
row_id: RSP-015 / line 64 banker SDF
primary token: YAML rd(-1), but not source-certified
status: TWO_BRANCH_QUARANTINE_REQUIRED
source basis: C.24/C.34/C.37 and adjacent YAML rows support lag plausibility
blocker: rendered C.75 prints a positive lagged deposit-rate term while YAML/Euler reconstruction uses a negative term
runtime status: NOT_AUTHORIZED_TO_RUN
claim boundary: not source-certified, not corrected, not executable-validated
```

After `PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION`, future planning must keep these branches explicit:

| branch | row content | evidence role | status |
| --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `OM*omeg_t = -OM*rd_{t-1} + theta*NU_N*((1+MU)*nu_n_t + MU*mu_t)` | local YAML plus reconstructed household-Euler logic from C.24/C.34 | leading implementable no-runtime hypothesis, not source-certified |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `Omega*omeg_t = +Omega*rd_{t-1} + theta((1+mu)nu_n*hat(nu_n_t)+nu_n*mu*hat(mu_t))` | literal rendered BGS C.75, page 57 | direct print witness, but conflicts with YAML and the usual log-linearized Euler identity |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | preceding C.75 sentence appears to use `R^d_t` while C.75 uses `r^d_{t-1}` | source-layout/text hazard | not a model branch; records the ambiguity |

Forbidden representations:

```text
line64_certified_source_consistent
line64_corrected_by_intuition
line64_resolved_by_copying_yaml
line64_resolved_by_printed_C75_only
line64_resolved_by_pydsge_parser_without_source_policy
```

## Branch Policy For Line 68

The planning document must carry two line-68 branches:

| branch | row content | status |
| --- | --- | --- |
| `L68-A_SOURCE_FAVORED` | entrant net worth uses bank-held `kb(-1), bb(-1)` | primary source-static branch |
| `L68-B_YAML_FAITHFUL` | entrant net worth uses total `k(-1), b(-1)` | comparator/static YAML witness |

The future no-run model-file plan may name `L68-A_SOURCE_FAVORED` as the primary branch, but it must
retain `L68-B_YAML_FAITHFUL` as a comparator until a runtime or author-code check is authorized.

Forbidden:

```text
declaring YAML line 68 a bug
editing YAML line 68
dropping the YAML-faithful comparator
```

## Liquidity `cbl` Policy

The future plan may treat liquidity as source-static plannable:

```text
line 56: liquidity relaxes the bank IC/loan-supply row through (lamb_cbl+NU_CBL)*cbl
line 66: liquidity affects old-bank net worth through (R-RCBL)/Y*cbl(-1)
line 133: cbl follows an AR(1)
line 136: cbl enters aggregate QE
line 155: CBL observable equals cbl
```

But it must carry:

```text
CBL_LEVEL_VERSUS_GDP_RATIO_EXECUTABLE_CONVENTION_FLAG
```

This is not a source-static blocker after PDW-012. It is a runtime/parser magnitude flag.

## Runtime Gate Specification

Runtime remains blocked until a separate plan exists. A future runtime plan must include:

| gate item | required evidence |
| --- | --- |
| environment | pydsge/Dynare version, dependency manifest, no hidden installs |
| parser behavior | YAML parse log and generated equation list |
| calibration | evaluated values for all steady-state ratios and shadow values |
| static residuals | residuals for macro, bank, market-clearing, shock, and observable rows |
| branch comparison | line 68 source-favored vs YAML-faithful diagnostic variant |
| line 64 handling | explicit `L64-A`/`L64-B` branch policy before any parser interpretation |
| liquidity scaling | test whether `cbl` behaves as level, GDP ratio, percentage, or parser-scaled observable |
| OBC/ZLB | method hook tested separately from economic row validity |
| veto diagnostics | parse failure, residual failure, indeterminacy, liquidity ambiguity, line-68 material difference, OBC mismatch |

## Binary Verdict

```text
NO_RUN_MODEL_FILE_PLANNING_DOCUMENT_CREATED
CLEAN_MODEL_FILE_CREATION_STILL_NOT_AUTHORIZED
LINE64_TWO_BRANCH_QUARANTINE_REQUIRED_AFTER_C75_LAYOUT_REINSPECTION
```

The no-run planning surface is now coherent enough for a future author to draft a candidate-model
plan, but not a model file. The difference matters: a plan can carry unresolved rows and branch
policies; an executable model must choose and validate them.

## PATH-A Update

The recommended line-64 PDF-layout reinspection has now run:

```text
PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION_COMPLETED
```

Result:

```text
C75_PDF_LAYOUT_CONFIRMS_POSITIVE_PRINTED_RD_LAG
YAML_LINE64_NEGATIVE_RD_LAG_REMAINS_CODE_EULER_LEADING_HYPOTHESIS
LINE64_CLEAN_SOURCE_CERTIFICATION_FAILED
```

## Next Action

```text
PATH_B_NO_RUN_MODEL_FILE_PLAN_REVIEW_AND_PI_CHECKPOINT_COMPLETED
```

Reason: line 64 is now properly quarantined rather than resolved. The next checkpoint should review
whether the no-run model-file plan is coherent enough to guide a future candidate-authoring plan,
without creating a `.mod`, editing YAML, or starting runtime debugging.

## PATH-B Review Update

The PATH-B checkpoint has now reviewed this planning surface:

```text
path_b_no_run_model_file_plan_review_pi_checkpoint_2026_06_09.md
```

Review verdict:

```text
NO_RUN_MODEL_FILE_PLAN_ACCEPTED_AS_PLANNING_SURFACE_ONLY
CLEAN_MODEL_FILE_CREATION_STILL_NOT_AUTHORIZED
CANDIDATE_AUTHORING_PLAN_DEFERRED_PENDING_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION
SUPERSEDED_NEXT_ACTION_PATH_C_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION_FOR_LINE64
```

Reason at the time: the plan keeps line 64, line 68, liquidity `cbl`, OBC/method boundaries,
runtime deferral, and non-claims visible. Since PATH-A confirmed a real printed C.75 versus
YAML/Euler sign conflict, PATH-B originally selected author-code/source-erratum inspection before
candidate authoring. The common-sense audit below supersedes that as the main frontier.

Common-sense audit update:

```text
NEXT_ACTION_PATH_C_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION_FOR_LINE64_SUPERSEDED_AS_MAIN_FRONTIER
PATH_C_DEMOTED_TO_CHILD_NODE_UNDER_BGS_NODE_L64_C75_SIGN
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

Reason: the no-run model-file planning surface is coherent, but line-64-only source/erratum search
is too narrow as the main scholarly next step. The whole BGS paper must be annotated and ambiguous
rows must be converted into a hypothesis-node registry before a child node is expanded.

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
```
