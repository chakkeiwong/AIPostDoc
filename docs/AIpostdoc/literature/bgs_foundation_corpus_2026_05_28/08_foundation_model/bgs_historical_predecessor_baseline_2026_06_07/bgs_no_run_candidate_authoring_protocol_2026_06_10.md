# BGS No-Run Candidate-Authoring Protocol

Date: 2026-06-10

Plan:

```text
docs/plans/bgs_no_run_candidate_authoring_protocol_plan_2026_06_10.md
```

## Verdict

```text
NO_RUN_CANDIDATE_AUTHORING_PROTOCOL_CREATED
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
RUNTIME_NOT_AUTHORIZED
SINGLETON_BGS_MODEL_NOT_LICENSED
```

This protocol governs how future candidate variants may be planned. It does not create a `.mod`,
edit YAML, run pydsge/Dynare, or certify a corrected BGS model.

## Authoring Principle

Candidate authoring may begin only after a future explicit authorization. Until then, every
candidate is a named no-run world with:

```text
candidate_id
row_plan_version
branch_vector
required row IDs
source anchors
comparator branches retained
forbidden claims
review status
```

No candidate may be called "the BGS model." The strongest allowed phrase is:

```text
source-favored no-run candidate world
```

## Candidate ID Scheme

| component | allowed values |
| --- | --- |
| prefix | `BGS-NR-CAND` |
| date | `YYYYMMDD` |
| line-64 branch | `L64A`, `L64B`, or `L64C` |
| line-68 branch | `L68A` or `L68B` |
| EQ8 branch | `EQ8A` or `EQ8B` |
| guard suffix | `CBLFLAG-OBCGUARD-QEFLAG` when applicable |

Example:

```text
BGS-NR-CAND-20260610-L64C-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG
```

This example is a name only. It is not a model file and not an implemented candidate.

## Branch Meanings

| code | full branch ID | interpretation |
| --- | --- | --- |
| `L64A` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | leading no-run line-64 hypothesis; plausible but uncertified |
| `L64B` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | printed-positive C.75 branch retained as source/layout hazard |
| `L64C` | `L64-C_C75_IDENTITY_TIMING_HAZARD` | unresolved placeholder branch; safest when no sign choice is licensed |
| `L68A` | `L68-A_BANK_HELD_KB_BB` | source-favored new-bankers asset base |
| `L68B` | `L68-B_YAML_TOTAL_K_B` | YAML-total comparator |
| `EQ8A` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | source/BGS-YAML capital-law coefficient |
| `EQ8B` | `EQ8-B_SW_PFEIFER_NO_FACTOR` | SW/Pfeifer executable comparator coefficient |

## Mandatory Candidate Ledger Rows

Every planned candidate variant must fill:

| field | requirement |
| --- | --- |
| `candidate_id` | follows the ID scheme exactly |
| `row_plan_version` | cites `bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` or successor |
| `branch_vector` | lists one line-64 branch, one line-68 branch, one EQ8 branch, plus guard flags |
| `row_scope` | lists affected `NRP-*` rows |
| `source_anchor_map` | cites source/card/row files for each non-baseline branch |
| `comparator_retention` | says which comparator branches remain visible |
| `singleton_guard` | states `NO_SINGLETON_BGS_MODEL` |
| `authoring_status` | `NOT_AUTHORIZED_TO_AUTHOR` unless a later PI-approved authoring plan exists |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |
| `review_status` | no stronger than no-run planning review unless later evidence exists |

## Candidate Authoring Gate

Before any candidate file can be authored, a future plan must pass all rows:

| gate | pass condition |
| --- | --- |
| row coverage | every model row maps to an `NRP-*` row or a named new row with source anchor |
| branch exposure | all branch-sensitive rows expose branch IDs in comments or metadata |
| line-64 propagation | `NRP-012` to `NRP-015C` explicitly carry the chosen or unresolved line-64 world |
| comparator preservation | non-selected L64/L68/EQ8 worlds remain recorded in sidecar |
| guard preservation | `CBL`, OBC/ZLB, QE/measurement flags remain in file metadata and sidecar |
| no-runtime boundary | authoring does not run pydsge/Dynare or tune solvers |
| no-singleton boundary | candidate names never become corrected-model names |

## Stop Conditions

Stop and do not author a candidate if:

```text
line64 branch is selected without citing why L64B/L64C were rejected
line68 comparator disappears
EQ8 comparator disappears
cbl flag is treated as solved runtime scaling
OBC/ZLB guard is converted into economic evidence
measurement rows are used as empirical validation
candidate name omits branch vector
row in candidate file lacks NRP/source anchor
```

## Review Requirements

A candidate protocol review may accept only the planning surface. It cannot certify:

```text
mathematical correctness of BGS
equation completeness
runtime readiness
empirical replication
thesis progress
product capability
implementation readiness
funding-panel readiness
```

Review prompts must ask at minimum:

```text
Are branch vectors explicit?
Are unresolved branches preserved?
Are source-favored branches overclaimed?
Are guard/measurement/method layers kept out of economic correctness?
Is any runtime/model-file/YAML work accidentally authorized?
```

## Next Frontier Selector

After this protocol is accepted, the next safe frontier is not automatic model authoring. Choose:

| option | choose if | output |
| --- | --- | --- |
| `CANDIDATE_VARIANT_DOSSIER` | we want a no-run dossier for 2-3 named candidate worlds | dossier only; no `.mod` |
| `LINE64_SOURCE_CODE_WITNESS_PACKAGE` | reviewers decide L64A/L64B/L64C ambiguity is too infectious for dossier planning | source/code witness package |
| `NO_RUN_AUTHORING_TEMPLATE` | we need a future template for branch metadata comments before authoring | template only; no model file |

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
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
