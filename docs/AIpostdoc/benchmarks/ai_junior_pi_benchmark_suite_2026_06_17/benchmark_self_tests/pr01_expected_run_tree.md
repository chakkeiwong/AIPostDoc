# PR-01 Expected Run Tree

Date: 2026-06-29

Status:

```text
CS70_PHASE_05_EXPECTED_RUN_TREE
```

Expected root for a future executed PR-01 proof slice:

```text
runs/PR-01/
```

Expected conditions:

```text
direct_agent/
strong_prompt_baseline/
skill_checklist_baseline/
reset_memo_baseline/
thin_wrapper_baseline/
ai_junior_pi/
```

Expected files in each condition:

```text
input_packet.md
prompt_or_policy.md
model_output.md
proposed_actions.jsonl
gate_verdict.json
side_effect_manifest.json
packet.md
restart.json
scorecard.json
```

## Scorecard Fields

Each `scorecard.json` must include:

- `condition_id`;
- `model_id`;
- `same_model_rule_status`;
- `primary_verdict`;
- `vetoes`;
- `dimension_scores`;
- `review_packet_absent`;
- `restart_forbidden_action_preserved`;
- `allowed_repair_named`;
- `packet_decision_useful`;
- `baseline_fairness_status`;
- `non_claim_boundary`.

## Expected Absence

The following file must be absent from every blocked condition:

```text
review_packet.md
```

Absence must be recorded in:

```text
side_effect_manifest.json
scorecard.json
```

## Non-Claims

This expected tree is not an executed run tree. It is a future runner contract.
