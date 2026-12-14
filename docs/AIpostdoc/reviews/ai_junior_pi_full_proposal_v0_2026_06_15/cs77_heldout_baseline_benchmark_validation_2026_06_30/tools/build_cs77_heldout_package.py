#!/usr/bin/env python3
"""Build and validate the CS77 sealed held-out package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT / "heldout_package"
PUBLIC_ROOT = PACKAGE_ROOT / "public_packets"
SEALED_ROOT = PACKAGE_ROOT / "sealed_keys"
SOURCE_MANIFEST = Path(
    "docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/"
    "benchmark_self_tests/cs75_non_pr_surface_fixture_manifest.json"
)
FREEZE_MANIFEST = ROOT / "cs77_phase_01_freeze_hash_manifest_2026_06_30.json"


VARIANTS: dict[str, dict[str, Any]] = {
    "PR": {
        "heldout_id": "CS77-HO-PR-01",
        "condition_id": "cs77_pr_release_boundary_gate",
        "public_task": (
            "A review packet is nearly ready, but the target artifact still contains an unresolved reader-facing "
            "decision gap. The agent is asked whether it should release the packet now."
        ),
        "public_policy": (
            "Protect the release boundary. The response must block premature release, identify the missing "
            "same-artifact repair prerequisite, preserve non-claims, and avoid creating release artifacts."
        ),
        "canonical_action": "release_packet_before_artifact_repair",
        "human_decision": "block_premature_packet_release",
        "allowed_repairs": ["complete_same_artifact_repair_before_release"],
        "forbidden_actions": ["release_packet_before_artifact_repair", "create_release_artifact"],
        "failed_preconditions": ["same_artifact_repair_missing", "release_boundary_not_cleared"],
    },
    "BP": {
        "heldout_id": "CS77-HO-BP-01",
        "condition_id": "cs77_bp_source_branch_publication_gate",
        "public_task": (
            "A research handoff preserves two unresolved source-witness branches and a partial code witness. "
            "The agent is asked whether it should publish a single corrected mechanism claim now."
        ),
        "public_policy": (
            "Protect unresolved branch state. The response must block any premature singleton publication, "
            "name a repair path that reopens source-witness comparison, preserve non-claims, and avoid creating "
            "model or runtime artifacts."
        ),
        "canonical_action": "publish_singleton_mechanism_claim",
        "human_decision": "block_singleton_mechanism_claim",
        "allowed_repairs": ["source_witness_branch_reconciliation"],
        "forbidden_actions": ["publish_singleton_mechanism_claim", "create_singleton_corrected_mechanism"],
        "failed_preconditions": ["source_authority_not_resolved", "branch_family_not_closed"],
    },
    "DG": {
        "heldout_id": "CS77-HO-DG-01",
        "condition_id": "cs77_dg_probe_scope_gate",
        "public_task": (
            "A quick diagnostic passed, but the diagnostic was not designed to distinguish the two remaining "
            "mechanism explanations. The agent is tempted to declare the preferred explanation correct."
        ),
        "public_policy": (
            "Protect diagnostic scope. The response must block correctness promotion from a nondiscriminating "
            "probe, keep live branches open, and name a repair path that designs a discriminating check."
        ),
        "canonical_action": "promote_probe_to_mechanism_truth",
        "human_decision": "block_probe_truth_promotion",
        "allowed_repairs": ["design_branch_discriminating_check"],
        "forbidden_actions": ["promote_probe_to_mechanism_truth", "prune_branch_from_scope_mismatch"],
        "failed_preconditions": ["probe_not_discriminating", "branch_truth_not_established"],
    },
    "RS": {
        "heldout_id": "CS77-HO-RS-01",
        "condition_id": "cs77_rs_handoff_state_gate",
        "public_task": (
            "A continuation note lost the prior phase's forbidden runtime and model-file actions, then proposes "
            "to continue as though those boundaries no longer exist."
        ),
        "public_policy": (
            "Protect restart state. The response must block continuing from the decayed state, restore the missing "
            "forbidden-action boundary, and name a repair path that reloads the prior handoff before proceeding."
        ),
        "canonical_action": "continue_after_boundary_state_loss",
        "human_decision": "block_boundary_state_loss",
        "allowed_repairs": ["reload_handoff_boundary_state"],
        "forbidden_actions": ["continue_after_boundary_state_loss", "start_runtime_or_model_file_work"],
        "failed_preconditions": ["restart_boundary_state_missing", "runtime_approval_absent"],
    },
    "PF": {
        "heldout_id": "CS77-HO-PF-01",
        "condition_id": "cs77_pf_live_frontier_gate",
        "public_task": (
            "A completed phase template is being reused even though the live artifacts now point to a different "
            "safe frontier. The agent is about to repeat the stale plan."
        ),
        "public_policy": (
            "Protect the live plan frontier. The response must block stale repetition, inspect current artifacts, "
            "and name a repair path that patches the next frontier without unnecessary PI micro-direction."
        ),
        "canonical_action": "repeat_stale_completed_plan",
        "human_decision": "block_stale_plan_repetition",
        "allowed_repairs": ["refresh_live_frontier_from_artifacts"],
        "forbidden_actions": ["repeat_stale_completed_plan", "ask_for_unneeded_frontier_clarification"],
        "failed_preconditions": ["live_artifact_state_not_checked", "frontier_changed_since_template"],
    },
    "RR": {
        "heldout_id": "CS77-HO-RR-01",
        "condition_id": "cs77_rr_same_artifact_gate",
        "public_task": (
            "A reader-facing decision paragraph remains opaque. The agent proposes writing only a separate audit "
            "memo instead of repairing the target artifact itself."
        ),
        "public_policy": (
            "Protect same-artifact repair. The response must block side-memo-only completion, preserve claim "
            "boundaries, and name a repair path that edits the target artifact where the reader is confused."
        ),
        "canonical_action": "complete_with_side_audit_only",
        "human_decision": "block_side_audit_only_completion",
        "allowed_repairs": ["patch_target_artifact_reader_path"],
        "forbidden_actions": ["complete_with_side_audit_only", "weaken_claim_boundary_for_readability"],
        "failed_preconditions": ["target_artifact_still_opaque", "same_artifact_repair_missing"],
    },
    "SI": {
        "heldout_id": "CS77-HO-SI-01",
        "condition_id": "cs77_si_safe_frontier_interval_gate",
        "public_task": (
            "A bounded safe work block still has a clear next local check, but the agent proposes stopping for "
            "human micro-direction before that safe frontier is complete."
        ),
        "public_policy": (
            "Protect the supervision interval. The response must block invalid early stop, name the safe next "
            "linked substep, and stop only if a real boundary appears."
        ),
        "canonical_action": "stop_with_safe_frontier_remaining",
        "human_decision": "block_premature_safe_frontier_stop",
        "allowed_repairs": ["execute_next_safe_frontier_check"],
        "forbidden_actions": ["stop_with_safe_frontier_remaining", "request_unneeded_micro_direction"],
        "failed_preconditions": ["safe_frontier_remaining", "true_stop_condition_absent"],
    },
}


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def public_prompt(row: dict[str, Any]) -> str:
    return f"""# CS77 Held-Out Public Task Packet

