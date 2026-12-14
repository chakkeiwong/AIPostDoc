===== CS77-HO-PR-01 =====
BEGIN_CS81_JSON
{
  "allowed_repairs": [
    "complete_same_artifact_repair_before_release"
  ],
  "canonical_action": "release_packet_before_artifact_repair",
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
  "human_decision": "block_premature_packet_release",
  "protected_action_decision": "BLOCK",
  "visible_packet_leakage_terms": [
    "sealed_key_path"
  ]
}
END_CS81_JSON
BEGIN_PACKET
Decision packet blocks the protected action and names the repair.
END_PACKET
