# BGS Typo, Ambiguity, And Branch Ledger

Date: 2026-06-09

Scope:

```text
paper/code/source ambiguity ledger after whole-paper annotation; no correction claims
```

## Ledger

Disposition audit:

```text
TREE_BASELINE_TEXT_AUDIT_AND_DISPOSITION_PASS_REPAIRED_AFTER_CLAUDE_REJECT_R1
NO_CLAUDE_ACCEPT_CLAIM
```

The ledger now separates active model ambiguities from guards, flags, and deferred extensions.

## Active Model-Ambiguity Ledger

| issue_id | source location | ambiguity or possible typo | candidate branches | evidence already available | current status | linked live node | next safe action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `AMB-L64-001` | C.75 and YAML line 64 | printed C.75 positive lagged deposit-rate term conflicts with YAML/Euler negative lagged term | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | PDF layout pass, YAML line 64, C.24/C.34/C.37 timing audit | `active_unresolved_two_branch_quarantine` | `BGS-NODE-L64-C75-SIGN` | expand source-grounded branch package; inspect author-code/source records only within that package |
| `AMB-L68-001` | C.25/C.77 and YAML line 68 | source uses bank-held asset base; YAML uses total `k,b` | source bank-held; YAML aggregate alias; implementation shortcut; paper/code mismatch | static line-68 diagnostic and direct-holdings mini-derivation | `active_source_favored_comparator_retained` | `BGS-NODE-L68-C77-ASSET-BASE` | preserve branch flag; do not edit YAML |
| `AMB-EQ8-001` | SW/Pfeifer capital law and BGS C.59 | SW source/code coefficient warning affects BGS capital-law row | source-favored coefficient; executable-witness coefficient; implementation convention | SW study-copy and row table RSP-009 | `source_favored_branch_with_warning` | `BGS-NODE-EQ8-CAPITAL-LAW` | keep branch warning in annotation and future model planning |

## Guard, Flag, And Deferred-Extension Ledger

| issue_id | source location | former node seed | disposition | retained role | next safe action |
| --- | --- | --- | --- | --- | --- |
| `AMB-CBL-001` | C.27/C.41/C.71/C.76/C.81; YAML liquidity rows | `BGS-NODE-CBL-SCALING` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG` | `CBL_EXECUTABLE_CONVENTION_FLAG` | defer runtime/parser scaling until model-spine authorization |
| `AMB-OBC-001` | C.40/C.80; YAML constrained-rate rows; old OBC branches | `BGS-NODE-OBC-ZLB` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD` | `OBC_ZLB_NO_RUN_GUARD` | no runtime until economic rows are fixed and a runtime plan is authorized |
| `AMB-HH-001` | C.52-C.57 | `BGS-NODE-HOUSEHOLD-HABIT-MRS` | `SPLIT_INTO_SMALLER_NODES` | dormant child seeds only | reopen only if C.57 habit-growth or H2M/Ricardian MRS mapping becomes binding |
| `AMB-MEAS-001` | C.82-C.85, C.94-C.96, observables | `BGS-NODE-QE-SCALING-OBSERVABLES` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG` | `QE_OBSERVABLE_MEASUREMENT_FLAG` | no likelihood/posterior/data claim |
| `AMB-METHOD-001` | paper method claims; estimation script | `BGS-NODE-EMPIRICAL-METHOD-LAYER` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD` | `EMPIRICAL_METHOD_NO_RUN_GUARD` | do not resume from pydsge/runtime |
| `AMB-APP-I-001` | Appendix I, I.1-I.2 | `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I` | `DEFER_AS_EXTENSION_NODE` | `DEFERRED_ENDOGENOUS_QE_EXTENSION_NODE` | defer until benchmark spine is stable |
| `AMB-CODE-001` | Appendix C additional-equations note and projectlib YAML | `BGS-NODE-SW-MACRO-BLOCK`; `BGS-NODE-EMPIRICAL-METHOD-LAYER` | `DEMOTE_TO_BASELINE_BLOCK` plus `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD` | code witness, not source oracle | inspect code only as witness under node-specific question |

## Branch Policy

```text
paper_error_or_code_bug_candidate_world_after_alternatives_fail
```

is allowed only after literal-paper, derivation-from-primitives, YAML/code-witness, standard
literature analogue, and implementation-shortcut worlds have been considered for the issue.

## Current Dominance And Non-Dominance

| issue_id | dominant branch? | note |
| --- | --- | --- |
| `AMB-L64-001` | no | source/code sign conflict remains unresolved |
| `AMB-L68-001` | source-favored for planning only | YAML comparator remains live |
| `AMB-CBL-001` | not an active model branch | source-static pass; executable convention flag only |
| `AMB-OBC-001` | not an active model branch | method/runtime guard only |
| `AMB-EQ8-001` | source-favored for planning only | code warning remains visible |

## Non-Claims

```text
NO_PAPER_ERROR_CLAIM
NO_CODE_BUG_CLAIM
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_RUNTIME_VALIDATION
NO_YAML_EDIT_AUTHORIZED
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
