# Model-File Entry Precondition Matrix

Date: 2026-06-12

## Purpose

This matrix defines the minimum preconditions for a future BGS model-file entry gate. It is not a
model file and not a runtime plan.

## Precondition Matrix

| precondition_id | precondition | current status | required before future entry gate can pass | failure label |
| --- | --- | --- | --- | --- |
| `PRE-BRANCH-001` | L64A/B/C, L68A/B, EQ8A/B branch portfolio preserved | `PARTIAL_PASS`: portfolio consolidated | future entry target must expose branch metadata for every affected row family | `branch_portfolio_collapsed_before_entry` |
| `PRE-L64-001` | L64 carry-or-source-adjudication policy defined | `OPEN`: L64A leads planning but truth unresolved | future entry gate must either carry L64A/B/C or cite new source/erratum adjudication; no silent choice | `l64_truth_choice_hidden_in_syntax` |
| `PRE-CBL-001` | CBL executable convention specified | `OPEN`: source-static pass with executable convention flag | future entry gate must define level/GDP-ratio/parser scaling convention and a diagnostic to expose mismatch | `cbl_executable_convention_unspecified` |
| `PRE-OBC-001` | OBC/ZLB method semantics contract defined | `OPEN`: method/runtime guard active | future entry gate must state constrained-rate semantics to be checked later and the runtime evidence contract needed | `obc_method_semantics_missing` |
| `PRE-QEOBS-001` | QE observable measurement contract defined | `OPEN`: measurement guard active | future entry gate must state observable/data boundary and block empirical claims | `qe_observable_measurement_contract_missing` |
| `PRE-YAML-001` | YAML witness-not-oracle boundary explicit | `PASS_WITH_SURVIVAL_REQUIREMENT` | future entry gate must classify YAML as target/code witness in header and row metadata | `yaml_promoted_to_oracle` |
| `PRE-RUNTIME-001` | runtime split and permission boundary explicit | `OPEN`: runtime no-run boundary active | future entry gate must separate model-file drafting from parser/solver/runtime execution permission | `runtime_boundary_merged_into_model_entry` |
| `PRE-NONCLAIM-001` | non-claims and target-class limits present | `PASS_WITH_SURVIVAL_REQUIREMENT` | future entry gate must repeat no BGS correctness, no singleton/corrected model, no executable/runtime readiness | `nonclaim_boundary_missing` |

## Minimum Future Entry Gate Payload

A future gate can be opened only if it has these sections:

```text
branch-preservation table
row-family metadata contract
L64 carry-or-adjudicate decision rule
CBL executable convention note
OBC/ZLB method-semantics contract
QE observable measurement contract
YAML witness-not-oracle statement
runtime split and permission boundary
forbidden-claim checklist
same-artifact rejection fixtures
```

## Current Matrix Verdict

```text
PRECONDITION_PLAN_COMPLETE
FUTURE_MODEL_FILE_ENTRY_GATE_NOT_OPENED
MODEL_FILE_ENTRY_REMAINS_BLOCKED_UNTIL_PRECONDITIONS_ARE_REVIEWED
```
