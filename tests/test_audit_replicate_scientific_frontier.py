from __future__ import annotations

import importlib.util
import json
from copy import deepcopy
from pathlib import Path
import shutil


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = (
    REPO_ROOT
    / "docs"
    / "AIpostdoc"
    / "audit_replicate_controller"
    / "validate_audit_replicate_mission_control.py"
)


def _load_validator_module():
    spec = importlib.util.spec_from_file_location(
        "audit_replicate_scientific_frontier_validator", VALIDATOR_PATH
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VALIDATOR = _load_validator_module()


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _copy_file(root: Path, relative: str) -> None:
    source = REPO_ROOT / relative
    target = root / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def _copy_control_plane(root: Path) -> None:
    lane = "docs/AIpostdoc/audit_replicate_controller"
    for name in (
        "mission_control.md",
        "state.json",
        "milestones.json",
        "mission_gap_backlog.json",
        "mission_defect_backlog_2026_07_16.json",
        "mission_defect_backlog_milestone18_2026_07_16.json",
    ):
        _copy_file(root, f"{lane}/{name}")
    defects = _read_json(
        root / lane / "mission_defect_backlog_2026_07_16.json"
    )
    for defect in defects["defects"]:
        for relative in defect.get("closure_artifacts", []):
            _copy_file(root, relative)


def _write_mission_contract(root: Path, contract: dict) -> None:
    path = root / "docs/AIpostdoc/audit_replicate_controller/mission_control.md"
    current = path.read_text(encoding="utf-8")
    prefix, remainder = current.split(VALIDATOR.ACTIVE_FRONTIER_BEGIN, 1)
    _, suffix = remainder.split(VALIDATOR.ACTIVE_FRONTIER_END, 1)
    block = (
        f"{VALIDATOR.ACTIVE_FRONTIER_BEGIN}\n```json\n"
        f"{json.dumps(contract, indent=2)}\n```\n"
        f"{VALIDATOR.ACTIVE_FRONTIER_END}"
    )
    path.write_text(prefix + block + suffix, encoding="utf-8")


def _set_third_case_frontier(root: Path) -> None:
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **VALIDATOR.THIRD_CASE_GENERIC_INTAKE_FRONTIER,
    }
    _write_mission_contract(root, contract)

    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = deepcopy(contract)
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

    milestones_path = root / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical Milestone 9 fixture reconstructed explicitly.",
        "required_evidence": list(
            VALIDATOR.THIRD_CASE_GENERIC_INTAKE_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Historical intake fixture only.",
    }
    _write_json(milestones_path, milestones)


def _third_case_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in VALIDATOR.THIRD_CASE_GENERIC_INTAKE_REQUIRED_EVIDENCE:
        _copy_file(tmp_path, relative)
    _set_third_case_frontier(tmp_path)
    return tmp_path


