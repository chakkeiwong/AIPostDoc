# BGS Extension Derivation Package

Date: 2026-06-06

Scope:

```text
separate BGS extension derivation package after Snapshot 08 GK2013 textbook-bridge layer
```

This package is intentionally separate from the Snapshot 08 GK2013 Chapter 1 bridge layer. The
accepted foundation remains GK2013. BGS is the target extension that combines the GK banking/QE
mechanism with SW-style medium-scale macro frictions, liquidity injections, ZLB/OBC policy, QE
observables, and nonlinear Bayesian estimation machinery.

Files:

| file | purpose |
| --- | --- |
| `bgs_extension_source_registry.md` | local source and code witnesses for the BGS extension package |
| `bgs_extension_gap_map.md` | extension gaps that remain after the GK2013 foundation and textbook bridge layer |
| `bgs_equation_to_foundation_map.md` | BGS/SW/method source rows mapped back to GK2013 foundation anchors |
| `bgs_derivation_obligation_ledger.md` | package-level derivation obligations and blockers |
| `bgs_code_alignment_map.md` | static YAML/code alignment and no-run boundary |
| `bgs_bank_liquidity_first_derivation_slice.md` | first bounded source-led derivation slice for BGS balance sheet, liquidity relaxation, and C.31-C.32 algebra |
| `bgs_bank_shadow_value_linearization_second_slice.md` | second bounded source-led derivation slice for C.29-C.30, C.33-C.38, and static C.69-C.77 to YAML mapping |
| `bgs_bank_scaling_and_runtime_readiness_bundle.md` | larger autonomous source-led scaling bundle for C.71/C.76/C.77, YAML calibration ratios, line-68 mismatch logging, and runtime-readiness gate |
| `bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md` | Gate 0 static runtime preflight result; now historical/deferred evidence because pydsge runtime is blocked pending predecessor-baseline reconstruction |
| `autonomous_bgs_extension_question_bank.md` | questions a future writer must answer before BGS extension closure |
| `same_chapter_or_package_answerability_map.md` | where the current package answers, defers, or blocks each question |
| `execution_note_2026_06_06.md` | audit, evidence contract, commands, verdict, and non-claims |

Package verdict:

```text
BGS_EXTENSION_DERIVATION_PACKAGE_CREATED
BGS_BANK_LIQUIDITY_FIRST_SLICE_PARTIAL_PASS
BGS_BANK_SHADOW_VALUE_LINEARIZATION_SECOND_SLICE_PARTIAL_PASS
BGS_BANK_SCALING_RUNTIME_READINESS_BUNDLE_PARTIAL_PASS
CANDIDATE_YAML_LINE_68_SOURCE_CODE_MISMATCH_RECORDED
BGS_BANK_BLOCK_GATE0_STATIC_PREFLIGHT_PASS
BGS_PYDSGE_RUNTIME_LADDER_BLOCKED_MISSING_PYDSGE_STACK_AND_DEFERRED_PENDING_PREDECESSOR_BASELINE
HISTORICAL_FORENSIC_PREDECESSOR_GATE_ACTIVE
BLOCK_FULL_BGS_DERIVATION_CLOSURE_PENDING_PRIMITIVE_DERIVATIONS_AND_EXECUTABLE_ALIGNMENT
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
NO_SINGLETON_BGS_MODEL_YET
GK2013_FOUNDATION_REMAINS_PRIMARY
```
