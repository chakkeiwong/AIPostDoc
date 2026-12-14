# Line-68/C.77 Witness Comparison Table

Date: 2026-06-10

Artifact class:

```text
line68_c77_witness_comparison_table
```

## Comparison

| comparison row | source/paper witness | YAML/code witness | diagnostic/context witness | consequence |
| --- | --- | --- | --- | --- |
| new-bankers asset base | C.25 and C.77 point to banking-sector holdings and C.77 bank-held bases per `L68W-BGS-C25`/`L68W-BGS-C77` | YAML line 68 uses total `k(-1)` and `b(-1)` per `L68W-YAML-L68` | static diagnostic shows the branch difference is generally nonzero | source-static branch favored; YAML comparator retained |
| adjacent bank-held convention | C.77 uses `Kb`, `Bb` | YAML line 66 uses `kb(-1)`, `bb(-1)` for old-bank net worth | supports bank-held convention context | strengthens `L68-A`, but does not alone certify YAML line 68 as wrong |
| total-versus-bank distinction | source language is banking-sector specific | YAML lines 76-77 separate total from bank-held, household-held, and QE quantities | direct-holdings mini-derivation explains non-alias risk | blocks treating `k,b` as generic aliases for `kb,bb` |
| implementation history | historical C.77 witness map records paper/rendered bank-held fork | same map records projectlib YAML aggregate-stock fork | diagnostic branch history includes bank-held candidate | two-witness fork survives |
| readiness implication | source-static planning evidence | code comparator evidence | no-runtime static evidence only | no YAML edit, `.mod`, runtime, empirical, or corrected-model authorization |

## Branch Evidence Matrix

| branch_id | supporting witnesses | contradicting or limiting witnesses | current status |
| --- | --- | --- | --- |
| `L68-A_BANK_HELD_KB_BB` | `L68W-BGS-C25`; `L68W-BGS-C77`; `L68W-YAML-L66`; `L68W-STATIC-DIAG-003`; `L68W-DIRECT-HOLDINGS`; `L68W-SG300-C77-MAP` | local YAML line 68 uses total `k,b`; runtime/source-generation intent not adjudicated | source-favored no-run branch |
| `L68-B_YAML_TOTAL_K_B` | `L68W-YAML-L68`; `L68W-YAML-L76-L77`; `L68W-SG300-C77-MAP` | BGS C.25/C.77 and static diagnostic favor bank-held branch unless special restrictions hold | retained YAML-faithful comparator |

## Witness Table Verdict

```text
LINE68_C77_WITNESS_COMPARISON_COMPLETE_FOR_LOCAL_NO_RUN_SCOPE
L68_A_SOURCE_FAVORED_FOR_PLANNING_ONLY
L68_B_RETAINED_AS_YAML_COMPARATOR
NO_YAML_BUG_CLAIM
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
```