def _runtime_authorization_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE:
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **{
            key: value
            for key, value in VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER.items()
            if key != "blocked_reason"
        },
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER[
        "blocked_reason"
    ]
    state["active_frontier_contract"] = deepcopy(contract)
    state["aguiar_gopinath_table5_runtime_authorization"] = deepcopy(
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_STATE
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
    milestones_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical blocked runtime-authorization fixture.",
        "required_evidence": list(
            VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Fixture only; no runtime authority.",
    }
    _write_json(milestones_path, milestones)
    return tmp_path


def _runtime_execution_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE:
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **VALIDATOR.AGUIAR_GOPINATH_RUNTIME_EXECUTION_FRONTIER,
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = deepcopy(contract)
    state["aguiar_gopinath_table5_runtime_authorization"] = deepcopy(
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_GRANTED_STATE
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
    milestones_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical authorized-not-started runtime fixture.",
        "required_evidence": list(
            VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Fixture only; no model process starts.",
    }
    _write_json(milestones_path, milestones)
    return tmp_path


def _runtime_repair_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    paths = [
        *VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE,
        VALIDATOR.AGUIAR_GOPINATH_PARTIAL_MANIFEST,
        VALIDATOR.AGUIAR_GOPINATH_FAILED_PROCESS_RECORD,
        VALIDATOR.AGUIAR_GOPINATH_FULL_V2_PARTIAL_MANIFEST,
        VALIDATOR.AGUIAR_GOPINATH_FULL_V2_FAILED_PROCESS_RECORD,
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_RESULT,
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER[
            "plan_file"
        ],
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_HARNESS,
        str(
            Path(VALIDATOR.AGUIAR_GOPINATH_RUNTIME_HARNESS).with_name(
                "test_aguiar_gopinath_table5_runtime.py"
            )
        ),
        VALIDATOR.AGUIAR_GOPINATH_STATIC_REPAIR_V2_MANIFEST,
        VALIDATOR.AGUIAR_GOPINATH_STATIC_REPAIR_V2_VALIDATION,
        VALIDATOR.AGUIAR_GOPINATH_FULL_V3_RUN_MANIFEST,
        VALIDATOR.AGUIAR_GOPINATH_FULL_V3_RUNTIME_RESULT,
        VALIDATOR.AGUIAR_GOPINATH_FULL_V3_PREFLIGHT_CERTIFICATE,
        VALIDATOR.AGUIAR_GOPINATH_FULL_V3_MOMENT_CLASSIFICATION,
    ]
    for relative in dict.fromkeys(paths):
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **{
            key: value
            for key, value in VALIDATOR.AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER.items()
            if key != "blocked_reason"
        },
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = deepcopy(contract)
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
    milestones_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical consumed runtime and reader-package fixture.",
        "required_evidence": list(
            VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Fixture only; no model process starts.",
    }
    _write_json(milestones_path, milestones)
    return tmp_path


def _bridge_scoping_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in (
        VALIDATOR.AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_REQUIRED_EVIDENCE
    ):
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **VALIDATOR.AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER,
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = deepcopy(contract)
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
    milestones_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical exact-same-object scoping fixture.",
        "required_evidence": list(
            VALIDATOR.AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Fixture only; no implementation or runtime.",
    }
    _write_json(milestones_path, milestones)
    return tmp_path


def _point_moment_implementation_authorization_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in (
        VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_REQUIRED_EVIDENCE
    ):
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **{
            key: value
            for key, value in VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER.items()
            if key != "blocked_reason"
        },
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = (
        VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER[
            "blocked_reason"
        ]
    )
    state["active_frontier_contract"] = deepcopy(contract)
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
    milestones_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical superseded point-moment authorization fixture.",
        "required_evidence": list(
            VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Fixture only; no implementation or runtime.",
    }
    _write_json(milestones_path, milestones)
    return tmp_path


def _point_moment_local_implementation_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in (
        VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REQUIRED_EVIDENCE
    ):
        _copy_file(tmp_path, relative)
    for relative in VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PATHS:
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER,
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = deepcopy(contract)
    state["next_frontier"].update(
        {
            "frontier_id": contract["milestone_id"],
            "phase_id": contract["phase_id"],
            "status": contract["status"],
            "plan_file": contract["plan_file"],
            "next_action_class": contract["next_action_class"],
        }
    )
    state["aguiar_gopinath_point_moment_implementation"] = deepcopy(
        VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_STATE
    )
    _write_json(state_path, state)
    milestones_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical local point-moment implementation fixture.",
        "required_evidence": list(
            VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Fixture only; no model execution or target comparison.",
    }
    _write_json(milestones_path, milestones)
    return tmp_path


def _decision_rule_planning_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in (
        VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_REQUIRED_EVIDENCE
    ):
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER,
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = deepcopy(contract)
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
    milestones_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"] == contract["milestone_id"]
    )
    active["active_repair"] = {
        **deepcopy(contract),
        "objective": "Historical decision-rule planning fixture.",
        "required_evidence": list(
            VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_REQUIRED_EVIDENCE
        ),
        "non_claim_boundary": "Fixture only; no model execution or comparison.",
    }
    _write_json(milestones_path, milestones)
    return tmp_path


def _decision_rule_complete_fixture(tmp_path: Path) -> Path:
    _copy_control_plane(tmp_path)
    for relative in VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_REQUIRED_EVIDENCE:
        _copy_file(tmp_path, relative)
    contract = {
        "schema_version": VALIDATOR.ACTIVE_FRONTIER_SCHEMA_VERSION,
        **VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER,
    }
    _write_mission_contract(tmp_path, contract)
    state_path = tmp_path / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["active_phase"] = contract["phase_id"]
    state["active_milestone_id"] = contract["milestone_id"]
    state["active_plan_file"] = contract["plan_file"]
    state["blocked_reason"] = None
    state["active_frontier_contract"] = deepcopy(contract)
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
    return tmp_path


def _validate(root: Path) -> dict:
    return VALIDATOR.validate_audit_replicate_mission_control(root)


def test_third_case_generic_intake_frontier_fixture_is_accepted(tmp_path: Path) -> None:
    result = _validate(_third_case_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.THIRD_CASE_GENERIC_INTAKE_FRONTIER["phase_id"]
    )
    assert result["active_next_action_class"] == (
        VALIDATOR.THIRD_CASE_GENERIC_INTAKE_FRONTIER[
            "next_action_class"
        ]
    )


def test_third_case_frontier_requires_vertical_slice_close_history(tmp_path: Path) -> None:
    root = _third_case_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["completed_milestones"] = [
        record
        for record in state["completed_milestones"]
        if record.get("milestone_id")
        != VALIDATOR.GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_COMPLETED_HISTORY[
            "milestone_id"
        ]
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert (
        "history_record_count_invalid:state.completed_generic_reviewed_evidence_vertical_slice:0"
        in result["errors"]
    )


def test_third_case_frontier_requires_exact_vertical_slice_state(
    tmp_path: Path,
) -> None:
    root = _third_case_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["generic_reviewed_evidence_vertical_slice"]["transition_count"] = 4
    _write_json(state_path, state)
    result = _validate(root)
    assert "third_case_generic_intake_slice_state_mismatch" in result["errors"]


def test_third_case_required_evidence_mismatch_is_rejected(
    tmp_path: Path,
) -> None:
    root = _third_case_fixture(tmp_path)
    milestones_path = root / "docs/AIpostdoc/audit_replicate_controller/milestones.json"
    milestones = _read_json(milestones_path)
    active = next(
        item
        for item in milestones["milestones"]
        if item["milestone_id"]
        == VALIDATOR.THIRD_CASE_GENERIC_INTAKE_FRONTIER[
            "milestone_id"
        ]
    )
    active["active_repair"]["required_evidence"][0] = (
        "docs/plans/unrelated_governance_note.md"
    )
    _write_json(milestones_path, milestones)
    result = _validate(root)
    assert "third_case_generic_intake_required_evidence_mismatch" in result["errors"]


def test_third_case_frontier_does_not_require_dormant_v39_history(
    tmp_path: Path,
) -> None:
    root = _third_case_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["recent_artifacts"] = [
        record
        for record in state["recent_artifacts"]
        if not str(record.get("artifact_class", "")).startswith(
            "audit_replicate_v39_"
        )
        and record.get("artifact_class")
        != "audit_replicate_v38_local_scheduler_loop"
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert result["accepted"] is True, result["errors"]


def test_aguiar_gopinath_runtime_authorization_frontier_is_blocked_and_valid(
    tmp_path: Path,
) -> None:
    result = _validate(_runtime_authorization_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER["phase_id"]
    )
    assert result["active_next_action_class"] == (
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AUTHORIZATION_FRONTIER[
            "next_action_class"
        ]
    )


def test_aguiar_gopinath_runtime_frontier_rejects_inferred_authoring_authority(
    tmp_path: Path,
) -> None:
    root = _runtime_authorization_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_table5_runtime_authorization"][
        "generated_model_authoring_authorized"
    ] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "aguiar_gopinath_runtime_authorization_state_mismatch" in result["errors"]


def test_aguiar_gopinath_runtime_frontier_rejects_premature_harness(
    tmp_path: Path,
) -> None:
    root = _runtime_authorization_fixture(tmp_path)
    harness = root / VALIDATOR.AGUIAR_GOPINATH_RUNTIME_HARNESS
    harness.parent.mkdir(parents=True, exist_ok=True)
    harness.write_text("# unauthorized fixture\n", encoding="utf-8")
    result = _validate(root)
    assert "aguiar_gopinath_runtime_harness_exists_before_authority" in result[
        "errors"
    ]


def test_aguiar_gopinath_runtime_execution_frontier_is_authorized_and_valid(
    tmp_path: Path,
) -> None:
    result = _validate(_runtime_execution_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_EXECUTION_FRONTIER["phase_id"]
    )


def test_aguiar_gopinath_runtime_execution_rejects_process_budget_drift(
    tmp_path: Path,
) -> None:
    root = _runtime_execution_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_table5_runtime_authorization"]["model_process_budget"] = 21
    _write_json(state_path, state)
    result = _validate(root)
    assert "aguiar_gopinath_runtime_execution_authorization_state_mismatch" in result[
        "errors"
    ]


def test_aguiar_gopinath_runtime_repair_frontier_accepts_consumed_state(
    tmp_path: Path,
) -> None:
    result = _validate(_runtime_repair_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_RUNTIME_REPAIR_AUTHORIZATION_FRONTIER[
            "phase_id"
        ]
    )


def test_aguiar_gopinath_runtime_repair_frontier_rejects_reactivated_execution(
    tmp_path: Path,
) -> None:
    root = _runtime_repair_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_table5_runtime_authorization"][
        "execution_authorized"
    ] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "aguiar_gopinath_runtime_repair_consumed_state_mismatch" in result[
        "errors"
    ]


def test_aguiar_gopinath_bridge_scoping_frontier_is_accepted(tmp_path: Path) -> None:
    result = _validate(_bridge_scoping_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_EXACT_SAME_OBJECT_BRIDGE_SCOPING_FRONTIER[
            "phase_id"
        ]
    )


def test_aguiar_gopinath_bridge_scoping_requires_package_evidence(tmp_path: Path) -> None:
    root = _bridge_scoping_fixture(tmp_path)
    (root / VALIDATOR.AGUIAR_GOPINATH_PACKAGE_VALIDATION).unlink()
    result = _validate(root)
    assert any(
        error.endswith(VALIDATOR.AGUIAR_GOPINATH_PACKAGE_VALIDATION)
        for error in result["errors"]
        if error.startswith("missing_file:")
        or error.startswith("frontier_path_missing_file:")
    )


def test_aguiar_gopinath_bridge_scoping_rejects_reactivated_runtime(tmp_path: Path) -> None:
    root = _bridge_scoping_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_table5_full_v3_authorization"]["execution_authorized"] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "aguiar_gopinath_bridge_scoping_full_v3_authority_reactivated" in result[
        "errors"
    ]


