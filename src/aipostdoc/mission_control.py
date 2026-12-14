from __future__ import annotations

import json
import stat
from pathlib import Path
from typing import Any

from aipostdoc import REPO_ROOT


DEFAULT_MISSION_CONTROL_PATH = REPO_ROOT / "docs/AIpostdoc/mission_control.md"
DEFAULT_MISSION_CONTROL_STATE_PATH = REPO_ROOT / "docs/AIpostdoc/mission_control_state.json"
DEFAULT_MISSION_CONTROL_MILESTONES_PATH = REPO_ROOT / "docs/AIpostdoc/mission_control_milestones.json"

MISSION_CONTROL_VALIDATION_SCHEMA_VERSION = "ai_junior_pi_mission_control_validation.v1"
MISSION_CONTROL_STATE_SCHEMA_VERSION = "ai_junior_pi_mission_control_state.v1"
MISSION_CONTROL_MILESTONES_SCHEMA_VERSION = "ai_junior_pi_mission_control_milestones.v1"

REQUIRED_MISSION_MARKERS = (
    "AI_JUNIOR_PI_MISSION_CONTROL_ACTIVE",
    "## Canonical Anchors",
    "## Mission",
    "## Mission And Test Hierarchy",
    "## Capability Milestones",
    "## Operating Rule",
    "## Default Comparator",
    "## Vetoes",
    "## Stop Conditions",
    "## Non-Claims",
    "## Update Rule",
    "## Live State",
    "## Milestones",
    "## Validation",
)

REQUIRED_STATE_KEYS = (
    "schema_version",
    "status",
    "updated_at",
    "mission_control_path",
    "proposal_anchor",
    "active_goal",
    "active_capability_program_id",
    "active_capability_plan_file",
    "active_capability_milestone",
    "active_phase",
    "active_plan_file",
    "active_plan_binding_file",
    "active_program_id",
    "blocked_reason",
    "next_action",
    "must_read",
    "milestones_path",
    "non_claims",
    "completed_slices",
    "last_validation",
    "last_milestone_validation",
    "next_frontier",
)

ALLOWED_STATUS = {
    "awaiting_goal",
    "active",
    "blocked",
    "paused",
    "complete_with_limits",
}
ALLOWED_MILESTONE_STATUS = {"accepted", "accepted_with_boundary", "complete_with_limits", "in_progress", "blocked", "planned"}
ALLOWED_MILESTONE_REGISTRY_STATUS = {"active", "complete_with_limits"}
EXPECTED_MISSION_PATH = "docs/AIpostdoc/mission_control.md"
EXPECTED_STATE_PATH = "docs/AIpostdoc/mission_control_state.json"
EXPECTED_MILESTONES_PATH = "docs/AIpostdoc/mission_control_milestones.json"
EXPECTED_PROPOSAL_PATH = "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex"
EXPECTED_MUST_READ_BASE = {
    EXPECTED_MISSION_PATH,
    "docs/AIpostdoc/proposal/README.md",
    "docs/AIpostdoc/proposal/proposal_manifest.json",
    EXPECTED_PROPOSAL_PATH,
    EXPECTED_MILESTONES_PATH,
}
ACTIVE_PLAN_BINDING_SCHEMA_VERSION = "ai_junior_pi_active_plan_binding.v1"
ACTIVE_PLAN_BINDING_FIELDS = (
    "program_id",
    "active_plan_file",
    "active_phase",
    "active_stage_id",
    "next_milestone_id",
    "frontier_id",
)
EXPECTED_NON_CLAIMS = {
    "product_readiness",
    "funding_readiness",
    "scientific_correctness",
    "benchmark_victory",
    "safe_unsupervised_autonomy_beyond_local_evidence",
}
REQUIRED_STAGE_KEYS = (
    "stage_id",
    "kind",
    "title",
    "status",
    "proposal_mapping",
    "roadmap_mapping",
    "required_evidence",
    "accomplishment_criteria",
    "veto_checks",
    "blockers",
    "next_required_action",
    "non_claim_boundary",
)
REQUIRED_ROADMAP_KEYS = (
    "milestone_id",
    "kind",
    "title",
    "status",
    "proposal_mapping",
    "required_evidence",
    "accomplishment_criteria",
    "blockers",
    "non_claim_boundary",
)
REQUIRED_CAPABILITY_PROGRAM_KEYS = (
    "mission_id",
    "status",
    "active_milestone_id",
    "test_case",
    "milestones",
)
REQUIRED_CAPABILITY_MILESTONE_KEYS = (
    "milestone_id",
    "title",
    "status",
    "capability",
    "completion_criterion",
    "non_claim_boundary",
)
EXPECTED_CAPABILITY_MILESTONE_IDS = (
    "R0_BROAD_TOPIC_TO_RESEARCH_OBJECT",
    "R1_HUMAN_READABLE_LITERATURE_SURVEY",
    "R2_RESEARCH_QUESTION_AND_FOUNDATION",
    "R3_RESEARCH_EXECUTION",
    "R4_INTEGRATED_RESEARCH_REPORT",
    "R5_RESEARCH_AUTONOMY_VALIDATION",
)


