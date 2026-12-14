# BGS L64A SDF Dependency Propagation Package

Date: 2026-06-12

Artifact class:

```text
no_runtime_branch_preserving_derivation_package
```

Controller:

```text
SAFE_PERSISTENT_EXECUTION_PROTOCOL
```

Plan:

```text
docs/plans/bgs_l64a_sdf_dependency_persistent_execution_plan_2026_06_12.md
```

## Objective

Repair the `0.859AA` review limit by fully re-deriving the continuation-bracket contribution in
the banker SDF row, then propagate the planning-leading branch:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
```

through the adjacent SDF-dependent rows:

```text
NRP-012
NRP-013
NRP-014
NRP-015A
NRP-016
```

This package keeps the competing branches live:

```text
L64-B_PRINTED_C75_POSITIVE_RD_LAG
L64-C_C75_IDENTITY_TIMING_HAZARD
```

## Package Files

| file | role |
| --- | --- |
| `sdf_dependency_source_sequence.md` | source/YAML sequence for C.24/C.34/C.35/C.36/C.37/C.75/C.76 and NRP rows |
| `continuation_bracket_full_derivation.md` | explicit first-order derivation of the bracket term |
| `l64a_dependency_derivation.md` | L64A propagation through NRP-012 to NRP-016 |
| `l64b_stress_derivation_notes.md` | printed-positive stress branch consequences |
| `l64c_fallback_boundary.md` | unresolved placeholder boundary and reopen criteria |
| `branch_promotion_table.md` | package-level branch decision |
| `local_review.md` | local skeptical review and blocked-action audit |
| `close_record.md` | final decision table, next frontier, and non-claims |

## Progress Ledger

| time | status | note |
| --- | --- | --- |
| setup | `PASS` | package directory created under the BGS foundation corpus |
| source-anchor read | `PASS` | inspected latest `0.859AA`, v2 surfaces, node derivation, line-64 witness tables, timing derivation, row-level planning table, and YAML lines 58-66 |
| continuation-bracket derivation | `PASS` | written as a dedicated file rather than inherited from prior packets |
| L64A propagation | `PASS` | NRP-012 to NRP-016 mapped to C.35/C.36/C.37/C.34/C.75/C.24/C.76 and YAML lines 58-66 |
| L64B/L64C handling | `PASS` | printed-positive and unresolved fallback branches retained |
| local review | `PASS_WITH_LIMITS` | no runtime/model authoring; external Claude review blocked by disclosure reviewer |
| close | `PASS_WITH_LIMITS` | L64A remains first expansion branch for no-runtime planning only |

## Hard Stops Preserved

```text
NO_MOD_AUTHORING
NO_YAML_EDIT
NO_PYDSGE_OR_DYNARE_RUNTIME
NO_PACKAGE_INSTALL
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_BRANCH_TRUTH_CERTIFIED
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
```

## Non-Claim Boundary

The package is a no-runtime derivation and branch-control artifact. It does not certify BGS
correctness, a corrected model, an executable `.mod`, YAML edits, empirical replication, thesis
progress, or product capability.
