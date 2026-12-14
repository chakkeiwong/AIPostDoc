from __future__ import annotations

import json
from pathlib import Path


def _write_control_file(repo_root: Path, relative_path: str, text: str = "# plan\n") -> Path:
    path = repo_root / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_validated_control_file_accepts_regular_file_beneath_plans(tmp_path: Path) -> None:
    from aipostdoc.mission_control import _validated_control_file

    _write_control_file(tmp_path, "docs/plans/recovery/phase.md")
    errors: list[str] = []

    result = _validated_control_file(
        "docs/plans/recovery/phase.md",
        suffix=".md",
        label="active_plan",
        errors=errors,
        repo_root=tmp_path,
    )

    assert result is not None
    assert result[0] == "docs/plans/recovery/phase.md"
    assert errors == []


def test_validated_control_file_rejects_absolute_traversal_outside_and_directory(tmp_path: Path) -> None:
    from aipostdoc.mission_control import _validated_control_file

    (tmp_path / "docs/plans/directory.md").mkdir(parents=True)
    cases = [
        (str(tmp_path / "docs/plans/phase.md"), "active_plan_absolute"),
        ("docs/plans/../phase.md", "active_plan_traversal"),
        ("docs/other/phase.md", "active_plan_bad_path"),
        ("docs/plans/directory.md", "active_plan_not_regular_file"),
    ]

    for raw_path, expected_error in cases:
        errors: list[str] = []
        result = _validated_control_file(
            raw_path,
            suffix=".md",
            label="active_plan",
            errors=errors,
            repo_root=tmp_path,
        )
        assert result is None
        assert expected_error in errors


def test_validated_control_file_rejects_final_and_intermediate_symlinks(tmp_path: Path) -> None:
    from aipostdoc.mission_control import _validated_control_file

    real_dir = tmp_path / "docs/plans/real"
    real_dir.mkdir(parents=True)
    real_file = real_dir / "phase.md"
    real_file.write_text("# plan\n", encoding="utf-8")
    final_link = real_dir / "linked.md"
    final_link.symlink_to(real_file)
    intermediate_link = tmp_path / "docs/plans/linked_dir"
    intermediate_link.symlink_to(real_dir, target_is_directory=True)

    for raw_path in ("docs/plans/real/linked.md", "docs/plans/linked_dir/phase.md"):
        errors: list[str] = []
        result = _validated_control_file(
            raw_path,
            suffix=".md",
            label="active_plan",
            errors=errors,
            repo_root=tmp_path,
        )
        assert result is None
        assert errors == ["active_plan_symlink_component"]


def test_frontier_binding_requires_exact_state_and_milestone_equality() -> None:
    from aipostdoc.mission_control import _validate_frontier_binding

    binding = {
        "schema_version": "ai_junior_pi_active_plan_binding.v1",
        "program_id": "program",
        "active_plan_file": "docs/plans/program/phase.md",
        "active_phase": "phase",
        "active_stage_id": "stage",
        "next_milestone_id": "milestone",
        "frontier_id": "frontier",
    }
    state = {
        "active_program_id": "program",
        "active_plan_file": "docs/plans/program/phase.md",
        "active_phase": "phase",
        "next_frontier": {"program_id": "program", "frontier_id": "frontier"},
    }
    milestones = {"summary": {"active_stage_id": "stage", "next_milestone_id": "milestone"}}
    errors: list[str] = []

    _validate_frontier_binding(state, binding, milestones, errors)
    assert errors == []

    state["active_phase"] = "stale_phase"
    milestones["summary"]["next_milestone_id"] = "stale_milestone"
    _validate_frontier_binding(state, binding, milestones, errors)
    assert "active_plan_binding_mismatch_active_phase" in errors
    assert "active_plan_binding_mismatch_next_milestone_id" in errors


