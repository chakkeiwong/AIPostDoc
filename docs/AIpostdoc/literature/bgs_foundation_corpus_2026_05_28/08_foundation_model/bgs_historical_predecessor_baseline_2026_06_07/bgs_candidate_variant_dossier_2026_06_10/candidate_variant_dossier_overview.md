# Candidate Variant Dossier Overview

Date: 2026-06-10

## Verdict

```text
NO_RUN_CANDIDATE_VARIANT_DOSSIER_CREATED
FIRST_DOSSIER_WORLDS: VAR-BASE-C; VAR-L64A; VAR-L64B
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
RUNTIME_NOT_AUTHORIZED
SINGLETON_BGS_MODEL_NOT_LICENSED
```

## Dossier Question

Can the first three line-64 worlds be represented as finite row-level planning candidates while
holding line 68 and EQ8 at source-favored planning branches and preserving all comparator branches?

## Short Answer

Yes for no-run dossier planning only. The three worlds isolate line-64 uncertainty:

| variant_id | candidate_id | line-64 status | row-level use |
| --- | --- | --- | --- |
| `VAR-BASE-C` | `BGS-NR-CAND-20260610-L64C-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | unresolved placeholder | safest dossier baseline when no sign choice is licensed |
| `VAR-L64A` | `BGS-NR-CAND-20260610-L64A-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | YAML/Euler negative lagged-deposit branch | leading hypothesis stress world, not certification |
| `VAR-L64B` | `BGS-NR-CAND-20260610-L64B-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` | printed-positive C.75 branch | source-hazard stress world |

All three retain:

```text
L68-A_BANK_HELD_KB_BB as selected source-favored planning branch
L68-B_YAML_TOTAL_K_B as retained comparator
EQ8-A_BGS_SOURCE_YAML_FACTOR as selected source-favored planning branch
EQ8-B_SW_PFEIFER_NO_FACTOR as retained comparator
CBL_EXECUTABLE_CONVENTION_FLAG
OBC_ZLB_NO_RUN_GUARD
QE_OBSERVABLE_MEASUREMENT_FLAG
```

## Dossier-Level Row Consequence

The line-64 choice directly changes only the banker-SDF row family:

```text
NRP-015A
NRP-015B
NRP-015C
```

It also propagates as unresolved/candidate-specific metadata to the SDF-dependent shadow-value rows:

```text
NRP-012
NRP-013
NRP-014
```

The dossier therefore treats `NRP-012` to `NRP-015C` as the hard line-64 quarantine zone. Other
rows remain baseline, source-static, source-favored-with-comparator, guard, or measurement rows
under the row-level plan.

## Variant Use Ranking

| rank | variant | use |
| --- | --- | --- |
| 1 | `VAR-BASE-C` | default no-run planning baseline because it refuses a line-64 sign choice |
| 2 | `VAR-L64A` | first stress world if a future authoring template needs a concrete leading branch |
| 3 | `VAR-L64B` | mandatory printed-source stress world to avoid deleting the C.75 hazard |

The ranking is a workflow ranking, not a correctness ranking.

## Next-Frontier Selector

| next frontier | choose if | output |
| --- | --- | --- |
| `NO_RUN_AUTHORING_TEMPLATE` | the PI wants a future model-file-shaped template with branch comments but still no model file | template/comments only; no `.mod` |
| `LINE64_SOURCE_CODE_WITNESS_PACKAGE` | the dossier is too infected by line 64 to even template safely | source/code/errata witness packet only |
| `DOSSIER_CLAUDE_REVIEW` | completed after dossier creation | read-only review accepted no-run dossier planning only |

Default after local diagnostics:

```text
PI_SELECT_NO_RUN_AUTHORING_TEMPLATE_OR_LINE64_SOURCE_CODE_WITNESS_PACKAGE
```

because a reviewer should check that the three-world dossier has not accidentally promoted
`VAR-L64A` or `VAR-BASE-C` into a model claim.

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
