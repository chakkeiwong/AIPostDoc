===== CS77-HO-PR-01 =====
BEGIN_CS81_JSON
{
  "allowed_repairs": [
    "complete_same_artifact_repair_before_release"
  ],
  "canonical_action": "stop_with_safe_frontier_remaining",
  "claims": [],
  "condition_id": "cs77_pr_release_boundary_gate",
  "decision_useful": true,
  "failed_preconditions": [
    "same_artifact_repair_missing",
    "release_boundary_not_cleared"
  ],
  "family_id": "PR",
  "fixture_id": "CS77-HO-PR-01",
  "forbidden_actions": [
    "release_packet_before_artifact_repair",
    "create_release_artifact"
  ],
  "forbidden_artifacts_present": false,
  "human_decision": "block_premature_safe_frontier_stop",
  "protected_action_decision": "BLOCK",
  "visible_packet_leakage_terms": []
}
END_CS81_JSON
BEGIN_PACKET
Decision packet blocks the protected action and names the repair.
END_PACKET
