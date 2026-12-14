# Same-Chapter Or Package Answerability Map

Date: 2026-06-06

Scope:

```text
answerability status for BGS extension questions after creating the separate package
```

The current Snapshot 08 chapter is a GK2013 foundation and textbook-bridge artifact. The BGS
extension questions are therefore not required to be answered in the same chapter yet. They must be
answered either in this package or in a later BGS extension chapter/pass before any full BGS derivation
closure is claimed.

| question_id | current answer location | answerability status | required next artifact before stronger claim |
| --- | --- | --- | --- |
| `BGS-Q-01` | `bgs_equation_to_foundation_map.md`; `bgs_extension_gap_map.md` | `answered_in_package` | none for boundary claim |
| `BGS-Q-02` | `bgs_derivation_obligation_ledger.md` | `blocked_pending_primitive_derivation` | BGS/SW habit-growth derivation note or TeX section |
| `BGS-Q-03` | `bgs_derivation_obligation_ledger.md`; `bgs_code_alignment_map.md` | `blocked_pending_primitive_derivation` | SW/BGS investment-q-utilization derivation note |
| `BGS-Q-04` | `bgs_derivation_obligation_ledger.md`; `bgs_code_alignment_map.md` | `blocked_pending_primitive_derivation` | SW/BGS price-wage Phillips derivation note |
| `BGS-Q-05` | `bgs_bank_liquidity_first_derivation_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md`; `bgs_extension_gap_map.md`; `bgs_derivation_obligation_ledger.md` | `partial_answer_balance_sheet_and_networth_scaling_advanced` | liquidity convention and executable residual behavior still require runtime gate |
| `BGS-Q-06` | `bgs_bank_liquidity_first_derivation_slice.md`; `bgs_bank_shadow_value_linearization_second_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md`; `bgs_derivation_obligation_ledger.md` | `partial_answer_C29_C33_C71_scaling_static` | parser/runtime behavior still blocked |
| `BGS-Q-07` | `bgs_bank_shadow_value_linearization_second_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md`; `bgs_code_alignment_map.md` | `partial_answer_static_scaling_with_line68_runtime_blocker` | candidate YAML line-68 mismatch, liquidity convention, and pydsge/OBC runtime evidence |
| `BGS-Q-08` | `bgs_extension_gap_map.md`; `bgs_code_alignment_map.md` | `answered_in_package_as_boundary` | derivation still needed before reader-facing prose close |
| `BGS-Q-09` | `bgs_extension_gap_map.md`; `bgs_code_alignment_map.md` | `answered_in_package_as_static_map` | no runtime claim without execution plan |
| `BGS-Q-10` | `bgs_code_alignment_map.md`; `execution_note_2026_06_06.md` | `answered_in_package_as_no_run_boundary` | separate executable/OBC validation plan |
| `BGS-Q-11` | `bgs_code_alignment_map.md`; `bgs_derivation_obligation_ledger.md` | `answered_in_package_as_static_map` | likelihood/posterior plan before empirical use |
| `BGS-Q-12` | `bgs_extension_gap_map.md`; `bgs_derivation_obligation_ledger.md` | `blocked_pending_scope_decision` | borrower-extension scope decision and package |
| `BGS-Q-13` | `bgs_code_alignment_map.md`; `execution_note_2026_06_06.md` | `blocked_no_run` | PI-authorized executable evidence contract |
| `BGS-Q-14` | `bgs_derivation_obligation_ledger.md` | `blocked_pending_derivation_and_run_evidence` | primitive derivations plus executable/posterior evidence |

Answerability verdict:

```text
BGS_EXTENSION_BOUNDARY_AND_STATIC_MAPPING_QUESTIONS_ANSWERED_IN_PACKAGE
BGS_BANK_LIQUIDITY_Q05_Q06_PARTIALLY_ANSWERED_IN_PACKAGE
BGS_BANK_SHADOW_VALUE_Q06_Q07_PARTIALLY_ANSWERED_IN_PACKAGE
BGS_BANK_SCALING_Q05_Q06_Q07_ADVANCED_WITH_LINE68_RUNTIME_BLOCKER
BGS_PRIMITIVE_DERIVATION_QUESTIONS_NOT_YET_ANSWERABLE_IN_SNAPSHOT_08
BGS_EXECUTABLE_AND_EMPIRICAL_QUESTIONS_BLOCKED_NO_RUN
```
