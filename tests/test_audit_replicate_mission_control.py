from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = (
    REPO_ROOT
    / "docs"
    / "AIpostdoc"
    / "audit_replicate_controller"
    / "validate_audit_replicate_mission_control.py"
)


def _load_validator_module():
    spec = importlib.util.spec_from_file_location("audit_replicate_mission_control_validator", VALIDATOR_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VALIDATOR = _load_validator_module()


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _copy_control_plane(tmp_path: Path) -> Path:
    lane_source = REPO_ROOT / "docs" / "AIpostdoc" / "audit_replicate_controller"
    lane_target = tmp_path / "docs" / "AIpostdoc" / "audit_replicate_controller"
    lane_target.mkdir(parents=True)
    for name in [
        "mission_control.md",
        "state.json",
        "milestones.json",
        "mission_gap_backlog.json",
        "mission_defect_backlog_2026_07_16.json",
        "mission_defect_backlog_milestone18_2026_07_16.json",
    ]:
        _write(lane_target / name, (lane_source / name).read_text(encoding="utf-8"))

    state = json.loads((lane_target / "state.json").read_text(encoding="utf-8"))
    milestones = json.loads((lane_target / "milestones.json").read_text(encoding="utf-8"))
    defects = json.loads(
        (lane_target / "mission_defect_backlog_2026_07_16.json").read_text(encoding="utf-8")
    )
    plan_paths = {state["active_plan_file"]}
    for item in milestones["milestones"]:
        repair = item.get("active_repair")
        if isinstance(repair, dict):
            plan_paths.update(repair.get("required_evidence", []))
    plan_paths.update(VALIDATOR.PHASE03A_QUARANTINE_REQUIRED_EVIDENCE)
    plan_paths.update(VALIDATOR.PHASE03B_AUTHORIZATION_REQUIRED_EVIDENCE)
    plan_paths.update(VALIDATOR.PHASE03A_IMPLEMENTATION_CANDIDATE_PATHS)
    for defect in defects["defects"]:
        plan_paths.update(defect.get("closure_artifacts", []))
    for relative in plan_paths:
        source = REPO_ROOT / relative
        target = tmp_path / relative
        if source.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        else:
            _write(target, f"fixture for {relative}\n")
    return tmp_path


def _set_phase03a_execution_frontier(root: Path) -> None:
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        "milestone_id": "arc_milestone_03_gate_engine",
        **VALIDATOR.PHASE03A_QUARANTINE_FRONTIER,
        "plan_file": VALIDATOR.V39_PHASE03A_DESIGN_HISTORY["plan_file"],
    }
    _write_mission_contract(root, contract)

    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = contract
    state["phase03a_authorization"] = deepcopy(
        VALIDATOR.PHASE03A_QUARANTINE_EXECUTION_AUTHORIZATION
    )
    state["next_frontier"].update(
        {
            "frontier_id": contract["milestone_id"],
            "phase_id": contract["phase_id"],
            "status": contract["status"],
            "plan_file": contract["plan_file"],
            "next_action_class": contract["next_action_class"],
        }
    )
    _write_json(state_path, state)

    milestones_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(milestones_path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == contract["milestone_id"]:
            item["active_repair"].update(contract)
            item["active_repair"]["required_evidence"] = list(
                VALIDATOR.PHASE03A_QUARANTINE_REQUIRED_EVIDENCE
            )
    _write_json(milestones_path, milestones)


def _fixture_root(tmp_path: Path) -> Path:
    root = _copy_control_plane(tmp_path)
    _set_phase03a_execution_frontier(root)
    return root


def _phase03b_authorization_fixture_root(tmp_path: Path) -> Path:
    root = _fixture_root(tmp_path)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        "milestone_id": "arc_milestone_03_gate_engine",
        **{
            key: value
            for key, value in VALIDATOR.PHASE03B_AUTHORIZATION_FRONTIER.items()
            if key != "blocked_reason"
        },
        "plan_file": VALIDATOR.PHASE03B_DESIGN_HISTORY["plan_file"],
    }
    _write_mission_contract(root, contract)

    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = VALIDATOR.PHASE03B_AUTHORIZATION_FRONTIER[
        "blocked_reason"
    ]
    state["active_frontier_contract"] = contract
    state["phase03b_authorization"] = deepcopy(VALIDATOR.PHASE03B_AUTHORIZATION_STATE)
    state["recent_artifacts"] = [
        record
        for record in state["recent_artifacts"]
        if record.get("artifact_class")
        not in {
            VALIDATOR.PHASE03A_IMPLEMENTATION_ACCEPTANCE["artifact_class"],
            VALIDATOR.PHASE03B_DESIGN_HISTORY["artifact_class"],
        }
    ]
    state["recent_artifacts"].extend(
        [
            deepcopy(VALIDATOR.PHASE03A_IMPLEMENTATION_ACCEPTANCE),
            deepcopy(VALIDATOR.PHASE03B_DESIGN_HISTORY),
        ]
    )
    state["next_frontier"].update(
        {
            "frontier_id": contract["milestone_id"],
            "phase_id": contract["phase_id"],
            "status": contract["status"],
            "plan_file": contract["plan_file"],
            "next_action_class": contract["next_action_class"],
        }
    )
    _write_json(state_path, state)

    milestones_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(milestones_path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == contract["milestone_id"]:
            item["active_repair"].update(contract)
            item["active_repair"]["required_evidence"] = list(
                VALIDATOR.PHASE03B_AUTHORIZATION_REQUIRED_EVIDENCE
            )
    _write_json(milestones_path, milestones)
    return root
def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _mission_contract(root: Path) -> dict:
    errors: list[str] = []
    path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "mission_control.md"
    contract = VALIDATOR._parse_active_frontier_contract(path, errors, root)
    assert errors == []
    return contract


def _write_mission_contract(root: Path, contract: dict) -> None:
    path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "mission_control.md"
    text = path.read_text(encoding="utf-8")
    begin = VALIDATOR.ACTIVE_FRONTIER_BEGIN
    end = VALIDATOR.ACTIVE_FRONTIER_END
    prefix, remainder = text.split(begin, 1)
    _, suffix = remainder.split(end, 1)
    block = f'{begin}\n```json\n{json.dumps(contract, indent=2)}\n```\n{end}'
    path.write_text(prefix + block + suffix, encoding="utf-8")


def _validate(root: Path) -> dict:
    return VALIDATOR.validate_audit_replicate_mission_control(root)


def _set_contract_plan(root: Path, plan_file: str) -> None:
    contract = _mission_contract(root)
    contract["plan_file"] = plan_file
    _write_mission_contract(root, contract)

    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["active_plan_file"] = plan_file
    state["active_frontier_contract"]["plan_file"] = plan_file
    state["next_frontier"]["plan_file"] = plan_file
    _write_json(state_path, state)

    milestones_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(milestones_path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == "arc_milestone_03_gate_engine":
            item["active_repair"]["plan_file"] = plan_file
    _write_json(milestones_path, milestones)


def _set_first_required_evidence(root: Path, evidence_path: str) -> None:
    milestones_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(milestones_path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == "arc_milestone_03_gate_engine":
            item["active_repair"]["required_evidence"][0] = evidence_path
    _write_json(milestones_path, milestones)


def test_aligned_frontier_fixture_is_accepted(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    result = _validate(root)
    assert result["accepted"] is True, result["errors"]
    assert result["errors"] == []
    assert result["active_phase_id"] == "v39_phase03a_worker_output_quarantine"
    assert (
        result["active_next_action_class"]
        == "phase03a_worker_output_quarantine_implementation"
    )


def test_phase03b_authorization_stop_fixture_rejects_later_controller_drift(
    tmp_path: Path,
) -> None:
    root = _phase03b_authorization_fixture_root(tmp_path)
    result = _validate(root)
    assert result["accepted"] is False
    assert result["errors"] == ["phase03a_implementation_candidate_binding_mismatch"]
    assert result["active_phase_id"] == "v39_phase03b_authorization_decision"
    assert result["active_next_action_class"] == "phase03b_explicit_authorization_required"
def test_phase03b_authorization_stop_rejects_wrong_blocked_reason(tmp_path: Path) -> None:
    root = _phase03b_authorization_fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["blocked_reason"] = "phase03b_review_pending"
    _write_json(state_path, state)
    result = _validate(root)
    assert "phase03b_authorization_blocked_reason_mismatch" in result["errors"]


def test_phase03b_authorization_stop_rejects_inferred_execution_authority(
    tmp_path: Path,
) -> None:
    root = _phase03b_authorization_fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase03b_authorization"]["execution_authorized"] = True
    state["phase03b_authorization"]["authorization_source"] = "design_review"
    _write_json(state_path, state)
    result = _validate(root)
    assert "phase03b_authorization_state_mismatch" in result["errors"]


@pytest.mark.parametrize(
    ("artifact_class", "expected_error"),
    [
        (
            "audit_replicate_v39_phase03a_worker_output_quarantine",
            "history_record_count_invalid:state.v39_phase03a_implementation:0",
        ),
        (
            "audit_replicate_v39_phase03b_design_review",
            "history_record_count_invalid:state.v39_phase03b_design:0",
        ),
    ],
)
def test_phase03b_authorization_stop_requires_acceptance_history(
    tmp_path: Path,
    artifact_class: str,
    expected_error: str,
) -> None:
    root = _phase03b_authorization_fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["recent_artifacts"] = [
        record
        for record in state["recent_artifacts"]
        if record.get("artifact_class") != artifact_class
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert expected_error in result["errors"]


def test_phase03b_authorization_stop_rejects_candidate_byte_drift(tmp_path: Path) -> None:
    root = _phase03b_authorization_fixture_root(tmp_path)
    candidate = root / "src" / "dynaremcp" / "audit_replicate_quarantine.py"
    candidate.write_text(candidate.read_text(encoding="utf-8") + "\n# drift\n", encoding="utf-8")
    result = _validate(root)
    assert "phase03a_implementation_candidate_binding_mismatch" in result["errors"]


def test_phase03b_authorization_stop_rejects_design_hash_drift(tmp_path: Path) -> None:
    root = _phase03b_authorization_fixture_root(tmp_path)
    plan = root / VALIDATOR.PHASE03B_DESIGN_HISTORY["plan_file"]
    plan.write_text(plan.read_text(encoding="utf-8") + "\ndrift\n", encoding="utf-8")
    result = _validate(root)
    assert "frontier_path_sha256_mismatch:phase03b.accepted_plan" in result["errors"]


def test_phase03b_authorization_stop_rejects_evidence_reordering(tmp_path: Path) -> None:
    root = _phase03b_authorization_fixture_root(tmp_path)
    milestones_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(milestones_path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == "arc_milestone_03_gate_engine":
            evidence = item["active_repair"]["required_evidence"]
            evidence[0], evidence[1] = evidence[1], evidence[0]
    _write_json(milestones_path, milestones)
    result = _validate(root)
    assert "phase03b_authorization_required_evidence_mismatch" in result["errors"]


def test_mission_milestone_mismatch_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    contract = _mission_contract(root)
    contract["milestone_id"] = "arc_milestone_00_control_plane_activation"
    _write_mission_contract(root, contract)
    result = _validate(root)
    assert result["accepted"] is False
    assert "frontier_binding_mismatch:state.active_frontier_contract:milestone_id" in result["errors"]


def test_state_phase_mismatch_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["active_phase"] = "stale_phase"
    _write_json(state_path, state)
    result = _validate(root)
    assert "frontier_binding_mismatch:state.top_level:phase_id" in result["errors"]


def test_state_plan_mismatch_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["active_plan_file"] = "docs/plans/stale_plan.md"
    _write_json(state_path, state)
    result = _validate(root)
    assert "frontier_binding_mismatch:state.top_level:plan_file" in result["errors"]


def test_missing_active_repair_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == "arc_milestone_03_gate_engine":
            item.pop("active_repair")
    _write_json(path, milestones)
    result = _validate(root)
    assert "frontier_contract_missing_or_invalid_field:milestone.active_repair:phase_id" in result["errors"]


def test_active_repair_plan_mismatch_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == "arc_milestone_03_gate_engine":
            item["active_repair"]["plan_file"] = "docs/plans/stale_plan.md"
    _write_json(path, milestones)
    result = _validate(root)
    assert "frontier_binding_mismatch:milestone.active_repair:plan_file" in result["errors"]


def test_next_action_class_mismatch_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["next_frontier"]["next_action_class"] = "worker_output_ingestion"
    _write_json(state_path, state)
    result = _validate(root)
    assert "frontier_binding_mismatch:state.next_frontier:next_action_class" in result["errors"]


def test_phase03a_lock_unification_rejects_blocked_reason(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["blocked_reason"] = "phase02_execution_not_authorized"
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_has_blocked_reason" in result["errors"]


def test_phase03a_lock_unification_rejects_blocked_status(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    contract = _mission_contract(root)
    contract["status"] = "blocked"
    _write_mission_contract(root, contract)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_frontier_mismatch:status" in result["errors"]


def test_phase03a_frontier_rejects_changed_phase02_candidate_binding(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase02_review_exception"]["candidate_binding"] = "0" * 64
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_phase02_r6_history_mismatch" in result["errors"]


def test_phase03a_frontier_rejects_second_r6_use(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase02_review_exception"]["uses_started"] = 2
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_phase02_r6_history_mismatch" in result["errors"]


def test_phase03a_frontier_rejects_relabeling_r6_scope(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase02_review_exception"]["allowed_scope"].append("phase03a")
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_phase02_r6_history_mismatch" in result["errors"]


def test_phase03a_frontier_rejects_unconsumed_r6_exception(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase02_review_exception"]["uses_completed"] = 0
    state["phase02_review_exception"]["status"] = "in_progress"
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_phase02_r6_history_mismatch" in result["errors"]


def test_phase03a_lock_unification_rejects_authorization_relabel(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase03a_authorization"]["status"] = "authorized_full_phase03a"
    state["phase03a_authorization"]["authorization_source"] = "design_review"
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_execution_authorization_mismatch" in result["errors"]


def test_phase03a_quarantine_rejects_lock_relabel(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase03a_authorization"]["lock_unification_candidate_binding"] = "0" * 64
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_execution_authorization_mismatch" in result["errors"]


def test_phase03a_lock_unification_rejects_inventory_hash_drift(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = root / VALIDATOR.PHASE03A_BOUND_WRITER_INVENTORY["path"]
    path.write_text(path.read_text(encoding="utf-8") + "\nchanged\n", encoding="utf-8")
    result = _validate(root)
    assert result["accepted"] is False
    assert "frontier_path_sha256_mismatch:phase03a.bound_writer_inventory" in result["errors"]


def test_phase03a_quarantine_frontier_allows_reviewed_module_path(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    _write(root / "src/dynaremcp/audit_replicate_quarantine.py", "authorized fixture\n")
    result = _validate(root)
    assert result["accepted"] is True
    assert result["errors"] == []


def test_phase03a_quarantine_frontier_allows_reviewed_fixture_root(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    (root / "tests/fixtures/audit_replicate_phase03a").mkdir(parents=True, exist_ok=True)
    result = _validate(root)
    assert result["accepted"] is True
    assert result["errors"] == []


def test_phase03a_frontier_rejects_plan_hash_drift(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    plan_path = root / VALIDATOR.V39_PHASE03A_DESIGN_HISTORY["plan_file"]
    plan_path.write_text(plan_path.read_text(encoding="utf-8") + "\nchanged\n", encoding="utf-8")
    result = _validate(root)
    assert result["accepted"] is False
    assert "frontier_path_sha256_mismatch:phase03a.accepted_plan" in result["errors"]


def test_phase03a_frontier_rejects_review_hash_drift(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    review_path = root / VALIDATOR.V39_PHASE03A_DESIGN_HISTORY["review_record"]
    review_path.write_text(review_path.read_text(encoding="utf-8") + "\nchanged\n", encoding="utf-8")
    result = _validate(root)
    assert result["accepted"] is False
    assert "frontier_path_sha256_mismatch:phase03a.accepted_review" in result["errors"]


def test_phase03a_frontier_rejects_required_evidence_reordering(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(path)
    for item in milestones["milestones"]:
        if item["milestone_id"] == "arc_milestone_03_gate_engine":
            evidence = item["active_repair"]["required_evidence"]
            evidence[0], evidence[1] = evidence[1], evidence[0]
    _write_json(path, milestones)
    result = _validate(root)
    assert result["accepted"] is False
    assert "phase03a_quarantine_required_evidence_mismatch" in result["errors"]


def test_phase03a_quarantine_rejects_lock_review_hash_drift(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    review_path = root / VALIDATOR.PHASE03A_LOCK_UNIFICATION_ACCEPTANCE["review_record"]
    review_path.write_text(review_path.read_text(encoding="utf-8") + "\nchanged\n", encoding="utf-8")
    result = _validate(root)
    assert result["accepted"] is False
    assert (
        "frontier_path_sha256_mismatch:phase03a.lock_unification_review_record"
        in result["errors"]
    )


def test_phase03a_quarantine_rejects_missing_lock_acceptance_history(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["recent_artifacts"] = [
        record
        for record in state["recent_artifacts"]
        if record.get("artifact_class") != "audit_replicate_v39_phase03a_lock_unification"
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert (
        "history_record_count_invalid:state.v39_phase03a_lock_unification:0"
        in result["errors"]
    )


def test_phase03a_quarantine_rejects_phase3b_relabel(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["phase03a_authorization"]["authorization_scope"] = "phase03a_and_phase03b"
    _write_json(state_path, state)
    result = _validate(root)
    assert "phase03a_quarantine_execution_authorization_mismatch" in result["errors"]


def test_missing_phase02_accepted_history_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["recent_artifacts"] = [
        record
        for record in state["recent_artifacts"]
        if record.get("artifact_class") != "audit_replicate_v39_phase02_target_neutral_run"
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert "history_record_count_invalid:state.v39_phase02_accepted:0" in result["errors"]


def test_missing_phase03a_design_history_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["recent_artifacts"] = [
        record
        for record in state["recent_artifacts"]
        if record.get("artifact_class") != "audit_replicate_v39_phase03a_design_review"
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert "history_record_count_invalid:state.v39_phase03a_design:0" in result["errors"]


def test_phase02_material_review_blocker_history_relabel_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    for record in state["recent_artifacts"]:
        if record.get("artifact_class") == "audit_replicate_v39_phase02_material_review_blocker":
            record["status"] = "passed"
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "history_record_mismatch:state.v39_phase02_blocker:status" in result["errors"]


def test_v39_phase0_1_close_artifact_relabel_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    for record in state["recent_artifacts"]:
        if record.get("artifact_class") == "audit_replicate_v39_phase0_1_evidence_bound_repair":
            record["status"] = "product_ready"
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "history_record_mismatch:state.v39_phase0_1:status" in result["errors"]


def test_missing_active_plan_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    plan = root / _mission_contract(root)["plan_file"]
    plan.unlink()
    result = _validate(root)
    assert any(error.startswith("frontier_path_missing_file:active_frontier.plan_file:") for error in result["errors"])


def test_removed_required_nonclaim_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["non_claims"].remove("product_readiness")
    _write_json(state_path, state)
    result = _validate(root)
    assert "state_missing_nonclaims:product_readiness" in result["errors"]


def test_inactive_state_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["status"] = "inactive"
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is False
    assert "state_not_active" in result["errors"]


def test_inactive_milestone_registry_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "milestones.json"
    milestones = _read_json(path)
    milestones["status"] = "inactive"
    _write_json(path, milestones)
    result = _validate(root)
    assert result["accepted"] is False
    assert "milestones_not_active" in result["errors"]


def test_missing_completed_gate_engine_history_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["completed_milestones"] = [
        record
        for record in state["completed_milestones"]
        if record["milestone_id"] != "arc_milestone_03_gate_engine"
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert "history_record_count_invalid:state.completed_gate_engine:0" in result["errors"]


def test_missing_v38_scheduler_history_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["recent_artifacts"] = [
        record
        for record in state["recent_artifacts"]
        if record.get("artifact_class") != "audit_replicate_v38_local_scheduler_loop"
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert "history_record_count_invalid:state.v38_scheduler:0" in result["errors"]


def test_absolute_active_plan_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    _set_contract_plan(root, "/tmp/outside-plan.md")
    result = _validate(root)
    assert any(error.startswith("frontier_path_not_repo_relative:active_frontier.plan_file:") for error in result["errors"])


def test_parent_traversal_active_plan_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    _set_contract_plan(root, "../outside-plan.md")
    result = _validate(root)
    assert any(error.startswith("frontier_path_not_repo_relative:active_frontier.plan_file:") for error in result["errors"])


def test_symlink_escape_active_plan_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    outside = tmp_path.parent / f"{tmp_path.name}-outside-plan.md"
    outside.write_text("outside\n", encoding="utf-8")
    link = root / "docs" / "plans" / "escaped-plan.md"
    link.symlink_to(outside)
    _set_contract_plan(root, "docs/plans/escaped-plan.md")
    result = _validate(root)
    assert any(error.startswith("frontier_path_escapes_repo:active_frontier.plan_file:") for error in result["errors"])


def test_absolute_required_evidence_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    _set_first_required_evidence(root, "/tmp/outside-evidence.md")
    result = _validate(root)
    assert any(error.startswith("frontier_path_not_repo_relative:active_repair.required_evidence[1]:") for error in result["errors"])


def test_parent_traversal_required_evidence_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    _set_first_required_evidence(root, "../outside-evidence.md")
    result = _validate(root)
    assert any(error.startswith("frontier_path_not_repo_relative:active_repair.required_evidence[1]:") for error in result["errors"])


def test_symlink_escape_required_evidence_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    outside = tmp_path.parent / f"{tmp_path.name}-outside-evidence.md"
    outside.write_text("outside\n", encoding="utf-8")
    link = root / "docs" / "plans" / "escaped-evidence.md"
    link.symlink_to(outside)
    _set_first_required_evidence(root, "docs/plans/escaped-evidence.md")
    result = _validate(root)
    assert any(error.startswith("frontier_path_escapes_repo:active_repair.required_evidence[1]:") for error in result["errors"])


def test_duplicate_mission_contract_markers_are_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "mission_control.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(text + "\n" + VALIDATOR.ACTIVE_FRONTIER_BEGIN + "\n", encoding="utf-8")
    result = _validate(root)
    assert "mission_active_frontier_contract_marker_count_invalid" in result["errors"]


def test_missing_mission_gap_id_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = (
        root
        / "docs"
        / "AIpostdoc"
        / "audit_replicate_controller"
        / "mission_gap_backlog.json"
    )
    backlog = _read_json(path)
    backlog["controller_gaps"] = backlog["controller_gaps"][1:]
    _write_json(path, backlog)
    result = _validate(root)
    assert (
        "mission_gap_backlog_controller_gaps_missing_ids:"
        "arc_gap_01_paper_corpus_output_one_command"
        in result["errors"]
    )


def test_closed_mission_gap_requires_dated_artifacts(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = (
        root
        / "docs"
        / "AIpostdoc"
        / "audit_replicate_controller"
        / "mission_gap_backlog.json"
    )
    backlog = _read_json(path)
    backlog["controller_gaps"][0]["status"] = "closed"
    backlog["controller_gaps"][0].pop("closed_at", None)
    backlog["controller_gaps"][0].pop("closure_artifacts", None)
    _write_json(path, backlog)
    result = _validate(root)
    assert (
        "mission_gap_backlog_closed_without_artifacts:"
        "arc_gap_01_paper_corpus_output_one_command"
        in result["errors"]
    )
    assert (
        "mission_gap_backlog_closed_without_date:"
        "arc_gap_01_paper_corpus_output_one_command"
        in result["errors"]
    )


def test_closed_mission_defect_requires_dated_artifacts(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = (
        root
        / "docs"
        / "AIpostdoc"
        / "audit_replicate_controller"
        / "mission_defect_backlog_2026_07_16.json"
    )
    backlog = _read_json(path)
    backlog["defects"][0]["status"] = "closed"
    backlog["defects"][0].pop("closed_at", None)
    backlog["defects"][0].pop("closure_artifacts", None)
    _write_json(path, backlog)
    result = _validate(root)
    assert (
        "mission_defect_backlog_closed_without_artifacts:"
        "arc17_gap_01_outcome_declared_not_derived"
        in result["errors"]
    )
    assert (
        "mission_defect_backlog_closed_without_date:"
        "arc17_gap_01_outcome_declared_not_derived"
        in result["errors"]
    )


def test_missing_milestone18_defect_ledger_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    path = (
        root
        / "docs"
        / "AIpostdoc"
        / "audit_replicate_controller"
        / "mission_defect_backlog_milestone18_2026_07_16.json"
    )
    path.unlink()
    result = _validate(root)
    assert (
        "missing_file:docs/AIpostdoc/audit_replicate_controller/"
        "mission_defect_backlog_milestone18_2026_07_16.json"
        in result["errors"]
    )


def test_milestone18_defect_state_summary_drift_is_rejected(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = _read_json(state_path)
    state["milestone18_defect_backlog"]["open_count"] = 1
    _write_json(state_path, state)
    result = _validate(root)
    assert "state_milestone18_defect_backlog_summary_mismatch" in result["errors"]


def test_milestone18_completion_with_reopened_defect_is_rejected(tmp_path: Path) -> None:
    root = _copy_control_plane(tmp_path)
    lane = root / "docs" / "AIpostdoc" / "audit_replicate_controller"
    backlog_path = lane / "mission_defect_backlog_milestone18_2026_07_16.json"
    backlog = _read_json(backlog_path)
    backlog["status"] = "open"
    backlog["defects"][0]["status"] = "open"
    backlog["defects"][0].pop("closed_at", None)
    backlog["defects"][0].pop("closure_artifacts", None)
    _write_json(backlog_path, backlog)

    state_path = lane / "state.json"
    state = _read_json(state_path)
    state["milestone18_defect_backlog"].update(
        status="open", closed_count=7, open_count=1
    )
    _write_json(state_path, state)
    result = _validate(root)
    assert "milestone18_completion_claimed_with_open_defects" in result["errors"]


def test_script_entry_point_returns_machine_readable_rejection(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs" / "AIpostdoc" / "audit_replicate_controller" / "state.json"
    state = deepcopy(_read_json(state_path))
    state["active_phase"] = "stale_phase"
    _write_json(state_path, state)

    completed = subprocess.run(
        [sys.executable, str(VALIDATOR_PATH), "--root", str(root)],
        check=False,
        capture_output=True,
        text=True,
    )
    payload = json.loads(completed.stdout)
    assert completed.returncode == 1
    assert payload["accepted"] is False
    assert "frontier_binding_mismatch:state.top_level:phase_id" in payload["errors"]