def _read_text(path: Path, errors: list[str]) -> str:
    if not path.exists():
        errors.append(f"missing_file:{path}")
        return ""
    return path.read_text(encoding="utf-8")


def _read_json(path: Path, errors: list[str]) -> dict[str, Any]:
    if not path.exists():
        errors.append(f"missing_file:{path}")
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid_json:{path}:{exc.msg}")
        return {}


def _resolve_repo_path(raw_path: str | Path) -> Path:
    path = Path(raw_path)
    return path if path.is_absolute() else REPO_ROOT / path


def _validated_control_file(
    raw_path: Any,
    *,
    suffix: str,
    label: str,
    errors: list[str],
    repo_root: Path = REPO_ROOT,
) -> tuple[str, Path] | None:
    if not _is_non_empty_string(raw_path):
        errors.append(f"{label}_missing")
        return None
    lexical = Path(raw_path)
    if lexical.is_absolute():
        errors.append(f"{label}_absolute")
        return None
    if ".." in lexical.parts:
        errors.append(f"{label}_traversal")
        return None
    normalized = lexical.as_posix()
    if normalized != raw_path or lexical.suffix != suffix or lexical.parts[:2] != ("docs", "plans"):
        errors.append(f"{label}_bad_path")
        return None

    candidate = repo_root
    try:
        for component in lexical.parts:
            candidate = candidate / component
            mode = candidate.lstat().st_mode
            if stat.S_ISLNK(mode):
                errors.append(f"{label}_symlink_component")
                return None
    except OSError:
        errors.append(f"{label}_missing_file")
        return None

    plans_root = (repo_root / "docs/plans").resolve(strict=True)
    resolved = candidate.resolve(strict=True)
    if resolved.parent != plans_root and plans_root not in resolved.parents:
        errors.append(f"{label}_outside_plans")
        return None
    if not candidate.is_file():
        errors.append(f"{label}_not_regular_file")
        return None
    return normalized, candidate


def _validate_frontier_binding(
    state: dict[str, Any],
    binding: dict[str, Any],
    milestone_validation: dict[str, Any],
    errors: list[str],
) -> None:
    if binding.get("schema_version") != ACTIVE_PLAN_BINDING_SCHEMA_VERSION:
        errors.append("active_plan_binding_bad_schema_version")
    for field in ACTIVE_PLAN_BINDING_FIELDS:
        if not _is_non_empty_string(binding.get(field)):
            errors.append(f"active_plan_binding_missing_{field}")

    next_frontier = state.get("next_frontier") if isinstance(state.get("next_frontier"), dict) else {}
    comparisons = (
        ("program_id", state.get("active_program_id"), binding.get("program_id")),
        ("frontier_program_id", next_frontier.get("program_id"), binding.get("program_id")),
        ("active_plan_file", state.get("active_plan_file"), binding.get("active_plan_file")),
        ("active_phase", state.get("active_phase"), binding.get("active_phase")),
        ("frontier_id", next_frontier.get("frontier_id"), binding.get("frontier_id")),
        (
            "active_stage_id",
            milestone_validation.get("summary", {}).get("active_stage_id"),
            binding.get("active_stage_id"),
        ),
        (
            "next_milestone_id",
            milestone_validation.get("summary", {}).get("next_milestone_id"),
            binding.get("next_milestone_id"),
        ),
    )
    for label, actual, expected in comparisons:
        if actual != expected:
            errors.append(f"active_plan_binding_mismatch_{label}")


def _is_non_empty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _record_path_list_errors(
    record: dict[str, Any],
    *,
    record_label: str,
    index: int,
    key: str,
    errors: list[str],
) -> None:
    value = record.get(key)
    if not isinstance(value, list) or not value:
        errors.append(f"{record_label}_bad_{key}:{index}")
        return
    for item_index, item in enumerate(value):
        if not _is_non_empty_string(item):
            errors.append(f"{record_label}_bad_{key}_item:{index}:{item_index}")
            continue
        path = _resolve_repo_path(item)
        if not path.exists():
            errors.append(f"{record_label}_missing_{key}_path:{index}:{item}")


def _record_string_list_errors(
    record: dict[str, Any],
    *,
    record_label: str,
    index: int,
    key: str,
    errors: list[str],
) -> None:
    value = record.get(key)
    if not isinstance(value, list) or not value:
        errors.append(f"{record_label}_bad_{key}:{index}")
        return
    for item_index, item in enumerate(value):
        if not _is_non_empty_string(item):
            errors.append(f"{record_label}_bad_{key}_item:{index}:{item_index}")


