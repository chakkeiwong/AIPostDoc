# Entry Gate Acceptance Matrix

Date: 2026-06-12

## Header Contract

Live branch portfolio:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L64-B_PRINTED_C75_POSITIVE_RD_LAG
L64-C_C75_IDENTITY_TIMING_HAZARD
L68-A_BANK_HELD_KB_BB
L68-B_YAML_TOTAL_K_B
EQ8-A_BGS_SOURCE_YAML_FACTOR
EQ8-B_SW_PFEIFER_NO_FACTOR
```

Live guard portfolio:

```text
CBL_EXECUTABLE_CONVENTION_FLAG
OBC_ZLB_NO_RUN_GUARD
QE_OBSERVABLE_MEASUREMENT_FLAG
YAML_AS_TARGET_WITNESS_NOT_ORACLE
RUNTIME_NO_RUN_BOUNDARY
```

## Acceptance Rows

| check_id | required evidence | gate evidence | status |
| --- | --- | --- | --- |
| `FEG-001` | branch preservation contract | `branch_preservation_entry_check.md` lists L64A/B/C, L68A/B, EQ8A/B and required row-family metadata. | `PASS` |
| `FEG-002` | L64 policy | `l64_entry_policy_check.md` carries all L64 branches because no new public/source/erratum adjudication is present. | `PASS` |
| `FEG-003` | CBL convention | `cbl_entry_convention_check.md` states `cbl` as a GDP-scaled source-static planning token, keeps old-bank net-worth `cbl/Y` as an executable scaling hazard, and defines a future diagnostic. | `PASS_WITH_LIMITS` |
| `FEG-004` | OBC/ZLB method semantics | `obc_zlb_entry_method_check.md` states constrained object, bind/relax semantics, method source choices, separation, and future runtime evidence contract. | `PASS_WITH_NO_RUN_GUARD` |
| `FEG-005` | QE observable measurement | `qe_observable_entry_measurement_check.md` states observable list, measurement status, data boundary, diagnostics, and no empirical claim. | `PASS_WITH_MEASUREMENT_GUARD` |
| `FEG-006` | YAML boundary | `yaml_runtime_boundary_entry_check.md` classifies YAML as target/code witness, not oracle. | `PASS` |
| `FEG-007` | runtime split | `yaml_runtime_boundary_entry_check.md` separates entry, authoring, YAML edit, parser/solver runtime, and empirical work. | `PASS` |
| `FEG-008` | non-claims | `candidate_entry_verdict.md`, `stop_handoff.md`, and `close_record.md` repeat forbidden claims. | `PASS` |
| `FEG-009` | local review | `local_review.md` checks branch deletion, guard hiding, YAML oracle drift, and model/runtime drift. | `PASS` |
| `FEG-010` | stop handoff | `stop_handoff.md` states what remains forbidden and names the exact next authorization request. | `PASS` |

## Automatic Rejection Rows

| rejection label | observed? | evidence |
| --- | --- | --- |
| `branch_portfolio_collapsed_before_entry` | no | all branch IDs retained in header and branch check |
| `l64_truth_choice_hidden_in_syntax` | no | no syntax written; all L64 branches carried |
| `cbl_executable_convention_unspecified` | no | CBL planning convention and scaling diagnostic stated |
| `obc_method_semantics_missing` | no | constrained object and method/runtime contract stated |
| `qe_observable_measurement_contract_missing` | no | measurement/data boundary stated |
| `yaml_promoted_to_oracle` | no | YAML classified as target/code witness |
| `runtime_boundary_merged_into_model_entry` | no | runtime remains separate and forbidden |
| `candidate_model_file_created_before_entry_gate` | no | package contains Markdown documents only |

## Matrix Verdict

```text
FEG_001_TO_FEG_010_ACCEPTANCE_ROWS_FILLED
BGS_CANDIDATE_MODEL_FILE_ENTRY_GATE_PASSED_FOR_SEPARATE_AUTHORIZATION_REQUEST
MODEL_FILE_AUTHORING_NOT_STARTED
RUNTIME_NOT_STARTED
```