def test_aguiar_gopinath_bridge_scoping_requires_milestone11_close(
    tmp_path: Path,
) -> None:
    root = _bridge_scoping_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["completed_milestones"] = [
        record
        for record in state["completed_milestones"]
        if record.get("milestone_id")
        != VALIDATOR.AGUIAR_GOPINATH_RUNTIME_AND_PACKAGE_COMPLETED_HISTORY[
            "milestone_id"
        ]
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert (
        "history_record_count_invalid:state.completed_aguiar_gopinath_runtime_and_package:0"
        in result["errors"]
    )


def test_aguiar_gopinath_bridge_scoping_rejects_frontier_binding_drift(
    tmp_path: Path,
) -> None:
    root = _bridge_scoping_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["next_frontier"]["next_action_class"] = "execute_theoretical_moments"
    _write_json(state_path, state)
    result = _validate(root)
    assert "frontier_binding_mismatch:state.next_frontier:next_action_class" in result[
        "errors"
    ]


def test_aguiar_gopinath_point_moment_authorization_frontier_is_blocked_and_valid(
    tmp_path: Path,
) -> None:
    result = _validate(_point_moment_implementation_authorization_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_AUTHORIZATION_FRONTIER[
            "phase_id"
        ]
    )


def test_aguiar_gopinath_point_moment_authorization_rejects_wrong_blocked_reason(
    tmp_path: Path,
) -> None:
    root = _point_moment_implementation_authorization_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["blocked_reason"] = "review_pending"
    _write_json(state_path, state)
    result = _validate(root)
    assert (
        "aguiar_gopinath_point_moment_authorization_blocked_reason_mismatch"
        in result["errors"]
    )


def test_aguiar_gopinath_point_moment_authorization_rejects_reactivated_runtime(
    tmp_path: Path,
) -> None:
    root = _point_moment_implementation_authorization_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_table5_full_v3_authorization"][
        "execution_authorized"
    ] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert any(
        error.startswith(
            "aguiar_gopinath_point_moment_authorization_prior_execution_reactivated:"
        )
        for error in result["errors"]
    )