def test_live_milestone_snapshot_reports_literal_statuses_only() -> None:
    from aipostdoc.mission_control import validate_mission_control_milestones

    result = validate_mission_control_milestones()

    assert result["accepted"] is True
    assert "accomplished_stage_ids" not in result
    assert "accomplished_roadmap_ids" not in result
    assert "stage_accomplished_count" not in result["summary"]
    assert "roadmap_accomplished_count" not in result["summary"]
    assert result["summary"]["status_scope"] == "literal_registry_status_only_not_accomplishment_verification"
    assert "phase_02_protected_action_gate" in result["stage_status_ids"]["accepted_with_boundary"]
    assert (
        "recovery_phase_05b_public_seed_controller_harness_feasibility"
        in result["stage_status_ids"]["blocked"]
    )
    assert (
        "mc_milestone_2026_07_13_phase_05b_public_seed_controller_harness_feasibility"
        in result["roadmap_status_ids"]["blocked"]
    )
    assert (
        "recovery_phase_05zc_fixed_interface_new_br_task_feasibility"
        in result["stage_status_ids"]["complete_with_limits"]
    )
    assert (
        "mc_milestone_2026_07_13_phase_05zc_fixed_interface_new_br_task_feasibility"
        in result["roadmap_status_ids"]["complete_with_limits"]
    )
    assert result["active_stage"]["status"] == "complete_with_limits"
    assert result["next_milestone"]["status"] == "complete_with_limits"
    assert result["summary"]["stage_status_counts"]["in_progress"] == 0
    assert result["summary"]["roadmap_status_counts"]["in_progress"] == 0


def test_live_mission_control_separates_active_capability_from_retired_engineering() -> None:
    from aipostdoc.mission_control import read_mission_control_snapshot

    result = read_mission_control_snapshot()

    assert result["accepted"] is True
    assert result["state"]["status"] == "active"
    assert result["state"]["blocked_reason"] is None
    assert result["milestone_summary"]["registry_status"] == "complete_with_limits"
    assert result["milestone_summary"]["capability_program_status"] == "active"
    assert result["milestone_summary"]["capability_program_id"] == (
        "ai_junior_pi_research_autonomy_2026_07_22"
    )
    assert result["milestone_summary"]["capability_test_case"] == "industry_dsge"
    assert result["milestone_summary"]["active_capability_milestone_id"] == (
        "R1_HUMAN_READABLE_LITERATURE_SURVEY"
    )
    assert result["state"]["active_capability_milestone"]["milestone_id"] == (
        "R1_HUMAN_READABLE_LITERATURE_SURVEY"
    )
    assert result["active_capability_milestone"]["milestone_id"] == (
        "R1_HUMAN_READABLE_LITERATURE_SURVEY"
    )
    assert result["active_capability_program_id"] == (
        "ai_junior_pi_research_autonomy_2026_07_22"
    )
    assert result["active_capability_plan_file"].endswith(
        "industry_dsge_problem_understanding_and_literature_program_2026_07_15.md"
    )
    assert result["current_stage"]["status"] == "complete_with_limits"
    assert result["next_milestone"]["status"] == "complete_with_limits"
    assert result["stage_status_counts"]["in_progress"] == 0
    assert result["roadmap_status_counts"]["in_progress"] == 0
    assert result["next_frontier"]["frontier_id"] == (
        "single_user_scientific_utility_awaiting_research_goal"
    )
    assert result["next_frontier"]["frontier_id_role"] == (
        "legacy_engineering_binding_only"
    )
    assert result["next_frontier"]["capability_frontier_id"] == (
        "R1_human_readable_literature_survey"
    )