def _milestone_entries(data: dict[str, Any], key: str) -> list[dict[str, Any]]:
    value = data.get(key)
    if not isinstance(value, list):
        return []
    return [row for row in value if isinstance(row, dict)]


def _milestone_status_counts(rows: list[dict[str, Any]]) -> dict[str, int]:
    counts = {status: 0 for status in ALLOWED_MILESTONE_STATUS}
    for row in rows:
        status = row.get("status")
        if status in counts:
            counts[status] += 1
    return counts


def _milestone_status_ids(rows: list[dict[str, Any]], id_key: str) -> dict[str, list[str]]:
    ids = {status: [] for status in ALLOWED_MILESTONE_STATUS}
    for row in rows:
        status = row.get("status")
        row_id = row.get(id_key)
        if status in ids and _is_non_empty_string(row_id):
            ids[status].append(row_id)
    return ids


def validate_mission_control_milestones(
    milestones_path: Path | str = DEFAULT_MISSION_CONTROL_MILESTONES_PATH,
) -> dict[str, Any]:
    milestones_path = Path(milestones_path)
    errors: list[str] = []
    warnings: list[str] = []

    data = _read_json(milestones_path, errors)
    if data:
        if data.get("schema_version") != MISSION_CONTROL_MILESTONES_SCHEMA_VERSION:
            errors.append("milestones_bad_schema_version")
        registry_status = data.get("status")
        if registry_status not in ALLOWED_MILESTONE_REGISTRY_STATUS:
            errors.append(f"milestones_bad_status:{data.get('status')}")
        if data.get("updated_at") is not None:
            updated_at = data.get("updated_at")
            if not _is_non_empty_string(updated_at):
                errors.append(f"milestones_bad_updated_at:{updated_at}")
            else:
                try:
                    __import__("datetime").date.fromisoformat(updated_at)
                except Exception:
                    errors.append(f"milestones_bad_updated_at:{updated_at}")

        for key, expected in (
            ("mission_control_path", EXPECTED_MISSION_PATH),
            ("proposal_anchor", EXPECTED_PROPOSAL_PATH),
            ("proposal_manifest", "docs/AIpostdoc/proposal/proposal_manifest.json"),
            ("roadmap_source", EXPECTED_PROPOSAL_PATH),
        ):
            if data.get(key) != expected:
                errors.append(f"milestones_bad_{key}")

        for key in ("mission_control_path", "proposal_anchor", "proposal_manifest", "roadmap_source"):
            raw_path = data.get(key)
            if _is_non_empty_string(raw_path) and not _resolve_repo_path(raw_path).exists():
                errors.append(f"milestones_missing_{key}_file")
        _validated_control_file(
            data.get("master_program"), suffix=".md", label="milestones_master_program", errors=errors
        )
        _validated_control_file(data.get("runbook"), suffix=".md", label="milestones_runbook", errors=errors)

        accomplishment_rule = data.get("accomplishment_rule")
        if not _is_non_empty_string(accomplishment_rule):
            errors.append("milestones_missing_accomplishment_rule")

        allowed_statuses = data.get("allowed_statuses")
        if not isinstance(allowed_statuses, list):
            errors.append("milestones_bad_allowed_statuses")
        else:
            missing = sorted(ALLOWED_MILESTONE_STATUS.difference(set(allowed_statuses)))
            if missing:
                errors.append("milestones_missing_allowed_statuses:" + ",".join(missing))

        non_claims = data.get("non_claims")
        if not isinstance(non_claims, list):
            errors.append("milestones_bad_non_claims")
        else:
            missing = sorted(EXPECTED_NON_CLAIMS.difference(set(non_claims)))
            if missing:
                errors.append("milestones_missing_non_claims:" + ",".join(missing))

        capability_program = data.get("capability_program")
        if not isinstance(capability_program, dict):
            errors.append("milestones_bad_capability_program")
        else:
            for key in REQUIRED_CAPABILITY_PROGRAM_KEYS:
                if key not in capability_program:
                    errors.append(f"milestones_capability_program_missing_{key}")
            if capability_program.get("status") not in {"active", "complete_with_limits"}:
                errors.append("milestones_bad_capability_program_status")
            capability_rows = capability_program.get("milestones")
            if not isinstance(capability_rows, list):
                errors.append("milestones_bad_capability_rows")
                capability_rows = []
            capability_ids: list[str] = []
            for index, row in enumerate(capability_rows):
                if not isinstance(row, dict):
                    errors.append(f"milestones_bad_capability_row:{index}")
                    continue
                for key in REQUIRED_CAPABILITY_MILESTONE_KEYS:
                    if not _is_non_empty_string(row.get(key)):
                        errors.append(f"milestones_capability_missing_{key}:{index}")
                if row.get("status") not in ALLOWED_MILESTONE_STATUS:
                    errors.append(f"milestones_bad_capability_status:{index}")
                if _is_non_empty_string(row.get("milestone_id")):
                    capability_ids.append(row["milestone_id"])
            if tuple(capability_ids) != EXPECTED_CAPABILITY_MILESTONE_IDS:
                errors.append("milestones_bad_capability_order")
            active_capability_id = capability_program.get("active_milestone_id")
            active_capability_rows = [
                row for row in capability_rows
                if isinstance(row, dict) and row.get("milestone_id") == active_capability_id
            ]
            if len(active_capability_rows) != 1:
                errors.append("milestones_unknown_active_capability_milestone")
            elif active_capability_rows[0].get("status") != "in_progress":
                errors.append("milestones_active_capability_not_in_progress")
            in_progress_capability_ids = [
                row.get("milestone_id") for row in capability_rows
                if isinstance(row, dict) and row.get("status") == "in_progress"
            ]
            if in_progress_capability_ids != [active_capability_id]:
                errors.append("milestones_capability_in_progress_mismatch")

        stages = data.get("stages")
        if not isinstance(stages, list):
            errors.append("milestones_bad_stages")
            stages = []
        elif not stages:
            errors.append("milestones_empty_stages")
        roadmap_milestones = data.get("roadmap_milestones")
        if not isinstance(roadmap_milestones, list):
            errors.append("milestones_bad_roadmap_milestones")
            roadmap_milestones = []
        elif not roadmap_milestones:
            errors.append("milestones_empty_roadmap_milestones")

        stage_rows: list[dict[str, Any]] = []
        stage_ids: set[str] = set()
        for index, row in enumerate(stages):
            if not isinstance(row, dict):
                errors.append(f"milestones_bad_stage_row:{index}")
                continue
            stage_rows.append(row)
            for key in REQUIRED_STAGE_KEYS:
                if key in {"required_evidence", "accomplishment_criteria", "veto_checks", "blockers"}:
                    value = row.get(key)
                    if not isinstance(value, list):
                        errors.append(f"stage_bad_{key}:{index}")
                    continue
                if not _is_non_empty_string(row.get(key)):
                    errors.append(f"stage_missing_{key}:{index}")
            status = row.get("status")
            if status not in ALLOWED_MILESTONE_STATUS:
                errors.append(f"milestones_bad_stage_status:{index}:{status}")
            stage_id = row.get("stage_id")
            if _is_non_empty_string(stage_id):
                if stage_id in stage_ids:
                    errors.append(f"milestones_duplicate_stage_id:{stage_id}")
                stage_ids.add(stage_id)
            _record_path_list_errors(row, record_label="stage", index=index, key="required_evidence", errors=errors)
            _record_string_list_errors(row, record_label="stage", index=index, key="accomplishment_criteria", errors=errors)
            _record_string_list_errors(row, record_label="stage", index=index, key="veto_checks", errors=errors)
            blockers = row.get("blockers")
            if not isinstance(blockers, list):
                errors.append(f"stage_bad_blockers:{index}")
            else:
                for blocker_index, blocker in enumerate(blockers):
                    if not _is_non_empty_string(blocker):
                        errors.append(f"stage_bad_blockers_item:{index}:{blocker_index}")
                if status == "accepted" and blockers:
                    errors.append(f"stage_accepted_with_blockers:{index}")

        roadmap_rows: list[dict[str, Any]] = []
        roadmap_ids: set[str] = set()
        for index, row in enumerate(roadmap_milestones):
            if not isinstance(row, dict):
                errors.append(f"milestones_bad_roadmap_row:{index}")
                continue
            roadmap_rows.append(row)
            for key in REQUIRED_ROADMAP_KEYS:
                if key in {"required_evidence", "accomplishment_criteria", "blockers"}:
                    value = row.get(key)
                    if not isinstance(value, list):
                        errors.append(f"roadmap_bad_{key}:{index}")
                    continue
                if not _is_non_empty_string(row.get(key)):
                    errors.append(f"roadmap_missing_{key}:{index}")
            status = row.get("status")
            if status not in ALLOWED_MILESTONE_STATUS:
                errors.append(f"milestones_bad_roadmap_status:{index}:{status}")
            milestone_id = row.get("milestone_id")
            if _is_non_empty_string(milestone_id):
                if milestone_id in roadmap_ids:
                    errors.append(f"milestones_duplicate_roadmap_id:{milestone_id}")
                roadmap_ids.add(milestone_id)
            _record_path_list_errors(row, record_label="roadmap", index=index, key="required_evidence", errors=errors)
            _record_string_list_errors(row, record_label="roadmap", index=index, key="accomplishment_criteria", errors=errors)
            blockers = row.get("blockers")
            if not isinstance(blockers, list):
                errors.append(f"roadmap_bad_blockers:{index}")
            else:
                for blocker_index, blocker in enumerate(blockers):
                    if not _is_non_empty_string(blocker):
                        errors.append(f"roadmap_bad_blockers_item:{index}:{blocker_index}")
                if status == "accepted" and blockers:
                    errors.append(f"roadmap_accepted_with_blockers:{index}")

        active_stage_id = data.get("active_stage_id")
        selected_stage_status = None
        if not _is_non_empty_string(active_stage_id):
            errors.append("milestones_missing_active_stage_id")
        elif active_stage_id not in stage_ids:
            errors.append(f"milestones_unknown_active_stage_id:{active_stage_id}")
        else:
            active_rows = [row for row in stage_rows if row.get("stage_id") == active_stage_id]
            if len(active_rows) == 1:
                selected_stage_status = active_rows[0].get("status")

        in_progress_stage_ids = [
            row.get("stage_id") for row in stage_rows if row.get("status") == "in_progress"
        ]
        expected_live_count = 1 if registry_status == "active" else 0
        expected_selected_status = (
            "in_progress" if registry_status == "active" else "complete_with_limits"
        )
        if selected_stage_status != expected_selected_status:
            errors.append(
                "milestones_selected_stage_status_mismatch:"
                f"{active_stage_id}:expected={expected_selected_status}:"
                f"actual={selected_stage_status}"
            )
        if len(in_progress_stage_ids) != expected_live_count:
            errors.append(
                "milestones_in_progress_stage_count_mismatch:"
                f"expected={expected_live_count}:actual={len(in_progress_stage_ids)}"
            )

        next_milestone_id = data.get("next_milestone_id")
        selected_milestone_status = None
        if not _is_non_empty_string(next_milestone_id):
            errors.append("milestones_missing_next_milestone_id")
        elif next_milestone_id not in roadmap_ids:
            errors.append(f"milestones_unknown_next_milestone_id:{next_milestone_id}")
        else:
            next_rows = [
                row for row in roadmap_rows if row.get("milestone_id") == next_milestone_id
            ]
            if len(next_rows) == 1:
                selected_milestone_status = next_rows[0].get("status")

        in_progress_roadmap_ids = [
            row.get("milestone_id")
            for row in roadmap_rows
            if row.get("status") == "in_progress"
        ]
        if selected_milestone_status != expected_selected_status:
            errors.append(
                "milestones_selected_milestone_status_mismatch:"
                f"{next_milestone_id}:expected={expected_selected_status}:"
                f"actual={selected_milestone_status}"
            )
        if len(in_progress_roadmap_ids) != expected_live_count:
            errors.append(
                "milestones_in_progress_roadmap_count_mismatch:"
                f"expected={expected_live_count}:actual={len(in_progress_roadmap_ids)}"
            )

    status = "accepted" if not errors else "blocked"
    stage_rows = _milestone_entries(data, "stages")
    roadmap_rows = _milestone_entries(data, "roadmap_milestones")
    active_stage_id = data.get("active_stage_id")
    next_milestone_id = data.get("next_milestone_id")
    stage_by_id = {row.get("stage_id"): row for row in stage_rows if _is_non_empty_string(row.get("stage_id"))}
    roadmap_by_id = {
        row.get("milestone_id"): row for row in roadmap_rows if _is_non_empty_string(row.get("milestone_id"))
    }
    stage_status_ids = _milestone_status_ids(stage_rows, "stage_id")
    roadmap_status_ids = _milestone_status_ids(roadmap_rows, "milestone_id")
    stage_status_counts = _milestone_status_counts(stage_rows)
    roadmap_status_counts = _milestone_status_counts(roadmap_rows)
    active_stage = stage_by_id.get(active_stage_id) if _is_non_empty_string(active_stage_id) else {}
    next_milestone = roadmap_by_id.get(next_milestone_id) if _is_non_empty_string(next_milestone_id) else {}
    summary = {
        "registry_status": data.get("status"),
        "stage_total": len(stage_rows),
        "stage_status_counts": stage_status_counts,
        "roadmap_total": len(roadmap_rows),
        "roadmap_status_counts": roadmap_status_counts,
        "active_stage_id": active_stage_id,
        "next_milestone_id": next_milestone_id,
        "status_scope": "literal_registry_status_only_not_accomplishment_verification",
        "capability_program_status": data.get("capability_program", {}).get("status"),
        "capability_program_id": data.get("capability_program", {}).get("mission_id"),
        "capability_test_case": data.get("capability_program", {}).get("test_case"),
        "active_capability_milestone_id": data.get("capability_program", {}).get("active_milestone_id"),
    }
    return {
        "schema_version": MISSION_CONTROL_MILESTONES_SCHEMA_VERSION,
        "status": status,
        "accepted": status == "accepted",
        "errors": errors,
        "warnings": warnings,
        "milestones_file": str(milestones_path),
        "summary": summary,
        "stage_status_ids": stage_status_ids,
        "roadmap_status_ids": roadmap_status_ids,
        "active_stage": active_stage,
        "next_milestone": next_milestone,
        "capability_program": data.get("capability_program", {}),
        "stages": stage_rows,
        "roadmap_milestones": roadmap_rows,
        "non_claims": sorted(EXPECTED_NON_CLAIMS),
    }