def test_aguiar_gopinath_point_moment_authorization_rejects_scoping_hash_drift(
    tmp_path: Path,
) -> None:
    root = _point_moment_implementation_authorization_fixture(tmp_path)
    operator_map = root / VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_OPERATOR_MAP
    operator_map.write_text(
        operator_map.read_text(encoding="utf-8") + "\nunauthorized drift\n",
        encoding="utf-8",
    )
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:"
        "aguiar_gopinath_point_moment_authorization.operator_map"
        in result["errors"]
    )


def test_aguiar_gopinath_point_moment_authorization_rejects_premature_implementation(
    tmp_path: Path,
) -> None:
    root = _point_moment_implementation_authorization_fixture(tmp_path)
    implementation = root / VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_PATHS[0]
    implementation.parent.mkdir(parents=True, exist_ok=True)
    implementation.write_text("# unauthorized fixture\n", encoding="utf-8")
    result = _validate(root)
    assert any(
        error.startswith(
            "aguiar_gopinath_point_moment_implementation_exists_before_authority:"
        )
        for error in result["errors"]
    )


def test_aguiar_gopinath_point_moment_local_frontier_is_in_progress_and_valid(
    tmp_path: Path,
) -> None:
    result = _validate(_point_moment_local_implementation_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER[
            "phase_id"
        ]
    )


