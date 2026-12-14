# BGS Candidate Variant Dossier Plan

Date: 2026-06-10

Status:

```text
EXECUTION_PLAN_CREATED_AND_ENTERED
```

## Objective

Continue after the accepted no-run candidate-authoring protocol by creating a no-run candidate
variant dossier for exactly the first three branch-preserving worlds:

```text
VAR-BASE-C
VAR-L64A
VAR-L64B
```

The dossier must make the line-64 alternatives concrete at row level while holding line 68 and EQ8
at their source-favored planning branches and keeping all comparator branches visible.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the three first line-64 no-run worlds be represented as finite row-level dossiers without collapsing into a fake singleton BGS model? |
| baseline/comparator | accepted no-run row-level plan v1, accepted no-run candidate-authoring protocol after Claude R2, branch-preserving spine v1, and per-node derivation package |
| primary criterion | dossier package with overview, one dossier table for each of `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B`, row coverage sidecar, branch-vector sidecar, source-anchor sidecar, non-claims sidecar, and close record |
| veto diagnostics | any candidate is called corrected/the BGS model; a `.mod`/YAML/runtime/empirical/thesis/PDF action is authorized; L64B or L64C disappears; L68B or EQ8B comparator disappears; `CBL`, OBC/ZLB, QE/observable layers are promoted from flags/guards to correctness evidence; row coverage omits SDF-dependent rows |
| explanatory diagnostics | local grep for all three variant IDs, line-64 branches, comparator branches, `NRP-012` to `NRP-015C`, quarantine non-claims, and no-authoring/no-runtime boundaries |
| artifact preserving result | this plan plus files under `bgs_candidate_variant_dossier_2026_06_10/` |
| not concluded | no singleton BGS model, no corrected BGS model, no executable `.mod`, no YAML edit, no pydsge/Dynare validation, no empirical replication, no thesis/final PDF progress |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: consumes accepted row-level plan and protocol; does not revert to old candidate search |
| proxy metrics | pass: dossier is useful only if row coverage and branch quarantine are explicit; file count is not criterion |
| missing stop condition | pass: stop before model-file authoring, YAML edits, runtime, empirical work, and thesis/PDF claims |
| unfair comparison | pass: first dossiers isolate line 64 while holding source-favored line 68/EQ8 fixed and preserving L68B/EQ8B comparators |
| hidden assumptions | pass: `VAR-BASE-C` remains unresolved placeholder, not a chosen sign; `VAR-L64A` and `VAR-L64B` are stress worlds, not certification |
| stale context | pass: follows accepted no-run protocol R2 and row-level plan R2 repairs |
| artifact mismatch | pass: outputs dossier/sidecars only; no `.mod`, no YAML, no runtime |

Audit verdict:

```text
PASS_TO_EXECUTE_CANDIDATE_VARIANT_DOSSIER
```

## Execution Checklist

| step | required output |
| --- | --- |
| `CVD-001` | `README.md` for dossier package |
| `CVD-002` | `candidate_variant_dossier_overview.md` |
| `CVD-003` | `variant_dossier_VAR_BASE_C.md` |
| `CVD-004` | `variant_dossier_VAR_L64A.md` |
| `CVD-005` | `variant_dossier_VAR_L64B.md` |
| `CVD-006` | `row_coverage.md` |
| `CVD-007` | `branch_vector.md` |
| `CVD-008` | `source_anchor_map.md` |
| `CVD-009` | `non_claims.md` |
| `CVD-010` | `close_record.md` with diagnostics and next-frontier selector |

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
