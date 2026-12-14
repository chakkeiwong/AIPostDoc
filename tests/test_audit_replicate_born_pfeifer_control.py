from __future__ import annotations

import importlib.util
import json
from copy import deepcopy
from pathlib import Path
import shutil


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = (
    REPO_ROOT
    / "docs/AIpostdoc/audit_replicate_controller/"
    "validate_audit_replicate_mission_control.py"
)


def _load_validator_module():
    spec = importlib.util.spec_from_file_location(
        "audit_replicate_born_pfeifer_validator", VALIDATOR_PATH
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


def _fixture_root(tmp_path: Path) -> Path:
    lane = "docs/AIpostdoc/audit_replicate_controller"
    for name in (
        "mission_control.md",
        "state.json",
        "milestones.json",
        "mission_gap_backlog.json",
        "mission_defect_backlog_2026_07_16.json",
        "mission_defect_backlog_milestone18_2026_07_16.json",
    ):
        _copy_file(tmp_path, f"{lane}/{name}")
    defects = _read_json(
        tmp_path / lane / "mission_defect_backlog_2026_07_16.json"
    )
    for defect in defects["defects"]:
        for relative in defect.get("closure_artifacts", []):
            _copy_file(tmp_path, relative)
    for relative in VALIDATOR.THIRD_CASE_GENERIC_INTAKE_REQUIRED_EVIDENCE:
        _copy_file(tmp_path, relative)
    _set_third_case_frontier(tmp_path)
    return tmp_path


def _validate(root: Path) -> dict:
    return VALIDATOR.validate_audit_replicate_mission_control(root)


def test_third_case_frontier_accepts_vertical_slice_completion_evidence(
    tmp_path: Path,
) -> None:
    result = _validate(_fixture_root(tmp_path))
    assert result["accepted"] is True, result["errors"]


def test_third_case_frontier_rejects_vertical_slice_result_tamper(
    tmp_path: Path,
) -> None:
    root = _fixture_root(tmp_path)
    result_path = root / VALIDATOR.GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_RESULT
    result_path.write_text(
        result_path.read_text(encoding="utf-8") + "\nTAMPERED\n",
        encoding="utf-8",
    )
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:third_case_generic_intake.milestone08_result"
        in result["errors"]
    )


def test_third_case_frontier_rejects_vertical_slice_plan_tamper(
    tmp_path: Path,
) -> None:
    root = _fixture_root(tmp_path)
    plan_path = root / VALIDATOR.GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_FRONTIER[
        "plan_file"
    ]
    plan_path.write_text(
        plan_path.read_text(encoding="utf-8") + "\n",
        encoding="utf-8",
    )
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:third_case_generic_intake.milestone08_plan"
        in result["errors"]
    )


def test_third_case_frontier_rejects_slice_verdict_drift(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["generic_reviewed_evidence_vertical_slice"]["verdict"] = "PRODUCT_READY"
    _write_json(state_path, state)
    result = _validate(root)
    assert "third_case_generic_intake_slice_state_mismatch" in result["errors"]


def test_third_case_frontier_rejects_active_plan_tamper(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    plan_path = root / VALIDATOR.THIRD_CASE_GENERIC_INTAKE_FRONTIER["plan_file"]
    plan_path.write_text(
        plan_path.read_text(encoding="utf-8") + "\nTAMPERED\n",
        encoding="utf-8",
    )
    result = _validate(root)
    assert (
        "frontier_path_sha256_mismatch:third_case_generic_intake.plan"
        in result["errors"]
    )


def test_third_case_frontier_rejects_runtime_reactivation(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    key = "born_pfeifer_table4_expansion_authorization"
    state[key]["execution_authorized"] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert f"third_case_generic_intake_execution_reactivated:{key}" in result["errors"]


def test_third_case_frontier_rejects_phase03b_reactivation(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["phase03b_authorization"]["execution_authorized"] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "third_case_generic_intake_phase03b_deferred_state_mismatch" in result[
        "errors"
    ]


def test_third_case_frontier_rejects_real_run_promotion(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["phase03b_authorization"]["real_run_promotion_authorized"] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "third_case_generic_intake_phase03b_deferred_state_mismatch" in result[
        "errors"
    ]


def test_third_case_frontier_rejects_model_execution_claim_in_slice_state(
    tmp_path: Path,
) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["generic_reviewed_evidence_vertical_slice"]["model_execution_performed"] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "third_case_generic_intake_slice_state_mismatch" in result["errors"]


def test_third_case_frontier_rejects_slice_status_drift(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["generic_reviewed_evidence_vertical_slice"]["status"] = "product_ready"
    _write_json(state_path, state)
    result = _validate(root)
    assert "third_case_generic_intake_slice_state_mismatch" in result["errors"]


def test_third_case_frontier_rejects_product_promotion_authority(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    state_path = root / "docs/AIpostdoc/audit_replicate_controller/state.json"
    state = _read_json(state_path)
    state["generic_reviewed_evidence_vertical_slice"]["product_promotion_authorized"] = True
    _write_json(state_path, state)
    result = _validate(root)
    assert "third_case_generic_intake_slice_state_mismatch" in result["errors"]
