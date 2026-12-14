# Candidate World B: Code-Faithful Static Contract

Date: 2026-06-07

Candidate ID:

```text
BGS-CW-B
```

## Branch Definition

| break_id | code/YAML-faithful choice | canonical authority | support witness | diagnostic status |
| --- | --- | --- | --- | --- |
| `BREAK-EQ8-001` | follow the Pfeifer SW `.mod` executable witness without the `(1+cbetabar*cgamma)` factor | `SWMOD-SEQ-032`; SW `.mod` lines 250-251 and 312-313 | SW header warning `SWDISC-003`; BGS YAML lines 45 and 104 as contrast | `static_residual_not_run` |
| `BREAK-L64-001` | preserve local YAML line 64 with negative lagged `rd(-1)`, while retaining printed C.75 positive-sign branch as unresolved source conflict | `SEQ-BGS-006`; BGS C.24/C.34/C.37/C.75 | YAML line 64; `line64_c75_pdf_layout_reinspection_2026_06_08.md`; `break_l64_banker_sdf_timing_derivation/` | `yaml_faithful_negative_rd_lag_with_source_print_conflict` |
| `BREAK-L68-001` | preserve local YAML line 68 with total `k(-1)` and `b(-1)` | `SEQ-BGS-006` | YAML line 68; scaling bundle C.77 section as contrast | `static_residual_not_run` |

## Intended Static Candidate

Candidate B is the branch a code-witness reconstruction would try first:

```text
SW executable-witness capital-law coefficient
+ YAML-faithful banker-SDF timing with unresolved source certification
+ YAML-faithful entrant net-worth base
```

This is not "the author-correct model." It is a disciplined code-faithful candidate for later static
comparison.

## Required Before Any `.mod` Or Runtime

1. Keep all source/code divergences visible as branch choices.
2. Do not call BGS YAML line 64 or 68 correct merely because they are in local code.
3. Do not call SW `.mod` equation (8) correct merely because it is executable.
4. Compare Candidate B only under the same static diagnostic plan as Candidate A.

## Contract Verdict

```text
BGS_CW_B_CODE_FAITHFUL_STATIC_CONTRACT_UPDATED_LINE64_UNRESOLVED
NO_MODEL_FILE
NO_RUNTIME
NO_CORRECTED_MODEL_CLAIM
```
