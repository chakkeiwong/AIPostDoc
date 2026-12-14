# BGS No-Run Candidate-Authoring Protocol Plan

Date: 2026-06-10

Status:

```text
EXECUTION_PLAN_CREATED_AND_ENTERED
```

## Objective

Continue after the accepted no-run row-level model-file plan by creating a no-run candidate-authoring
protocol. The protocol must define how future BGS candidate variants would be named, separated,
reviewed, and blocked from becoming fake singleton models.

## Evidence Contract

| field | value |
| --- | --- |
| question | Given the accepted no-run row-level plan, can we specify a disciplined candidate-authoring protocol without writing a `.mod`, editing YAML, or choosing a singleton BGS model? |
| baseline/comparator | `bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md`, `bgs_candidate_model_spine_v1_branch_preserving_2026_06_10.md`, `node_derivations_2026_06_09/`, tree disposition audit |
| primary criterion | one protocol package containing naming rules, variant matrix, branch quarantine rules, authoring gates, stop conditions, and a next-frontier selector |
| veto diagnostics | candidate variants collapse line 64; source-favored branches become corrected-model claims; runtime/YAML/model-file work is authorized; variants lack row coverage or branch ledger; review acceptance is treated as mathematical certification |
| explanatory diagnostics | local branch/non-claim grep checks, targeted workbench pytest, bounded Claude review |
| artifact preserving result | this plan, `bgs_no_run_candidate_authoring_protocol_2026_06_10.md`, `bgs_candidate_variant_matrix_2026_06_10.md`, `bgs_branch_quarantine_rules_2026_06_10.md`, close record, review records |
| not concluded | no singleton BGS model, no corrected BGS model, no executable `.mod`, no YAML edit, no pydsge/Dynare validation, no empirical replication, no thesis/final PDF claim |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: consumes accepted no-run row-level plan and per-node derivations |
| proxy metrics | pass: number of candidate names is not readiness; branch separation and quarantine are the criterion |
| missing stop condition | pass: stop at protocol package and review; no authoring/runtime |
| unfair comparison | pass: source-favored and comparator branches remain typed and separate |
| hidden assumptions | pass: line 64 remains unresolved; protocol must allow unresolved placeholder world |
| stale context | pass: follows the row-level plan's next frontier after Claude R2 acceptance |
| artifact mismatch | pass: protocol package only, not `.mod`, YAML, runtime, or PDF |

Audit verdict:

```text
PASS_TO_EXECUTE_NO_RUN_CANDIDATE_AUTHORING_PROTOCOL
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