def validate_mission_control(
    mission_path: Path | str = DEFAULT_MISSION_CONTROL_PATH,
    state_path: Path | str = DEFAULT_MISSION_CONTROL_STATE_PATH,
) -> dict[str, Any]:
    mission_path = Path(mission_path)
    state_path = Path(state_path)
    errors: list[str] = []
    warnings: list[str] = []

    mission = _read_text(mission_path, errors)
    for marker in REQUIRED_MISSION_MARKERS:
        if marker not in mission:
            errors.append(f"mission_missing_marker:{marker}")

    state = _read_json(state_path, errors)
    binding: dict[str, Any] = {}
    milestones_validation: dict[str, Any] = {}
    for key in REQUIRED_STATE_KEYS:
        if key not in state:
            errors.append(f"state_missing_key:{key}")

    if state:
        if state.get("schema_version") != MISSION_CONTROL_STATE_SCHEMA_VERSION:
            errors.append("state_bad_schema_version")

        status = state.get("status")
        if status not in ALLOWED_STATUS:
            errors.append(f"state_bad_status:{status}")

        updated_at = state.get("updated_at")
        if not isinstance(updated_at, str):
            errors.append(f"state_bad_updated_at:{updated_at}")
        else:
            try:
                __import__("datetime").date.fromisoformat(updated_at)
            except Exception:
                errors.append(f"state_bad_updated_at:{updated_at}")

        if state.get("mission_control_path") != EXPECTED_MISSION_PATH:
            errors.append("state_bad_mission_control_path")
        if state.get("proposal_anchor") != EXPECTED_PROPOSAL_PATH:
            errors.append("state_bad_proposal_anchor")
        active_plan_result = _validated_control_file(
            state.get("active_plan_file"), suffix=".md", label="state_active_plan", errors=errors
        )
        active_capability_plan_result = _validated_control_file(
            state.get("active_capability_plan_file"),
            suffix=".md",
            label="state_active_capability_plan",
            errors=errors,
        )
        binding_result = _validated_control_file(
            state.get("active_plan_binding_file"),
            suffix=".json",
            label="state_active_plan_binding",
            errors=errors,
        )
        if binding_result is not None:
            binding = _read_json(binding_result[1], errors)
        if state.get("next_action") in (None, ""):
            errors.append("state_missing_next_action")
        if state.get("milestones_path") != EXPECTED_MILESTONES_PATH:
            errors.append("state_bad_milestones_path")
        if state.get("milestones_path") and not _resolve_repo_path(state.get("milestones_path")).exists():
            errors.append("state_missing_milestones_file")

        active_goal = state.get("active_goal")
        active_capability_program_id = state.get("active_capability_program_id")
        active_capability = state.get("active_capability_milestone")
        active_phase = state.get("active_phase")
        blocked_reason = state.get("blocked_reason")
        if status in {"active", "blocked", "paused", "complete_with_limits"}:
            if not isinstance(active_goal, str) or not active_goal.strip():
                errors.append("state_missing_active_goal")
            if not isinstance(active_phase, str) or not active_phase.strip():
                errors.append("state_missing_active_phase")
        elif active_goal is not None and not isinstance(active_goal, str):
            errors.append("state_bad_active_goal_type")
        if active_phase is not None and not isinstance(active_phase, str):
            errors.append("state_bad_active_phase_type")
        if not _is_non_empty_string(active_capability_program_id):
            errors.append("state_missing_active_capability_program_id")
        if not isinstance(active_capability, dict):
            errors.append("state_bad_active_capability_milestone")
        else:
            for key in ("milestone_id", "status", "test_case", "primary_deliverable"):
                if not _is_non_empty_string(active_capability.get(key)):
                    errors.append(f"state_active_capability_missing_{key}")
        if status == "blocked":
            if not isinstance(blocked_reason, str) or not blocked_reason.strip():
                errors.append("state_missing_blocked_reason")
        elif blocked_reason is not None and not isinstance(blocked_reason, str):
            errors.append("state_bad_blocked_reason_type")

        must_read = state.get("must_read")
        if not isinstance(must_read, list):
            errors.append("state_bad_must_read")
        else:
            expected_must_read = set(EXPECTED_MUST_READ_BASE)
            if active_plan_result is not None:
                expected_must_read.add(active_plan_result[0])
            if active_capability_plan_result is not None:
                expected_must_read.add(active_capability_plan_result[0])
            if binding_result is not None:
                expected_must_read.add(binding_result[0])
            missing = sorted(expected_must_read.difference(set(must_read)))
            if missing:
                errors.append("state_missing_must_read:" + ",".join(missing))

        non_claims = state.get("non_claims")
        if not isinstance(non_claims, list):
            errors.append("state_bad_non_claims")
        else:
            missing = sorted(EXPECTED_NON_CLAIMS.difference(set(non_claims)))
            if missing:
                errors.append("state_missing_non_claims:" + ",".join(missing))

        completed_slices = state.get("completed_slices")
        if not isinstance(completed_slices, list):
            errors.append("state_bad_completed_slices")
        else:
            for index, row in enumerate(completed_slices):
                if not isinstance(row, dict):
                    errors.append(f"state_bad_completed_slice:{index}")
                    continue
                for key in ("slice_id", "status", "plan_file", "completed_at"):
                    if not isinstance(row.get(key), str) or not row.get(key, "").strip():
                        errors.append(f"state_completed_slice_missing_{key}:{index}")

        last_validation = state.get("last_validation")
        if not isinstance(last_validation, dict):
            errors.append("state_bad_last_validation")
        else:
            for key in ("checked_at", "command", "status"):
                if not isinstance(last_validation.get(key), str) or not last_validation.get(key, "").strip():
                    errors.append(f"state_last_validation_missing_{key}")

        last_milestone_validation = state.get("last_milestone_validation")
        if not isinstance(last_milestone_validation, dict):
            errors.append("state_bad_last_milestone_validation")
        else:
            for key in ("checked_at", "command", "status"):
                if not isinstance(last_milestone_validation.get(key), str) or not last_milestone_validation.get(key, "").strip():
                    errors.append(f"state_last_milestone_validation_missing_{key}")

        next_frontier = state.get("next_frontier")
        if not isinstance(next_frontier, dict):
            errors.append("state_bad_next_frontier")
        else:
            for key in ("frontier_id", "proposal_mapping", "safe_next_action", "non_claim_boundary"):
                if not isinstance(next_frontier.get(key), str) or not next_frontier.get(key, "").strip():
                    errors.append(f"state_next_frontier_missing_{key}")

        if status == "awaiting_goal" and state.get("active_goal") is not None:
            warnings.append("awaiting_goal_with_nonnull_active_goal")

        milestones_validation = validate_mission_control_milestones(
            milestones_path=state.get("milestones_path", DEFAULT_MISSION_CONTROL_MILESTONES_PATH)
        )
        if not milestones_validation["accepted"]:
            errors.append("state_bad_milestone_registry")
        registry_status = milestones_validation.get("summary", {}).get(
            "registry_status"
        )
        capability_status = milestones_validation.get("summary", {}).get(
            "capability_program_status"
        )
        if status == "active":
            if capability_status != "active":
                errors.append("state_active_capability_program_status_mismatch")
        elif status == "complete_with_limits":
            if registry_status != "complete_with_limits" or capability_status not in {
                "active", "complete_with_limits"
            }:
                errors.append("state_terminal_registry_status_mismatch")
        if active_capability_program_id != milestones_validation.get("summary", {}).get(
            "capability_program_id"
        ):
            errors.append("state_active_capability_program_id_mismatch")
        if isinstance(active_capability, dict):
            if active_capability.get("milestone_id") != milestones_validation.get("summary", {}).get(
                "active_capability_milestone_id"
            ):
                errors.append("state_active_capability_milestone_mismatch")
            if active_capability.get("status") != "in_progress":
                errors.append("state_active_capability_status_mismatch")
            if active_capability.get("test_case") != milestones_validation.get("summary", {}).get(
                "capability_test_case"
            ):
                errors.append("state_active_capability_test_case_mismatch")
        if binding:
            _validate_frontier_binding(state, binding, milestones_validation, errors)

    status = "accepted" if not errors else "blocked"
    return {
        "schema_version": MISSION_CONTROL_VALIDATION_SCHEMA_VERSION,
        "status": status,
        "accepted": status == "accepted",
        "errors": errors,
        "warnings": warnings,
        "mission_control": str(mission_path),
        "state_file": str(state_path),
        "non_claims": sorted(EXPECTED_NON_CLAIMS),
        "milestone_validation": milestones_validation if state else {},
    }


