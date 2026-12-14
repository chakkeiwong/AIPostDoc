# Runbook

Date: 2026-06-12

Objective:

```text
BGS_CANDIDATE_MODEL_FILE_ENTRY_GATE
```

## Inputs

| input | role |
| --- | --- |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/future_entry_gate_acceptance_test.md` | governing `FEG-001` to `FEG-010` test |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/model_file_entry_precondition_matrix.md` | precondition matrix |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/branch_preservation_contract.md` | L64/L68/EQ8 branch survival contract |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/l64_carry_or_source_adjudication_policy.md` | L64 carry-or-adjudicate rule |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/cbl_executable_convention_precondition.md` | CBL convention requirement |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/obc_zlb_method_semantics_contract.md` | OBC/ZLB method boundary |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/qe_observable_measurement_contract.md` | QE observable measurement boundary |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/yaml_witness_boundary_contract.md` | YAML witness-not-oracle boundary |
| `../bgs_model_file_entry_precondition_plan_2026_06_12/runtime_entry_split_permission_boundary.md` | runtime split boundary |
| `../bgs_historical_predecessor_baseline_2026_06_07/liquidity_cbl_scaling_source_static_note.md` | CBL source-static convention evidence |

## Scope

This is a document-mode gate. It may decide whether the next BGS action can be a separate
branch-preserving candidate model-file authoring authorization request.

It cannot create a candidate file, choose a singleton BGS model, edit YAML, run pydsge, run Dynare,
or validate any runtime claim.

## Execution Steps

1. Apply `FEG-001` through `FEG-010`.
2. Write separate checks for branch preservation, L64, CBL, OBC/ZLB, QE observables, and YAML/runtime boundaries.
3. Write a verdict with exact next authorization request and forbidden actions.
4. Run local same-artifact review.
5. Stop at the handoff boundary.

## Stop Condition

The gate ends when `close_record.md` exists and the verdict is either:

```text
BGS_CANDIDATE_MODEL_FILE_ENTRY_GATE_PASSED_FOR_SEPARATE_AUTHORIZATION_REQUEST
```

or a fail-closed label from the future entry acceptance test.

Passing this gate still does not authorize model-file authoring or runtime.

