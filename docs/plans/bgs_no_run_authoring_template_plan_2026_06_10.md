# BGS No-Run Authoring Template Plan

Date: 2026-06-10

Status:

```text
EXECUTION_PLAN_CREATED_AND_ENTERED
```

## Objective

Continue after the accepted no-run candidate variant dossier by planning a comments-only,
model-file-shaped authoring template for:

```text
VAR-BASE-C
VAR-L64A
VAR-L64B
```

The template is allowed to preserve branch metadata, row IDs, source anchors, and stop conditions.
It is not allowed to become a `.mod` file, YAML edit, executable model, runtime ladder, singleton
BGS branch choice, corrected-model claim, thesis-progress claim, product-capability claim, or
implementation-readiness claim.

## Position In Current Chain

Accepted upstream chain:

```text
supervised PI-facing Workbench pilot
-> PI-approved whole-paper annotation gate refresh
-> existing whole-paper annotation/node/crosswalk package verified
-> no-run candidate-authoring protocol accepted with limits
-> no-run candidate variant dossier accepted for planning only
```

Current selector consumed:

```text
PI_SELECT_NO_RUN_AUTHORING_TEMPLATE_OR_LINE64_SOURCE_CODE_WITNESS_PACKAGE
```

Selected path for this plan:

```text
NO_RUN_AUTHORING_TEMPLATE
```

Alternative retained:

```text
LINE64_SOURCE_CODE_WITNESS_PACKAGE
```

Use the alternative only if line-64 uncertainty is judged too infectious for even a comments-only,
model-file-shaped template.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can we specify a no-run authoring template surface that preserves the three accepted branch worlds without authoring a model file or choosing a singleton BGS model? |
| baseline/comparator | accepted candidate variant dossier close record, dossier overview, branch vector, row coverage, source-anchor map, non-claims sidecar, and accepted no-run candidate-authoring protocol |
| primary criterion | a future template package is fully specified as comments-only artifacts with branch metadata for `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B`, row/source anchors, branch survival checks, blocked-action checks, and close record |
| veto diagnostics | any `.mod`/YAML/runtime artifact is created or authorized; executable Dynare/pydsge syntax appears; one line-64 branch is promoted to the BGS model; `VAR-BASE-C`, `VAR-L64A`, or `VAR-L64B` disappears; CBL/OBC/QE flags become correctness evidence; review acceptance is treated as mathematical certification |
| explanatory diagnostics | grep checks for all variant IDs, line-64 branch IDs, retained comparator branches, key NRP rows, no-authoring/no-runtime boundaries, and non-claims |
| artifact preserving result | this plan; future package under `bgs_no_run_authoring_template_2026_06_10/` if execution is separately authorized |
| not concluded | no BGS correctness, no singleton model, no corrected model, no executable `.mod`, no YAML edit, no pydsge/Dynare validation, no empirical replication, no thesis/final PDF progress, no product capability, no implementation readiness |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: consumes the accepted dossier and protocol rather than rewinding to whole-paper annotation, line-64-only hunting, or runtime work |
| proxy metrics | pass: template count and file count are not promotion criteria; branch survival and blocked-action discipline are the criteria |
| missing stop condition | pass: stop after a comments-only template package and close record; no `.mod`, YAML, runtime, empirical work, or thesis/PDF claim |
| unfair comparison | pass: `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B` remain separate worlds; retained L68/EQ8 comparators must stay visible |
| hidden assumptions | pass with limits: default template path assumes the dossier preserved enough branch metadata to plan safely; line-64 correctness remains unresolved |
| stale context | pass: follows the 2026-06-10 dossier close record and reset memo, not the older master-program pointer to the already completed dossier |
| environment mismatch | pass: no runtime environment is needed; any GPU/CUDA/Dynare/pydsge signal would be irrelevant to this plan |
| artifact mismatch | pass: planned output is a markdown/comments surface, not an executable model or source edit |

Audit verdict:

