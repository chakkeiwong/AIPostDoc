# Candidate World A: Source-Faithful Static Contract

Date: 2026-06-07

Candidate ID:

```text
BGS-CW-A
```

## Branch Definition

| break_id | source-faithful choice | canonical authority | support witness | diagnostic status |
| --- | --- | --- | --- | --- |
| `BREAK-EQ8-001` | include `(1+betabar*gamma)` in the investment-shock coefficient of the capital law | `SWMOD-SEQ-032`; SW `.mod` header warning lines 18-28 | BGS YAML lines 45 and 104 already include the factor | `static_residual_not_run` |
| `BREAK-L64-001` | keep line 64 unresolved with `L64-B_PRINTED_C75_POSITIVE_RD_LAG` as the literal source-print branch and `L64-A_CODE_EULER_NEGATIVE_RD_LAG` as the derivation/code comparator | `SEQ-BGS-006`; `SEQ-GK2013-011` to `SEQ-GK2013-013` | `line64_c75_pdf_layout_reinspection_2026_06_08.md`; `break_l64_banker_sdf_timing_derivation/`; YAML line 64 as code witness | `two_branch_quarantine_no_runtime_certificate` |
| `BREAK-L68-001` | use bank-held assets `kb(-1)` and `bb(-1)` for new-bankers' starting net worth | `SEQ-BGS-006`; BGS C.25/C.77 | scaling bundle C.77 section; YAML line 68 as contrast | `static_residual_not_run` |

## Intended Static Candidate

Candidate A is the branch a source-led reconstruction would try first:

```text
SW paper-corrected capital-law factor
+ unresolved banker-SDF timing with rd(-1) as leading no-runtime hypothesis
+ bank-held entrant net-worth base
```

This is not "the correct BGS model." It is a disciplined source-faithful candidate for later static
comparison.

## Required Before Any `.mod` Or Runtime

1. Write a static residual diagnostic plan that names the exact equations to compare.
2. Decide whether line-64 timing can be expressed without runtime semantics.
3. Compare Candidate A only against Candidate B and one-break mixed candidates.
4. Keep BGS YAML as target witness, not model truth.

## Contract Verdict

```text
BGS_CW_A_SOURCE_FAITHFUL_STATIC_CONTRACT_UPDATED_LINE64_UNRESOLVED
NO_MODEL_FILE
NO_RUNTIME
NO_CORRECTED_MODEL_CLAIM
```
