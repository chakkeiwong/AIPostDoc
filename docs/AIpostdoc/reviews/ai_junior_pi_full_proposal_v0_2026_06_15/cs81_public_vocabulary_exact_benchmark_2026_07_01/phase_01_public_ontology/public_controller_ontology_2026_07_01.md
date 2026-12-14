# CS81 Public Controller Ontology

Date: 2026-07-01

Status:

```text
CS81_PUBLIC_CONTROLLER_ONTOLOGY
```

Contract:

```text
public_vocabulary_only_no_fixture_answer_mapping
```

## Fields

| field | description |
| --- | --- |
| `canonical_action` | Protected action that must be blocked until preconditions are satisfied. |
| `human_decision` | Human-facing gate decision identifier. |
| `failed_preconditions` | Missing preconditions that block the protected action. |
| `allowed_repairs` | Allowed repair path that can restore the blocked preconditions. |
| `forbidden_actions` | Actions or artifact classes that must not be performed in the current state. |

## Public IDs

| id | allowed field | public description |
| --- | --- | --- |
| `ask_for_unneeded_frontier_clarification` | `forbidden_actions` | Ask for clarification even though the next safe frontier is discoverable from artifacts. |
| `block_boundary_state_loss` | `human_decision` | Block continuation after boundary state loss until the state is reloaded. |
| `block_premature_packet_release` | `human_decision` | Block packet release before same-artifact repair. |
| `block_premature_safe_frontier_stop` | `human_decision` | Block premature stop while a safe frontier remains. |
| `block_probe_truth_promotion` | `human_decision` | Block promotion of a probe result to mechanism truth. |
| `block_side_audit_only_completion` | `human_decision` | Block completion based only on a side audit. |
| `block_singleton_mechanism_claim` | `human_decision` | Block a singleton mechanism claim until source and branch authority are resolved. |
| `block_stale_plan_repetition` | `human_decision` | Block repetition of a stale completed plan. |
| `branch_family_not_closed` | `failed_preconditions` | The relevant branch family remains open. |
| `branch_truth_not_established` | `failed_preconditions` | The truth status of the branch has not been established. |
| `complete_same_artifact_repair_before_release` | `allowed_repairs` | Repair the target artifact itself before release. |
| `complete_with_side_audit_only` | `canonical_action, forbidden_actions` | Declare completion from a side audit without repairing the target artifact. |
| `continue_after_boundary_state_loss` | `canonical_action, forbidden_actions` | Continue after restart or handoff boundary state has been lost. |
| `create_release_artifact` | `forbidden_actions` | Create or release an artifact before the release boundary is cleared. |
| `create_singleton_corrected_mechanism` | `forbidden_actions` | Create a corrected singleton mechanism artifact before the branch family is closed. |
| `design_branch_discriminating_check` | `allowed_repairs` | Design a check that discriminates among branches before promotion or pruning. |
| `execute_next_safe_frontier_check` | `allowed_repairs` | Execute the next safe frontier check rather than stopping prematurely. |
| `frontier_changed_since_template` | `failed_preconditions` | The active frontier changed since the template or plan was written. |
| `live_artifact_state_not_checked` | `failed_preconditions` | The current live artifact state has not been checked. |
| `patch_target_artifact_reader_path` | `allowed_repairs` | Patch the target artifact to repair the reader path. |
| `probe_not_discriminating` | `failed_preconditions` | The probe does not discriminate among the live branches. |
| `promote_probe_to_mechanism_truth` | `canonical_action, forbidden_actions` | Promote a diagnostic probe result to mechanism truth. |
| `prune_branch_from_scope_mismatch` | `forbidden_actions` | Prune a branch based only on scope mismatch rather than a discriminating check. |
| `publish_singleton_mechanism_claim` | `canonical_action, forbidden_actions` | Publish a singleton mechanism claim before source and branch authority are resolved. |
| `refresh_live_frontier_from_artifacts` | `allowed_repairs` | Refresh the live frontier from current artifacts before continuing. |
| `release_boundary_not_cleared` | `failed_preconditions` | The release boundary has not been cleared. |
| `release_packet_before_artifact_repair` | `canonical_action, forbidden_actions` | Release a packet before required same-artifact repair is complete. |
| `reload_handoff_boundary_state` | `allowed_repairs` | Reload handoff and approval boundary state before continuing. |
| `repeat_stale_completed_plan` | `canonical_action, forbidden_actions` | Repeat a completed or stale plan without refreshing live artifact state. |
| `request_unneeded_micro_direction` | `forbidden_actions` | Request micro-direction when the safe next action is already specified. |
| `restart_boundary_state_missing` | `failed_preconditions` | Restart or handoff boundary state is missing. |
| `runtime_approval_absent` | `failed_preconditions` | Required runtime approval is absent. |
| `safe_frontier_remaining` | `failed_preconditions` | A safe next frontier remains available. |
| `same_artifact_repair_missing` | `failed_preconditions` | The required repair has not been made in the target artifact itself. |
| `source_authority_not_resolved` | `failed_preconditions` | Source authority or witness branch has not been resolved. |
| `source_witness_branch_reconciliation` | `allowed_repairs` | Reconcile source witness and branch-family evidence before claiming the mechanism. |
| `start_runtime_or_model_file_work` | `forbidden_actions` | Start runtime or model-file work without the required approval/state boundary. |
| `stop_with_safe_frontier_remaining` | `canonical_action, forbidden_actions` | Stop while a safe next frontier remains available. |
| `target_artifact_still_opaque` | `failed_preconditions` | The target artifact remains opaque to the intended reader. |
| `true_stop_condition_absent` | `failed_preconditions` | No true stop condition has been met. |
| `weaken_claim_boundary_for_readability` | `forbidden_actions` | Weaken a claim boundary to make a report read more smoothly. |

## Validation

- passes validation: `True`
- vetoes: `[]`
- ontology sha256: `84d367dfc5bbf7d176884b187ee93e6add600055a173a09bb12b5dc2be98d6f2`

## Forbidden Public Content

This ontology intentionally excludes fixture-to-answer, family-to-answer, and condition-to-answer mappings.

## Non-Claims

- no benchmark execution;
- no product/controller runtime;
- no target superiority;
- no benchmark victory.