def test_milestone_validator_rejects_accepted_row_with_blockers(tmp_path: Path) -> None:
    from aipostdoc.mission_control import DEFAULT_MISSION_CONTROL_MILESTONES_PATH, validate_mission_control_milestones

    payload = json.loads(DEFAULT_MISSION_CONTROL_MILESTONES_PATH.read_text(encoding="utf-8"))
    accepted_index = next(index for index, row in enumerate(payload["stages"]) if row["status"] == "accepted")
    payload["stages"][accepted_index]["blockers"] = ["unresolved"]
    path = tmp_path / "milestones.json"
    path.write_text(json.dumps(payload), encoding="utf-8")

    result = validate_mission_control_milestones(path)

    assert result["accepted"] is False
    assert f"stage_accepted_with_blockers:{accepted_index}" in result["errors"]


def test_milestone_validator_supports_live_and_terminal_selected_rows(
    tmp_path: Path,
) -> None:
    from aipostdoc.mission_control import (
        DEFAULT_MISSION_CONTROL_MILESTONES_PATH,
        validate_mission_control_milestones,
    )

    payload = json.loads(DEFAULT_MISSION_CONTROL_MILESTONES_PATH.read_text(encoding="utf-8"))
    active_stage_id = payload["active_stage_id"]
    next_milestone_id = payload["next_milestone_id"]
    active_stage = next(row for row in payload["stages"] if row["stage_id"] == active_stage_id)
    next_milestone = next(
        row for row in payload["roadmap_milestones"] if row["milestone_id"] == next_milestone_id
    )
    assert payload["status"] == "complete_with_limits"
    assert active_stage["status"] == "complete_with_limits"
    assert next_milestone["status"] == "complete_with_limits"

    terminal_path = tmp_path / "terminal-milestones.json"
    terminal_path.write_text(json.dumps(payload), encoding="utf-8")
    assert validate_mission_control_milestones(terminal_path)["accepted"] is True

    payload["status"] = "active"
    active_stage["status"] = "in_progress"
    next_milestone["status"] = "in_progress"
    live_path = tmp_path / "live-milestones.json"
    live_path.write_text(json.dumps(payload), encoding="utf-8")
    assert validate_mission_control_milestones(live_path)["accepted"] is True

    active_stage["status"] = "accepted"
    next_milestone["status"] = "accepted"
    invalid_path = tmp_path / "invalid-milestones.json"
    invalid_path.write_text(json.dumps(payload), encoding="utf-8")

    result = validate_mission_control_milestones(invalid_path)

    assert result["accepted"] is False
    assert (
        f"milestones_selected_stage_status_mismatch:{active_stage_id}:"
        "expected=in_progress:actual=accepted"
    ) in result["errors"]
    assert (
        f"milestones_selected_milestone_status_mismatch:{next_milestone_id}:"
        "expected=in_progress:actual=accepted"
    ) in result["errors"]
    assert "milestones_in_progress_stage_count_mismatch:expected=1:actual=0" in result["errors"]
    assert "milestones_in_progress_roadmap_count_mismatch:expected=1:actual=0" in result["errors"]


def test_milestone_validator_rejects_duplicate_ids(tmp_path: Path) -> None:
    from aipostdoc.mission_control import (
        DEFAULT_MISSION_CONTROL_MILESTONES_PATH,
        validate_mission_control_milestones,
    )

    payload = json.loads(DEFAULT_MISSION_CONTROL_MILESTONES_PATH.read_text(encoding="utf-8"))
    duplicate_stage_id = payload["stages"][0]["stage_id"]
    duplicate_milestone_id = payload["roadmap_milestones"][0]["milestone_id"]
    payload["stages"][1]["stage_id"] = duplicate_stage_id
    payload["roadmap_milestones"][1]["milestone_id"] = duplicate_milestone_id
    path = tmp_path / "milestones.json"
    path.write_text(json.dumps(payload), encoding="utf-8")

    result = validate_mission_control_milestones(path)

    assert result["accepted"] is False
    assert f"milestones_duplicate_stage_id:{duplicate_stage_id}" in result["errors"]
    assert f"milestones_duplicate_roadmap_id:{duplicate_milestone_id}" in result["errors"]
