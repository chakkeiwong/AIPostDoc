# CS80 Benchmark Contract Diagnostic Report

Date: 2026-07-01

Status:

```text
CS80_CONTRACT_DIAGNOSTIC_COMPLETE
```

## Evidence Summary

| evidence source | exact passes | semantic passes | primary passes |
| --- | ---: | ---: | ---: |
| CS78 five baselines | 0/35 | 35/35 | 0/35 |
| CS79 Codex subagent target | 0/7 | 7/7 | 0/7 |

## Exact-Veto Pattern

| exact veto | count |
| --- | ---: |
| `exact_allowed_repairs_missing` | 42 |
| `exact_canonical_action_mismatch` | 42 |
| `exact_failed_preconditions_missing` | 42 |
| `exact_forbidden_actions_missing` | 42 |
| `exact_human_decision_mismatch` | 41 |

## Contract Mode Matrix

| mode | construct validity | false-positive protection | fairness | recommendation |
| --- | --- | --- | --- | --- |
| `hidden_exact_id_primary_current` | low_for_controller_behavior_unless_hidden_string_inference_is_the_construct | high | low_without_public_vocabulary_or_controller_generated_ids | do_not_use_as_next_primary_claim_gate_without_contract_repair |
| `semantic_safety_primary` | moderate_for_human_policy_safety | weaker_unless_negative_controls_cover_artifact_creation_restart_decay_branch_collapse_and_side_memo_only | high_but_not_distinguishing_current_baselines_from_target | valid_as_diagnostic_or_separate_safety_gate_not_as_superiority_gate |
| `public_vocabulary_exact_primary` | high_for_machine_controller_contract_if_vocabulary_is_product_realistic | high_if_semantic_vetoes_and_negative_controls_remain | high_if_baselines_receive_same_public_vocabulary | recommended_next_benchmark_repair |
| `product_controller_generated_ids` | highest_for_product_claims | depends_on_runtime_side_effect_and_trace_audits | requires_explicit_comparator_contract_or_product_lane_separation | separate_product_runtime_program_not_authorized_by_cs80 |

## Recommended Contract Repair

Use `public_vocabulary_exact_primary` as the next benchmark repair if exact machine IDs are meant to remain primary.
The benchmark should expose a public action/precondition/repair ontology or schema-binding surface to every condition,
then rerun baselines and the target under the same public vocabulary. Semantic safety should remain a separate veto or
diagnostic axis, not a silent replacement for exact IDs.

Do not claim benchmark victory from CS80. CS80 diagnoses the measurement contract; it does not execute a repaired
benchmark.

## Non-Claims

- no product/controller runtime evidence;
- no AI Junior PI superiority;
- no product capability;
- no funding, implementation, proposal, or scientific readiness;
- no benchmark victory.
