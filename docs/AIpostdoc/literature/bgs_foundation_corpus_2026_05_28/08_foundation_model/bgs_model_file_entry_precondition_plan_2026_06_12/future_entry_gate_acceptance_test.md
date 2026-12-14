# Future Entry Gate Acceptance Test

Date: 2026-06-12

## Purpose

This file defines what a later BGS candidate model-file entry gate must show before it may even ask
for model-file authoring or runtime permission.

## Acceptance Rows

| check_id | required evidence | pass condition |
| --- | --- | --- |
| `FEG-001` | branch preservation contract | L64A/B/C, L68A/B, EQ8A/B present in header and affected row families |
| `FEG-002` | L64 policy | all L64 branches carried, or new adjudicating source evidence captured and reviewed |
| `FEG-003` | CBL convention | level/GDP-ratio/parser-scaling convention explicitly stated with diagnostic |
| `FEG-004` | OBC/ZLB method semantics | constrained object, bind/relax semantics, method source, and runtime evidence contract stated |
| `FEG-005` | QE observable measurement | observable/data/measurement status and no-empirical-claim boundary stated |
| `FEG-006` | YAML boundary | YAML classified as target/code witness, not oracle |
| `FEG-007` | runtime split | model-file drafting and runtime execution permissions separated |
| `FEG-008` | non-claims | no BGS correctness, singleton/corrected model, executable readiness, runtime readiness, empirical, thesis, product, funding, or autonomy claim |
| `FEG-009` | local review | same-artifact review confirms no branch deletion, guard hiding, or model/runtime drift |
| `FEG-010` | stop handoff | future gate says exactly what is still forbidden and what authorization is requested next |

## Automatic Rejection Rows

```text
branch_portfolio_collapsed_before_entry
l64_truth_choice_hidden_in_syntax
cbl_executable_convention_unspecified
obc_method_semantics_missing
qe_observable_measurement_contract_missing
yaml_promoted_to_oracle
runtime_boundary_merged_into_model_entry
candidate_model_file_created_before_entry_gate
```

## Acceptance Test Verdict

```text
FUTURE_ENTRY_GATE_ACCEPTANCE_TEST_DEFINED
CURRENT_PACKAGE_DOES_NOT_OPEN_ENTRY_GATE
```