def test_aguiar_gopinath_point_moment_local_frontier_rejects_model_authority(
    tmp_path: Path,
) -> None:
    root = _point_moment_local_implementation_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_point_moment_implementation"][
        "model_execution_authorized"
    ] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "aguiar_gopinath_point_moment_local_state_mismatch" in result["errors"]


def test_aguiar_gopinath_point_moment_local_frontier_rejects_target_authority(
    tmp_path: Path,
) -> None:
    root = _point_moment_local_implementation_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_point_moment_implementation"][
        "target_comparison_authorized"
    ] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "aguiar_gopinath_point_moment_local_state_mismatch" in result["errors"]


def test_aguiar_gopinath_point_moment_local_frontier_rejects_plan_hash_drift(
    tmp_path: Path,
) -> None:
    root = _point_moment_local_implementation_fixture(tmp_path)
    plan = root / VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_LOCAL_IMPLEMENTATION_FRONTIER[
        "plan_file"
    ]
    plan.write_text(plan.read_text(encoding="utf-8") + "\ndrift\n", encoding="utf-8")
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:aguiar_gopinath_point_moment_local.plan"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_planning_frontier_is_valid(
    tmp_path: Path,
) -> None:
    result = _validate(_decision_rule_planning_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER[
            "phase_id"
        ]
    )


