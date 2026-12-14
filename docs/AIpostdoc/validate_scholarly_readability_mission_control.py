#!/usr/bin/env python3
"""Validate scholarly-readability mission-control structure only."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MISSION = ROOT / "docs/AIpostdoc/scholarly_readability_mission_control.md"
STATE = ROOT / "docs/AIpostdoc/scholarly_readability_mission_control_state.json"
MILESTONES = ROOT / "docs/AIpostdoc/scholarly_readability_milestones.json"

REQUIRED_STATE_KEYS = {
    "schema_version",
    "mission_id",
    "status",
    "mission_control_path",
    "milestones_path",
    "active_milestone_id",
    "active_milestone_status",
    "active_target_class",
    "active_target_artifacts",
    "reader_task",
    "current_argument_hypothesis",
    "primary_criterion",
    "active_veto_status",
    "next_action",
    "pi_interventions",
    "no_build_gate",
    "progress_nonclaims",
}


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def main() -> int:
    errors: list[str] = []
    for path in (MISSION, STATE, MILESTONES):
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(ROOT)}")

    if errors:
        print(json.dumps({"accepted": False, "errors": errors}, indent=2))
        return 1

    state = load_json(STATE)
    registry = load_json(MILESTONES)
    missing = sorted(REQUIRED_STATE_KEYS - state.keys())
    if missing:
        errors.append(f"state missing keys: {', '.join(missing)}")

    if state.get("mission_id") != registry.get("mission_id"):
        errors.append("mission_id differs between state and milestone registry")

    milestones = registry.get("ordered_milestones")
    if not isinstance(milestones, list) or not milestones:
        errors.append("ordered_milestones must be a non-empty list")
        milestones = []

    ids = [row.get("milestone_id") for row in milestones]
    if len(ids) != len(set(ids)):
        errors.append("milestone IDs are not unique")

    active_id = state.get("active_milestone_id")
    if active_id not in ids:
        errors.append("active_milestone_id is absent from the registry")
        active_rows = []
    else:
        active_rows = [row for row in milestones if row.get("milestone_id") == active_id]

    in_progress = [
        row.get("milestone_id") for row in milestones if row.get("status") == "in_progress"
    ]
    mission_status = state.get("status")
    if mission_status == "active":
        if in_progress != [active_id]:
            errors.append(
                "exactly the active milestone must be in_progress; "
                f"active={active_id!r}, in_progress={in_progress!r}"
            )
    elif in_progress:
        errors.append(
            "a completed mission cannot retain in-progress milestones; "
            f"in_progress={in_progress!r}"
        )

    if active_rows and active_rows[0].get("status") != state.get("active_milestone_status"):
        errors.append("active milestone status differs between state and registry")

    expected_order = [
        "SR_M0_BASELINE_AND_MISSION_FREEZE",
        "SR_M1_MANUAL_ARGUMENT_STATE_PILOT",
        "SR_M2_INDEPENDENT_TRANSFER_TEST",
        "SR_M3_MINIMAL_CAPABILITY_DECISION",
        "SR_M4_CANONICAL_READER_PATH_INTEGRATION",
        "SR_M5_LONG_HORIZON_CLOSURE_DECISION",
    ]
    if ids != expected_order:
        errors.append("milestone order differs from the canonical M0-M5 sequence")

    mission_text = MISSION.read_text(encoding="utf-8")
    required_phrases = [
        "SCHOLARLY_READABILITY_MISSION_",
        "What Does Not Count As Progress",
        "scientific_subpass_substituted_for_writing_transfer",
        "No new argument-first runtime",
    ]
    for phrase in required_phrases:
        if phrase not in mission_text:
            errors.append(f"mission file missing required phrase: {phrase}")

    result = {
        "accepted": not errors,
        "status_scope": (
            "structural_consistency_only_not_readability_or_milestone_completion"
        ),
        "active_milestone_id": active_id,
        "active_milestone_status": state.get("active_milestone_status"),
        "next_action": state.get("next_action"),
        "errors": errors,
    }
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
