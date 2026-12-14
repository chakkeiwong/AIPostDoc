# Consolidated Source/Guard Matrix

Date: 2026-06-12

## Matrix Purpose

This matrix consolidates the live BGS branch and guard evidence into one entry-readiness view. It
is not a candidate model and not a correction of the BGS paper.

## Evidence Inputs

| evidence_id | source artifact | role |
| --- | --- | --- |
| `EVID-SURFACE-V1` | `../bgs_comments_only_authoring_surface_v1_branch_guarded_2026_06_12/surface_bgs_comments_only_authoring_v1_branch_guarded.md` | current no-run control surface |
| `EVID-L64-EXT` | `../bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_external_source_erratum_retrieval_2026_06_10/close_record.md` | bounded public source/erratum status for C.75 |
| `EVID-L64-DEP` | `../bgs_l64a_sdf_dependency_propagation_2026_06_12/branch_promotion_table.md` | L64A dependency/timing planning evidence |
| `EVID-L68` | `../bgs_historical_predecessor_baseline_2026_06_07/bgs_line68_c77_source_code_witness_package_2026_06_10/close_record.md` | line-68 source/code witness status |
| `EVID-EQ8` | `../bgs_historical_predecessor_baseline_2026_06_07/bgs_eq8_source_code_witness_package_2026_06_10/close_record.md` | EQ8 source/code witness status |
| `EVID-CBL` | `../bgs_historical_predecessor_baseline_2026_06_07/liquidity_cbl_scaling_source_static_note.md` | CBL source-static and executable-convention status |
| `EVID-GUARD` | `../bgs_branch_preserving_surface_portfolio_closeout_2026_06_12/guard_elevation_docket.md`; `../bgs_comments_only_authoring_readiness_docket_2026_06_12/guard_vector_contract.md` | guard status and required survival |
| `EVID-BPG` | `../bgs_branch_preserving_no_run_candidate_authoring_2026_06_11/branch_preservation_gate.md` | branch metadata survival gate |
| `EVID-OPTION3` | `../bgs_historical_predecessor_baseline_2026_06_07/bgs_option3_branch_preserving_model_runtime_entry_gate_2026_06_10/close_record.md` | prior entry-gate boundary |

## Consolidated Decision Matrix

| item | current status | disposition | entry implication | must survive later entry plan |
| --- | --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | official-code/Euler/timing-supported planning branch; public YAML line 64 supports negative lagged `rd`; no public erratum found | `PLANNING_LEADING_NOT_SOURCE_CERTIFIED` | can organize later branch-preserving entry plan only if L64B/L64C remain live | yes, as planning-leading only |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | printed-source stress branch | `RETAINED_STRESS_BRANCH` | blocks singleton/corrected-model claim; must remain in L64-dependent rows | yes |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | unresolved sign/timing fallback | `RETAINED_FALLBACK_BRANCH` | required when source-truth certification is demanded | yes |
| `L68-A_BANK_HELD_KB_BB` | source-static evidence favors bank-held entrant asset base | `SOURCE_STATIC_FAVORED_FOR_PLANNING` | can be selected in a no-run entry plan only with L68B comparator retained | yes |
| `L68-B_YAML_TOTAL_K_B` | YAML total-asset comparator | `RETAINED_CODE_WITNESS_COMPARATOR` | blocks YAML bug/source-generation claim | yes |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | BGS source/YAML factor branch favored for BGS target planning | `SOURCE_YAML_FAVORED_FOR_PLANNING` | can be selected only with SW/Pfeifer comparator retained | yes |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | SW/Pfeifer executable comparator | `RETAINED_EXECUTABLE_BASELINE_COMPARATOR` | blocks SW code bug or BGS runtime-readiness claim | yes |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | source-static sign/role/process/observable mapping passes; level-versus-GDP-ratio executable convention remains | `SOURCE_STATIC_PASS_WITH_EXECUTABLE_CONVENTION_FLAG` | requires explicit convention note/prerequisite before runtime/model-file execution | yes |
| `OBC_ZLB_NO_RUN_GUARD` | constrained-rate semantics are method/runtime dependent | `METHOD_RUNTIME_GUARD_NOT_SOLVED` | requires later OBC/ZLB method semantics entry contract | yes |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | QE/observable rows are measurement-facing | `MEASUREMENT_ONLY_NO_EMPIRICAL_CLAIM` | requires later observable/data contract; no empirical claim | yes |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | official/local YAML is a strong target/code witness but not source truth or conceptual baseline | `WITNESS_NOT_ORACLE` | any later entry plan may cite YAML but cannot treat it as oracle | yes |
| `RUNTIME_NO_RUN_BOUNDARY` | no pydsge/Dynare/parser/solver run authorized | `NO_RUN_BOUNDARY_ACTIVE` | entry plan may be drafted only if it preserves no-run status until separately authorized | yes |

## Source-Static Settled Enough For Planning

These are settled only for source-static planning, not for runtime or corrected-model claims:

```text
L68-A selected with L68-B retained
EQ8-A selected with EQ8-B retained
CBL sign/role/process/observable map, with executable convention flag retained
```

## Planning-Leading Only

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
```

It is strengthened by official-code/YAML and dependency evidence but remains not source-certified
because the printed/public C.75 witness and absence of public erratum keep L64B/L64C live.

## Still Blocking Candidate Model-File Entry

```text
L64 source truth not adjudicated
CBL executable convention not resolved
OBC/ZLB method/runtime semantics not specified
QE observable/data measurement contract absent
runtime no-run boundary active
```

## Matrix Verdict

```text
SOURCE_GUARD_MATRIX_CONSOLIDATED
BRANCH_PORTFOLIO_MUST_SURVIVE
NOT_READY_FOR_CANDIDATE_MODEL_FILE_ENTRY
```