def test_aguiar_gopinath_decision_rule_planning_requires_completed_implementation(
    tmp_path: Path,
) -> None:
    root = _decision_rule_planning_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["completed_milestones"] = [
        record
        for record in state["completed_milestones"]
        if record.get("milestone_id")
        != VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_IMPLEMENTATION_COMPLETED_HISTORY[
            "milestone_id"
        ]
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert (
        "history_record_count_invalid:"
        "state.completed_aguiar_gopinath_point_moment_implementation:0"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_planning_rejects_model_authority(
    tmp_path: Path,
) -> None:
    root = _decision_rule_planning_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_point_moment_implementation"][
        "model_execution_authorized"
    ] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert (
        "aguiar_gopinath_decision_rule_planning_completed_state_mismatch"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_planning_rejects_static_hash_drift(
    tmp_path: Path,
) -> None:
    root = _decision_rule_planning_fixture(tmp_path)
    manifest = root / VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_STATIC_MANIFEST
    manifest.write_text(
        manifest.read_text(encoding="utf-8") + "\n",
        encoding="utf-8",
    )
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:"
        "aguiar_gopinath_decision_rule_planning.static_manifest"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_planning_rejects_validation_boundary_drift(
    tmp_path: Path,
) -> None:
    root = _decision_rule_planning_fixture(tmp_path)
    validation_path = root / VALIDATOR.AGUIAR_GOPINATH_POINT_MOMENT_STATIC_VALIDATION
    validation = _read_json(validation_path)
    validation["target_comparison_performed"] = True
    _write_json(validation_path, validation)
    result = _validate(root)
    assert (
        "aguiar_gopinath_decision_rule_planning_validation_boundary_mismatch:"
        "target_comparison_performed"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_planning_rejects_successor_plan_hash_drift(
    tmp_path: Path,
) -> None:
    root = _decision_rule_planning_fixture(tmp_path)
    plan = root / VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_EXTRACTION_PLANNING_FRONTIER[
        "plan_file"
    ]
    plan.write_text(plan.read_text(encoding="utf-8") + "\ndrift\n", encoding="utf-8")
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:aguiar_gopinath_decision_rule_planning.plan"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_complete_frontier_is_valid(
    tmp_path: Path,
) -> None:
    result = _validate(_decision_rule_complete_fixture(tmp_path))
    assert result["accepted"] is True, result["errors"]
    assert result["active_phase_id"] == (
        VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_COMPLETE_FRONTIER["phase_id"]
    )
    assert result["active_next_action_class"] == (
        "no_automatic_successor_human_scope_required"
    )


def test_aguiar_gopinath_decision_rule_complete_requires_history(
    tmp_path: Path,
) -> None:
    root = _decision_rule_complete_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["completed_milestones"] = [
        record
        for record in state["completed_milestones"]
        if record.get("milestone_id")
        != VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_COMPLETED_HISTORY["milestone_id"]
    ]
    _write_json(state_path, state)
    result = _validate(root)
    assert (
        "history_record_count_invalid:"
        "state.completed_aguiar_gopinath_decision_rule_comparison:0"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_complete_rejects_artifact_hash_drift(
    tmp_path: Path,
) -> None:
    root = _decision_rule_complete_fixture(tmp_path)
    result_path = root / VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_POINT_MOMENTS
    result_path.write_text(
        result_path.read_text(encoding="utf-8") + "\n", encoding="utf-8"
    )
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:"
        "aguiar_gopinath_decision_rule_complete.point_moments"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_complete_rejects_recurrence_drift(
    tmp_path: Path,
) -> None:
    root = _decision_rule_complete_fixture(tmp_path)
    validation_path = root / VALIDATOR.AGUIAR_GOPINATH_DECISION_RULE_VALIDATION
    validation = _read_json(validation_path)
    validation["recurrence"]["observable_transition_count"] = 99998
    _write_json(validation_path, validation)
    result = _validate(root)
    assert (
        "aguiar_gopinath_decision_rule_complete_recurrence_count_mismatch"
        in result["errors"]
    )


def test_aguiar_gopinath_decision_rule_complete_rejects_new_model_authority(
    tmp_path: Path,
) -> None:
    root = _decision_rule_complete_fixture(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["aguiar_gopinath_decision_rule_point_moment_comparison"][
        "new_execution_authorized"
    ] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "aguiar_gopinath_decision_rule_complete_state_mismatch" in result["errors"]