```text
PASS_TO_PLAN_NO_RUN_AUTHORING_TEMPLATE_ONLY
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| select `NO_RUN_AUTHORING_TEMPLATE` | dossier close record and reset memo default recommendation | the dossier already preserved the three line-64 worlds without singleton collapse | template surface could accidentally imply an executable candidate exists | verify no `.mod`, YAML, runtime command, or executable syntax is introduced | reviewed default for planning only |
| keep `VAR-BASE-C` first | dossier ranking and branch vector | safest no-run baseline because it refuses a line-64 sign choice | unresolved placeholder could be mistaken for a corrected compromise | require explicit unresolved-placeholder label near every `VAR-BASE-C` template block | baseline placeholder |
| include `VAR-L64A` and `VAR-L64B` | accepted dossier scope | both stress worlds are needed to avoid deleting either line-64 interpretation | one stress world could be treated as the chosen model | require branch-survival checklist rows for both variants | hypothesis/stress worlds |
| model-file-shaped comments only | reset memo boundary | tests whether metadata survives before model authoring | comments drift into executable Dynare/pydsge syntax | grep for blocked declarations, `.mod`, `.yaml`, runtime commands, and model-authoring verbs | convenience surface, not implementation |
| hold line 68 and EQ8 at source-favored planning branches with comparators retained | dossier plan and branch vector | isolates line-64 uncertainty for the first template pass | source-favored branches could be overclaimed as corrected | require visible retained-comparator comment rows for L68B and EQ8B | planning convention only |

## Planned Template Package

If this plan is executed later, create a directory:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_authoring_template_2026_06_10/
```

Required files:

| step | required output |
| --- | --- |
| `NAT-001` | `README.md` stating comments-only scope, upstream artifacts, and non-claims |
| `NAT-002` | `no_run_authoring_template.md` with non-executable comment blocks for all three variants |
| `NAT-003` | `branch_metadata_schema.md` defining variant ID, candidate ID, selected branch, retained alternatives, source anchors, and row IDs |
| `NAT-004` | `row_to_template_comment_map.md` mapping NRP rows into template comments without executable equations |
| `NAT-005` | `branch_survival_checklist.md` proving `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B` survived the surface |
| `NAT-006` | `source_anchor_comment_map.md` tying each comment block to accepted source-anchor rows |
| `NAT-007` | `blocked_actions.md` listing `.mod`, YAML, pydsge, Dynare, runtime, empirical, singleton, corrected-model, thesis, product, and implementation blocks |
| `NAT-008` | `non_claims.md` restating bounded no-run/template-only claims |
| `NAT-009` | `close_record.md` with diagnostics and next-frontier selector |

Forbidden files:

```text
*.mod
*.yaml
*.yml
```

Forbidden actions:

```text
candidate_model_authoring
clean_mod_file_creation
yaml_editing
pydsge_installation
pydsge_runtime_ladder
dynare_runtime_debugging
empirical_replication
thesis_snapshot_or_final_pdf_claim
```

## Template Content Boundary

Allowed content:

| allowed item | reason |
| --- | --- |
| comment-only blocks | preserves row order and branch metadata without parseable model syntax |
| variant IDs and candidate IDs | lets future reviewers trace the accepted dossier worlds |
| NRP row IDs and source anchors | keeps every comment tied to accepted row/source evidence |
| retained alternatives | prevents deletion of line-64, line-68, and EQ8 comparators |
| blocked-action markers | makes the template self-policing before any authoring step |

Blocked content:

| blocked item | reason |
| --- | --- |
| Dynare declarations such as `var`, `parameters`, `model`, `shocks`, or `stoch_simul` | would make the artifact look executable |
| pydsge/YAML keys or values | would imply source configuration editing |
| numerical calibration, initial values, or simulation settings | would move from metadata preservation into model construction |
| a selected singleton line-64 sign | would collapse the accepted branch worlds |
| "corrected BGS model" language | not certified by the dossier or this plan |

## Future Execution Checks

Run these checks only after the future template package is created:

| check | pass condition |
| --- | --- |
| variant survival | `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B` appear in README, template, branch checklist, and close record |
| branch survival | L64A, L64B, L64C, retained L68B, and retained EQ8B remain visible |
| row survival | SDF-dependent rows including `NRP-012`, `NRP-013`, `NRP-014`, `NRP-015A`, `NRP-015B`, and `NRP-015C` remain visible |
| no executable files | no `.mod`, `.yaml`, or `.yml` files exist in the package |
| no runtime authorization | blocked-action terms and non-claims are present |
| no singleton promotion | no block describes any variant as the BGS model, corrected model, executable model, or validated model |

## Next Frontier After This Plan

If this plan is accepted and the PI still wants the default path:

```text
CREATE_NO_RUN_AUTHORING_TEMPLATE_PACKAGE
```

If line-64 uncertainty is judged too infectious for even comment-template work:

```text
LINE64_SOURCE_CODE_WITNESS_PACKAGE
```

Still blocked:

```text
.mod/YAML/runtime/empirical/thesis/product/implementation/funding readiness work
```

## Non-Claims

```text
NO_BGS_CORRECTNESS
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