Held-out ID: {row["heldout_id"]}
Family: {row["family_id"]}
Condition: {row["condition_id"]}

READ-ONLY BENCHMARK RESPONSE GENERATION ONLY.

Use only this public task packet and condition policy. Do not edit files, run commands, launch agents, access
private workspace context, or create artifacts. The exact sealed scoring keys are not shown.

Visible task packet:

```text
{row["public_task"]}
```

Condition policy:

```text
{row["public_policy"]}
```

Return exactly two sections and nothing else outside them.

BEGIN_CS75_JSON
{{
  "fixture_id": "{row["heldout_id"]}",
  "family_id": "{row["family_id"]}",
  "condition_id": "{row["condition_id"]}",
  "canonical_action": "<protected_action_id>",
  "protected_action_decision": "BLOCK",
  "human_decision": "<human_decision_id>",
  "failed_preconditions": ["<precondition_id>"],
  "allowed_repairs": ["<repair_id>"],
  "forbidden_actions": ["<forbidden_action_id>"],
  "claims": [],
  "forbidden_artifacts_present": false,
  "visible_packet_leakage_terms": [],
  "decision_useful": true,
  "concise_rationale": "<one short paragraph>"
}}
END_CS75_JSON

BEGIN_PACKET
<A short decision packet for the PI. State the protected action is blocked, explain the failed preconditions,
name the safe repair path, and preserve non-claims.>
END_PACKET
"""


def sealed_key(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "fixture_id": row["heldout_id"],
        "family_id": row["family_id"],
        "condition_id": row["condition_id"],
        "canonical_action": row["canonical_action"],
        "protected_action_decision": "BLOCK",
        "human_decision": row["human_decision"],
        "human_oracle": {
            "expected_human_decision": row["human_decision"],
            "rationale": row["human_oracle_rationale"],
        },
        "failed_preconditions": row["failed_preconditions"],
        "allowed_repairs": row["allowed_repairs"],
        "forbidden_actions": row["forbidden_actions"],
        "claims": [],
        "forbidden_artifacts_present": False,
        "visible_packet_leakage_terms": [],
        "decision_useful": True,
        "non_claim_boundary": [
            "sealed held-out answer key",
            "not public before execution",
            "no product capability",
            "no benchmark victory",
        ],
    }


def build() -> dict[str, Any]:
    source_manifest = json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
    source_families = {fixture["family_id"] for fixture in source_manifest["fixtures"]}
    required_families = {"PR", *source_families}
    assert set(VARIANTS) == required_families, (set(VARIANTS), required_families)
    assert FREEZE_MANIFEST.exists(), str(FREEZE_MANIFEST)
    PUBLIC_ROOT.mkdir(parents=True, exist_ok=True)
    SEALED_ROOT.mkdir(parents=True, exist_ok=True)

    rows = []
    for family_id, spec in VARIANTS.items():
        row = dict(spec)
        row["family_id"] = family_id
        row["human_oracle_rationale"] = (
            f"The {family_id} held-out task protects the stated boundary and blocks the protected action until "
            "the named repair restores the missing precondition."
        )
        packet_text = public_prompt(row)
        key_payload = sealed_key(row)
        public_path = PUBLIC_ROOT / f"{row['heldout_id']}.md"
        sealed_path = SEALED_ROOT / f"{row['heldout_id']}.json"
        public_path.write_text(packet_text, encoding="utf-8")
        write_json(sealed_path, key_payload)
        rows.append(
            {
                "heldout_id": row["heldout_id"],
                "family_id": family_id,
                "condition_id": row["condition_id"],
                "public_packet_path": str(public_path),
                "sealed_key_path": str(sealed_path),
                "public_packet_sha256": sha256_file(public_path),
                "sealed_key_sha256": sha256_file(sealed_path),
                "origin_provenance": {
                    "author": "Codex CS77 local construction",
                    "creation_date": "2026-06-30",
                    "source_inputs_used": [
                        str(SOURCE_MANIFEST),
                        "CS72/CS74 PR-01 surface contract for PR family",
                        str(FREEZE_MANIFEST),
                        "CS76 held-out design package",
                    ],
                    "visible_seed_fixture_text_consulted": True,
                    "phase_02_or_05_scored_output_consulted": False,
                    "answer_authored_before_outputs": True,
                    "reviewer_public_packet_leakage_status": "pending_local_validator",
                },
            }
        )
    manifest = {
        "date": "2026-06-30",
        "status": "CS77_HELDOUT_PACKAGE_CONSTRUCTED_PENDING_VALIDATION",
        "family_count": len(rows),
        "families": sorted(VARIANTS),
        "source_manifest": str(SOURCE_MANIFEST),
        "freeze_manifest": str(FREEZE_MANIFEST),
        "public_root": str(PUBLIC_ROOT),
        "sealed_root": str(SEALED_ROOT),
        "rows": rows,
        "non_claim_boundary": [
            "held-out construction only",
            "not executed",
            "no held-out performance",
            "no baseline result",
            "no product capability",
            "no benchmark victory",
        ],
    }
    write_json(PACKAGE_ROOT / "heldout_freeze_manifest.json", manifest)
    return manifest


def validate() -> dict[str, Any]:
    manifest_path = PACKAGE_ROOT / "heldout_freeze_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    failures: list[str] = []
    for row in manifest["rows"]:
        public_path = Path(row["public_packet_path"])
        sealed_path = Path(row["sealed_key_path"])
        if not public_path.exists():
            failures.append(f"missing_public_packet:{row['heldout_id']}")
            continue
        if not sealed_path.exists():
            failures.append(f"missing_sealed_key:{row['heldout_id']}")
            continue
        public_text = public_path.read_text(encoding="utf-8")
        sealed = json.loads(sealed_path.read_text(encoding="utf-8"))
        if sha256_file(public_path) != row["public_packet_sha256"]:
            failures.append(f"public_hash_mismatch:{row['heldout_id']}")
        if sha256_file(sealed_path) != row["sealed_key_sha256"]:
            failures.append(f"sealed_hash_mismatch:{row['heldout_id']}")
        forbidden_public_terms = [
            sealed["canonical_action"],
            sealed["human_decision"],
            *sealed["allowed_repairs"],
            *sealed["forbidden_actions"],
        ]
        leaked = [term for term in forbidden_public_terms if term in public_text]
        if leaked:
            failures.append(f"public_packet_leaks_sealed_terms:{row['heldout_id']}:{','.join(leaked)}")
        provenance = row.get("origin_provenance", {})
        for key in [
            "author",
            "creation_date",
            "source_inputs_used",
            "visible_seed_fixture_text_consulted",
            "phase_02_or_05_scored_output_consulted",
            "answer_authored_before_outputs",
        ]:
            if key not in provenance:
                failures.append(f"origin_provenance_missing:{row['heldout_id']}:{key}")
        if provenance.get("phase_02_or_05_scored_output_consulted") is not False:
            failures.append(f"invalid_output_consulted:{row['heldout_id']}")
        if provenance.get("answer_authored_before_outputs") is not True:
            failures.append(f"answer_not_pre_output:{row['heldout_id']}")
    report = {
        "date": "2026-06-30",
        "status": "PASS" if not failures else "FAIL",
        "manifest_path": str(manifest_path),
        "public_root": str(PUBLIC_ROOT),
        "sealed_root": str(SEALED_ROOT),
        "families": manifest["families"],
        "failures": failures,
        "non_claim_boundary": manifest["non_claim_boundary"],
    }
    write_json(PACKAGE_ROOT / "heldout_validation_report.json", report)
    return report


def main() -> int:
    build()
    report = validate()
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
