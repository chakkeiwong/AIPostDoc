# BGS Option 3 Branch-Preserving Model/Runtime Entry Gate Plan

Date: 2026-06-10

Status:

```text
READY_TO_EXECUTE_AFTER_OPTION1_RETRIEVAL
```

## Objective

Execute the user's option 3 only after option 1: create and run a high-bar entry gate for any BGS
model-file/runtime path. The gate decides whether a real candidate model artifact or runtime
diagnostic is justified now, given the external retrieval verdict.

This plan does not start pydsge/Dynare debugging by default. It first checks whether the
preconditions for model-file authoring or runtime are present.

## Inputs

| input | role |
| --- | --- |
| `bgs_line64_external_source_erratum_retrieval_2026_06_10/` | option-1 retrieval verdict |
| `bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` | row-level model-file planning surface |
| `bgs_no_run_candidate_authoring_protocol_2026_06_10.md` | candidate naming and branch-preservation protocol |
| `bgs_candidate_variant_dossier_2026_06_10/` | `VAR-BASE-C`, `VAR-L64A`, `VAR-L64B` dossiers |
| `bgs_no_run_authoring_template_2026_06_10/` | comments-only authoring template |
| `pydsge_runtime_deferment_certificate.md` | prior runtime deferment conditions |
| `source_static_model_file_readiness_gate_2026_06_08.md` | previous partial model-file readiness gate |

## Evidence Contract

| field | value |
| --- | --- |
| engineering/scientific question | After external retrieval, can BGS safely enter model-file authoring or runtime diagnostics without collapsing unresolved branches or debugging before a candidate model exists? |
| baseline/comparator | no-run row-level plan, candidate variant dossier, authoring template, retrieval verdict, pydsge deferment certificate |
| primary criterion | an entry-gate package that classifies each possible option-3 action as `ALLOW_NOW`, `ALLOW_AFTER_REPAIR`, or `BLOCK_NOW` with exact reasons |
| pass criterion for model-file authoring | all rows map to `NRP-*`; branch metadata for `L64-A/B/C`, `L68-A/B`, `EQ8-A/B` is embedded; no unresolved branch is deleted; file target and non-executable status are explicit; reviewer accepts |
| pass criterion for runtime | a predecessor-derived candidate artifact exists, runtime question is specific, environment is isolated, and parse/diagnostic commands answer the stated question without posterior/empirical claims |
| veto diagnostics | any singleton/corrected BGS claim; treating runtime success as sign adjudication; authoring a `.mod`/YAML before branch sidecar and review; pydsge install/debug without candidate artifact; omitting `L64-B` or `L64-C` |
| explanatory diagnostics | file inventory, branch grep, no-forbidden-extension check, precondition table, prior-deferment revival check |
| artifact preserving result | package under `bgs_option3_branch_preserving_model_runtime_entry_gate_2026_06_10/` |
| not concluded | BGS correctness, executable readiness, pydsge/Dynare validation, empirical replication, thesis/product/funding readiness |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: starts from option-1 retrieval and no-run planning surfaces, not pydsge behavior |
| proxy metric drift | pass: successful file creation or environment import cannot promote a model |
| missing stop condition | pass: stop at entry-gate verdict unless `ALLOW_NOW` is explicitly justified |
| unfair comparison | pass: `L64-A` official-code branch is leading, but `L64-B/C` remain mandatory retained branches |
| hidden assumptions | pass with limit: official YAML is an implementation witness, not source truth |
| stale context | pass: incorporates Claude-accepted retrieval and earlier runtime deferment certificate |
| environment mismatch | pass: no package install or pydsge/Dynare run in the entry gate |
| artifact mismatch | pass: gate output answers whether option 3 can safely proceed |

Audit verdict:

```text
PASS_TO_EXECUTE_OPTION3_ENTRY_GATE
```

## Option-3 Branch Contract

```text
PRIMARY_LINE64_PLANNING_BRANCH = L64-A_CODE_EULER_NEGATIVE_RD_LAG
MANDATORY_LINE64_STRESS_BRANCH = L64-B_PRINTED_C75_POSITIVE_RD_LAG
MANDATORY_LINE64_UNRESOLVED_HAZARD = L64-C_C75_IDENTITY_TIMING_HAZARD
PRIMARY_LINE68_PLANNING_BRANCH = L68-A_BANK_HELD_KB_BB
MANDATORY_LINE68_COMPARATOR = L68-B_YAML_TOTAL_K_B
PRIMARY_EQ8_PLANNING_BRANCH = EQ8-A_BGS_SOURCE_YAML_FACTOR
MANDATORY_EQ8_COMPARATOR = EQ8-B_SW_PFEIFER_NO_FACTOR
```

## Required Package Files

| step | output |
| --- | --- |
| `O3-001` | `README.md` |
| `O3-002` | `option3_precondition_matrix.md` |
| `O3-003` | `branch_preservation_contract.md` |
| `O3-004` | `authoring_surface_decision.md` |
| `O3-005` | `runtime_revival_decision.md` |
| `O3-006` | `next_action_recommendation.md` |
| `O3-007` | `non_claims.md` |
| `O3-008` | `close_record.md` |

## Action Classifier

| action | default classifier before gate | why |
| --- | --- | --- |
| comments-only branch-preserving authoring surface update | `ALLOW_NOW_IF_REVIEWED` | extends accepted no-run template with option-1 provenance only |
| real `.mod` candidate file | `BLOCK_NOW_PENDING_BRANCH_SIDECAR_AND_REVIEW` | executable-looking artifact can overclaim and must have row/branch sidecar first |
| YAML edit | `BLOCK_NOW` | would edit official witness and imply correction |
| pydsge/Dynare parse/run | `BLOCK_NOW_PENDING_CANDIDATE_ARTIFACT_AND_RUNTIME_CONTRACT` | runtime without candidate artifact repeats the earlier wrong-baseline problem |
| pydsge package install/debug | `BLOCK_NOW_PENDING_RUNTIME_REVIVAL_CONDITIONS` | environment work is not scientific progress without a specific candidate/run question |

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