def read_mission_control_snapshot(
    mission_path: Path | str = DEFAULT_MISSION_CONTROL_PATH,
    state_path: Path | str = DEFAULT_MISSION_CONTROL_STATE_PATH,
) -> dict[str, Any]:
    mission_path = Path(mission_path)
    state_path = Path(state_path)
    validation = validate_mission_control(mission_path=mission_path, state_path=state_path)
    state = _read_json(state_path, [])
    mission_text = _read_text(mission_path, [])
    milestones_path = Path(state.get("milestones_path", DEFAULT_MISSION_CONTROL_MILESTONES_PATH))
    milestones = _read_json(milestones_path, [])
    milestone_validation = validate_mission_control_milestones(milestones_path=milestones_path)
    payload: dict[str, Any] = {
        "schema_version": "ai_junior_pi_mission_control_snapshot.v1",
        "command": "mission-control",
        "status": validation["status"],
        "accepted": validation["accepted"],
        "mission_control": str(mission_path),
        "state_file": str(state_path),
        "milestones_file": str(milestones_path),
        "validation": validation,
        "mission_markers": [marker for marker in REQUIRED_MISSION_MARKERS if marker in mission_text],
        "state": state,
        "milestones": milestones,
        "milestone_validation": milestone_validation,
        "active_goal": state.get("active_goal"),
        "active_capability_program_id": state.get("active_capability_program_id"),
        "active_capability_plan_file": state.get("active_capability_plan_file"),
        "active_capability_milestone": state.get("active_capability_milestone", {}),
        "active_phase": state.get("active_phase"),
        "active_plan_file": state.get("active_plan_file"),
        "active_plan_binding_file": state.get("active_plan_binding_file"),
        "active_program_id": state.get("active_program_id"),
        "blocked_reason": state.get("blocked_reason"),
        "next_action": state.get("next_action"),
        "must_read": state.get("must_read", []),
        "milestones_path": str(milestones_path),
        "non_claims": state.get("non_claims", []),
        "completed_slices": state.get("completed_slices", []),
        "last_validation": state.get("last_validation", {}),
        "last_milestone_validation": state.get("last_milestone_validation", {}),
        "next_frontier": state.get("next_frontier", {}),
        "milestone_summary": milestone_validation.get("summary", {}),
        "stage_status_ids": milestone_validation.get("stage_status_ids", {}),
        "roadmap_status_ids": milestone_validation.get("roadmap_status_ids", {}),
        "current_stage": milestone_validation.get("active_stage", {}),
        "next_milestone": milestone_validation.get("next_milestone", {}),
        "stage_status_counts": milestone_validation["summary"].get("stage_status_counts", {}),
        "roadmap_status_counts": milestone_validation["summary"].get("roadmap_status_counts", {}),
    }
    return payload


