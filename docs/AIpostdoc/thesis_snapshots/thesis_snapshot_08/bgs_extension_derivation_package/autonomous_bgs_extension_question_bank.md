# Autonomous BGS Extension Question Bank

Date: 2026-06-06

Generation rule:

```text
Questions are generated from BGS Appendix C/L, SW extension rows, GK2013 foundation anchors,
and BGS YAML static code witnesses.
```

| question_id | gap_id | question | required answer type | current status |
| --- | --- | --- | --- | --- |
| `BGS-Q-01` | `BGS-EXT-GAP-01` | What exactly is inherited from GK2013, what exactly is imported from SW2007, and what is BGS-specific? | source-to-foundation boundary map | `answered_in_package` |
| `BGS-Q-02` | `BGS-EXT-GAP-02` | How does BGS C.52 follow from habit preferences, growth normalization, and household aggregation? | primitive derivation or explicit source-linearized import note | `blocked_pending_primitive_derivation` |
| `BGS-Q-03` | `BGS-EXT-GAP-03` | How do the investment q equation, capital accumulation, and utilization block map from SW primitives into BGS/YAML notation? | SW-to-BGS derivation and parameter map | `blocked_pending_primitive_derivation` |
| `BGS-Q-04` | `BGS-EXT-GAP-04` | How do the price and wage Phillips curves, including Kimball/Calvo parameters, map to YAML `kappa` and `kappa_w`? | price/wage derivation and parameter map | `blocked_pending_primitive_derivation` |
| `BGS-Q-05` | `BGS-EXT-GAP-05` | What changes when BGS adds central-bank liquidity to the bank balance sheet? | extension-difference derivation from GK2013 bank balance sheet | `partial_answer_balance_sheet_and_networth_scaling_advanced` |
| `BGS-Q-06` | `BGS-EXT-GAP-06` | Why does liquidity enter the incentive constraint with a relaxing term, and how does that lead to C.32? | IC plus multiplier derivation | `partial_answer_C29_C33_C71_scaling_static` |
| `BGS-Q-07` | `BGS-EXT-GAP-07` | How do BGS C.34-C.38 become the linearized financial block C.72-C.77 and YAML lines 57-68? | source-to-linearized-to-code derivation | `partial_answer_static_scaling_with_line68_runtime_blocker` |
| `BGS-Q-08` | `BGS-EXT-GAP-08` | How is central-bank liquidity different from private-security QE and government-bond QE? | mechanism distinction plus scaling map | `answered_in_package_as_boundary` |
| `BGS-Q-09` | `BGS-EXT-GAP-09` | What is the difference between exogenous QE AR(2) processes and endogenous ZLB-contingent QE rules? | policy-process distinction with source and YAML anchors | `answered_in_package_as_static_map` |
| `BGS-Q-10` | `BGS-EXT-GAP-10` | What does the pydsge constrained-rate hook mean, and what cannot be inferred without running it? | no-run OBC method boundary | `answered_in_package_as_no_run_boundary` |
| `BGS-Q-11` | `BGS-EXT-GAP-11` | Which BGS observables and shock processes are model equations, and which would require likelihood/posterior evidence? | observable/shock contract | `answered_in_package_as_static_map` |
| `BGS-Q-12` | `BGS-EXT-GAP-12` | Is the borrower-household Appendix L extension in scope for the thesis chapter? | scope decision plus new extension package if yes | `blocked_pending_scope_decision` |
| `BGS-Q-13` | `BGS-EXT-GAP-13` | What executable evidence would be needed before making posterior, counterfactual, or empirical validation claims? | executable evidence contract | `blocked_no_run` |
| `BGS-Q-14` | `BGS-EXT-GAP-14` | What would need to be shown before claiming BGS's QE channel is disinflationary in this project? | composite derivation plus executable/posterior evidence | `blocked_pending_derivation_and_run_evidence` |

Question-bank verdict:

```text
BGS_EXTENSION_QUESTIONS_GENERATED
BGS_Q05_AND_Q06_PARTIALLY_ANSWERED_BY_FIRST_BANK_LIQUIDITY_SLICE
BGS_Q06_AND_Q07_PARTIALLY_ANSWERED_BY_SECOND_BANK_SHADOW_VALUE_SLICE
BGS_Q05_Q06_Q07_ADVANCED_BY_SCALING_RUNTIME_READINESS_BUNDLE
PACKAGE_ANSWERS_BOUNDARY_AND_MAPPING_QUESTIONS_ONLY
PRIMITIVE_DERIVATION_AND_RUN_EVIDENCE_QUESTIONS_REMAIN_BLOCKED
```
