# Line 64 C.75 PDF Layout Reinspection

Date: 2026-06-08

Bundled execution:

```text
PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION
```

## Objective

Inspect the actual BGS PDF layout around C.75 and adjacent C.34/C.37/C.76 rows to decide whether
YAML line 64 can be source-certified, must remain unresolved, or requires author-code/runtime
evidence.

## Evidence Contract

| field | value |
| --- | --- |
| question | Does rendered PDF layout resolve BGS/YAML line 64's banker-SDF sign and timing? |
| comparator | previous status: `rd(-1)` was plausible from C.24/C.34/C.37/YAML context, but not certified because C.75 was print/extraction hazardous |
| primary criterion | classify line 64 as certified, source-inconsistent, or unresolved with explicit branch policy |
| veto diagnostics | no `.mod`, no YAML edit, no pydsge/Dynare run, no empirical claim, no thesis/final-PDF claim |
| artifact preservation | this note plus `bgs_c75_page_layout_evidence-057.png` |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | passed: inspection starts from BGS PDF, BGS text extract, and local YAML witness, not pydsge behavior |
| proxy metric | passed: a clean screenshot is not treated as model correctness |
| hidden assumption | explicit: the log-linearized household Euler identity is a derivation argument, not a source override |
| stale context | passed: previous line-64 timing package and no-run planning document were read |
| artifact mismatch | passed: output is a line-64 branch decision, not a model file |

Audit verdict:

```text
PATH_A_PLAN_PASSES_FOR_SOURCE_LAYOUT_REINSPECTION_ONLY
```

## Inspected Evidence

| evidence_id | source | finding | implication |
| --- | --- | --- | --- |
| `L64-PDF-C75-P57` | `00_seed_papers/bgs_qe_primary.pdf`, rendered page 57 | C.75 visibly prints `Omega*omeg_t = Omega*rd_{t-1} + theta(...)` with a positive lagged deposit-rate term | literal source print conflicts with YAML line 64's negative lagged term |
| `L64-PDF-C75-SENTENCE` | same page | preceding sentence states an identity of the form `(Lambda_t/Lambda_{t-1}) R^d_t = 1` | the sentence itself is timing-hazardous relative to the lagged term in C.75 and C.24 |
| `L64-PDF-C34-P51` | rendered page 51 | C.34 defines the banker SDF using a one-period household SDF ratio from `t-1` to `t` | supports using a household Euler identity, but does not by itself settle sign/timing |
| `L64-PDF-C37-P51` | rendered page 51 | C.37 has the forward net-worth value using current `R^d_t` | supports current deposit rate in forward FOCs |
| `L64-PDF-C24-P49` | rendered page 49 | old-bank net worth uses deposit repayment from the previous period | supports lagged deposit-rate repayment in time-`t` bank payoff rows |
| `L64-YAML-L64` | `03_code_and_replication_sources/bgs_rnk_exo.yaml`, line 64 | local model witness uses `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` | code/Euler-reconstruction branch has negative lagged deposit-rate term |
| `L64-YAML-L66` | same, line 66 | old-bank net worth uses `-R*D_Y*rd(-1)` | adjacent YAML timing agrees with C.24 repayment timing |

## Branch Decision

The PDF-layout pass does not certify YAML line 64. It makes the unresolved status sharper:

| branch_id | content | evidence role | status |
| --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `OM*omeg_t = -OM*rd_{t-1} + continuation term` | local YAML witness plus reconstructed household-Euler logic from C.24/C.34 | leading implementable no-runtime hypothesis, not source-certified |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `Omega*omeg_t = +Omega*rd_{t-1} + continuation term` | literal rendered C.75 on PDF page 57 | direct print witness, but conflicts with YAML and the usual log-linearized Euler identity |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | the sentence before C.75 appears to use `R^d_t` while C.75 uses `r^d_{t-1}` | source-layout/text hazard | not a model branch; records source ambiguity |

## Decision Table

| field | verdict |
| --- | --- |
| decision | keep line 64 unresolved with explicit two-branch policy |
| primary criterion status | `FAIL_CLEAN_CERTIFICATION_PASS_BRANCH_QUARANTINE`: PDF layout confirms a positive printed C.75 term, while YAML and Euler reconstruction use a negative term |
| veto diagnostic status | `PASS`: no model file, YAML edit, runtime, empirical, or thesis claim was created |
| strongest source conclusion | BGS C.75 has a real paper-print/code-implementation conflict, not merely a text-extraction artifact |
| strongest non-source conclusion | `rd(-1)` timing remains plausible, but the sign cannot be source-certified |
| next justified action | preserve both line-64 branches in no-run planning; require author-code/source-erratum/runtime evidence before executable candidate creation |

## Binary Verdict

```text
PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION_COMPLETED
C75_PDF_LAYOUT_CONFIRMS_POSITIVE_PRINTED_RD_LAG
YAML_LINE64_NEGATIVE_RD_LAG_REMAINS_CODE_EULER_LEADING_HYPOTHESIS
LINE64_CLEAN_SOURCE_CERTIFICATION_FAILED
LINE64_TWO_BRANCH_QUARANTINE_REQUIRED
MODEL_FILE_CREATION_STILL_NOT_AUTHORIZED
```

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