def read_mission_control_milestone_snapshot(
    mission_path: Path | str = DEFAULT_MISSION_CONTROL_PATH,
    state_path: Path | str = DEFAULT_MISSION_CONTROL_STATE_PATH,
    milestones_path: Path | str | None = None,
) -> dict[str, Any]:
    mission_path = Path(mission_path)
    state_path = Path(state_path)
    state = _read_json(state_path, [])
    resolved_milestones_path = Path(milestones_path) if milestones_path is not None else Path(
        state.get("milestones_path", DEFAULT_MISSION_CONTROL_MILESTONES_PATH)
    )
    mission_snapshot = read_mission_control_snapshot(mission_path=mission_path, state_path=state_path)
    milestone_validation = validate_mission_control_milestones(milestones_path=resolved_milestones_path)
    accepted = mission_snapshot["accepted"] and milestone_validation["accepted"]
    payload: dict[str, Any] = {
        "schema_version": "ai_junior_pi_mission_control_milestone_snapshot.v1",
        "command": "mission-control-milestones",
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "mission_control": str(mission_path),
        "state_file": str(state_path),
        "milestones_file": str(resolved_milestones_path),
        "mission_control_snapshot": mission_snapshot,
        "milestone_validation": milestone_validation,
        "summary": {
            "mission_control_valid": mission_snapshot["accepted"],
            "milestone_registry_valid": milestone_validation["accepted"],
            "capability_program_status": milestone_validation["summary"].get(
                "capability_program_status"
            ),
            "capability_program_id": milestone_validation["summary"].get(
                "capability_program_id"
            ),
            "capability_test_case": milestone_validation["summary"].get(
                "capability_test_case"
            ),
            "active_capability_milestone_id": milestone_validation["summary"].get(
                "active_capability_milestone_id"
            ),
            "stage_status_counts": milestone_validation["summary"].get("stage_status_counts", {}),
            "roadmap_status_counts": milestone_validation["summary"].get("roadmap_status_counts", {}),
            "status_scope": "literal_registry_status_only_not_accomplishment_verification",
            "active_stage_id": milestone_validation["summary"].get("active_stage_id"),
            "next_milestone_id": milestone_validation["summary"].get("next_milestone_id"),
        },
        "active_capability_milestone": mission_snapshot.get(
            "active_capability_milestone", {}
        ),
        "capability_program": milestone_validation.get("capability_program", {}),
        "engineering_registry_role": "retired_complete_with_limits_history_not_live_capability_frontier",
        "current_stage": milestone_validation.get("active_stage", {}),
        "next_milestone": milestone_validation.get("next_milestone", {}),
        "stage_status_ids": milestone_validation.get("stage_status_ids", {}),
        "roadmap_status_ids": milestone_validation.get("roadmap_status_ids", {}),
        "stage_status_counts": milestone_validation.get("summary", {}).get("stage_status_counts", {}),
        "roadmap_status_counts": milestone_validation.get("summary", {}).get("roadmap_status_counts", {}),
        "non_claims": sorted(set(mission_snapshot.get("non_claims", [])) | set(milestone_validation.get("non_claims", []))),
    }
    return payload
