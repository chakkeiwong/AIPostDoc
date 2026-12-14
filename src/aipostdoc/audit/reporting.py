from __future__ import annotations

import json
import os
from pathlib import Path
import secrets
from typing import Any

from aipostdoc.audit.domain import WORKFLOW_ORDER, AuditContractError
from aipostdoc.audit.store import AuditRunStore, canonical_json_bytes


def build_run_report(store: AuditRunStore) -> dict[str, Any]:
    errors = store.validate()
    if errors:
        raise AuditContractError("run_report_store_invalid:" + ",".join(errors))
    manifest = store.manifest()
    state = store.state()
    artifacts = store.artifacts()
    if state["status"] != "closed":
        raise AuditContractError("run_report_requires_closed_state")
    expected_stages = [stage.value for stage in WORKFLOW_ORDER]
    if state["completed_stages"] != expected_stages:
        raise AuditContractError("run_report_stage_inventory_mismatch")
    stage_events = [
        event
        for event in store.events()
        if event.get("event_type") == "stage_result_committed"
    ]
    if [event["payload"].get("stage") for event in stage_events] != expected_stages:
        raise AuditContractError("run_report_transition_inventory_mismatch")
    stages = []
    for event in stage_events:
        result = event["payload"]["result"]
        stages.append(
            {
                "stage": event["payload"]["stage"],
                "request_id": event["request_id"],
                "adapter_id": result["adapter_id"],
                "status": result["status"],
                "artifact_ids": list(event["payload"]["artifact_ids"]),
                "vetoes": list(result["vetoes"]),
                "uncertainty": list(result["uncertainty"]),
                "nonclaims": list(result["nonclaims"]),
            }
        )
    vetoes = sorted({veto for row in stages for veto in row["vetoes"]})
    uncertainties = {item for row in stages for item in row["uncertainty"]}
    if any(row["stage"] == "reconstruction_decided" for row in stages):
        uncertainties.discard("candidate_ranking_not_yet_evaluated")
    evidence_classes = sorted({record.evidence_class.value for record in artifacts})
    fresh_computation = "fresh_computation" in evidence_classes
    if manifest["case_plugin"] == "manifest-recipe-v1":
        reconstruction = _artifact_payload(store, artifacts, "reconstruction_decision")
        validation_payload = _artifact_payload(store, artifacts, "validation_result")
        primary_criterion_passed = bool(reconstruction.get("primary_criterion_passed"))
        explanatory_check_ids = list(validation_payload.get("explanatory_check_ids", ()))
    else:
        primary_criterion_passed = True
        explanatory_check_ids = list(manifest["evidence_contract"].get("explanatory_diagnostics", ()))
    return {
        "schema_version": "audit_run_report.v1",
        "run_id": manifest["run_id"],
        "paper_id": manifest["paper_id"],
        "paper_title": manifest["paper_title"],
        "case_plugin": manifest["case_plugin"],
        "status": state["status"],
        "scientific_outcome": state["outcome"],
        "stage_count": len(stages),
        "stages": stages,
        "artifact_count": len(artifacts),
        "artifacts": [record.to_dict() for record in artifacts],
        "evidence_classes": evidence_classes,
        "producers": sorted({record.producer for record in artifacts}),
        "nonclaims": list(state["nonclaims"]),
        "run_manifest": {
            **dict(manifest.get("run_context", {})),
            "completed_at_utc": state.get("completed_at_utc"),
            "wall_time_seconds": state.get("wall_time_seconds"),
            "output_artifact_paths": [record.path for record in artifacts],
            "report_path": "report/run_report.json",
            "close_record_path": "report/close_record.md",
        },
        "decision_table": {
            "decision": state["outcome"],
            "primary_criterion_status": (
                "accepted" if primary_criterion_passed else "not_met"
            ),
            "veto_diagnostic_status": "passed" if not vetoes else "failed",
            "vetoes": vetoes,
            "main_uncertainty": sorted(uncertainties),
            "explanatory_diagnostics": explanatory_check_ids,
            "next_justified_action": (
                "inspect_reader_report_and_scope_followup"
                if fresh_computation
                else "human_scope_required_for_fresh_scientific_work"
            ),
            "not_concluded": list(state["nonclaims"]),
        },
        "ledgers": {
            "engineering": "event_state_artifact_validation_passed",
            "numerical": (
                "fresh_computation_passed_declared_vetoes"
                if fresh_computation and not vetoes
                else "scientific_blocker_preserved"
                if vetoes
                else "reviewed_existing_evidence_only_no_fresh_numerical_claim"
            ),
            "scientific": state["outcome"],
        },
    }


def write_run_report(store: AuditRunStore) -> dict[str, Path]:
    report = build_run_report(store)
    report_path = store.root / "report" / "run_report.json"
    close_path = store.root / "report" / "close_record.md"
    _atomic_write(report_path, canonical_json_bytes(report))
    close = "\n".join(
        (
            "# Audit-Replicate Close Record",
            "",
            f"Run: `{report['run_id']}`",
            f"Status: `{report['status']}`",
            f"Scientific outcome: `{report['scientific_outcome']}`",
            f"Evidence classes: `{', '.join(report['evidence_classes'])}`",
            f"Stage count: `{report['stage_count']}`",
            f"Artifact count: `{report['artifact_count']}`",
            "",
            "## Nonclaims",
            "",
            *(f"- `{item}`" for item in report["nonclaims"]),
            "",
            "This record is derived from validated run state, events, and artifacts.",
            "",
        )
    ).encode("utf-8")
    _atomic_write(close_path, close)
    final_outputs = {
        path.relative_to(store.root / "report").as_posix(): _sha256(path)
        for path in sorted((store.root / "report").rglob("*"))
        if path.is_file() and path.name != "final_integrity.json"
    }
    with store.locked():
        store.recover_materialized_state()
        state = store.state()
        bound = state.get("final_outputs")
        if bound is None:
            store.commit_event(
                expected_revision=state["revision"],
                event_type="final_outputs_committed",
                request_id=None,
                payload={"files": final_outputs},
                state_updates={"final_outputs": final_outputs},
            )
        elif bound != final_outputs:
            raise AuditContractError("final_output_regeneration_mismatch")
    integrity_path = store.root / "report" / "final_integrity.json"
    integrity = {
        "schema_version": "audit_final_integrity.v1",
        "run_id": report["run_id"],
        "files": final_outputs,
        "binding": "state_and_final_outputs_committed_event",
    }
    _atomic_write(integrity_path, canonical_json_bytes(integrity))
    return {
        "report": report_path,
        "close_record": close_path,
        "integrity": integrity_path,
    }


def validate_final_outputs(store: AuditRunStore) -> list[str]:
    state = store.state()
    if state.get("status") != "closed":
        return []
    integrity_path = store.root / "report" / "final_integrity.json"
    try:
        integrity = json.loads(integrity_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return ["final_integrity_missing_or_invalid"]
    if integrity.get("schema_version") != "audit_final_integrity.v1":
        return ["final_integrity_schema_invalid"]
    errors: list[str] = []
    expected_files = state.get("final_outputs")
    if not isinstance(expected_files, dict):
        return ["final_outputs_not_state_bound"]
    final_events = [
        event
        for event in store.events()
        if event.get("event_type") == "final_outputs_committed"
    ]
    if len(final_events) != 1 or final_events[0].get("payload", {}).get(
        "files"
    ) != expected_files:
        errors.append("final_outputs_event_binding_invalid")
    if integrity.get("files") != expected_files:
        errors.append("final_integrity_state_binding_mismatch")
    if integrity.get("binding") != "state_and_final_outputs_committed_event":
        errors.append("final_integrity_binding_invalid")
    for name, expected in expected_files.items():
        path = store.root / "report" / name
        if not path.is_file() or expected != _sha256(path):
            errors.append(f"final_output_content_mismatch:{name}")
    observed_names = {
        path.relative_to(store.root / "report").as_posix()
        for path in (store.root / "report").rglob("*")
        if path.is_file() and path.name != "final_integrity.json"
    }
    if observed_names != set(expected_files):
        errors.append("final_output_inventory_mismatch")
    return errors


def _artifact_payload(store: AuditRunStore, artifacts: list, role: str) -> dict[str, Any]:
    matches = [record for record in artifacts if record.role == role]
    if len(matches) != 1:
        raise AuditContractError(f"run_report_role_inventory_invalid:{role}")
    value = json.loads((store.root / matches[0].path).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise AuditContractError(f"run_report_role_payload_invalid:{role}")
    return value


def _sha256(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()


def _atomic_write(path: Path, value: bytes) -> None:
    temporary = path.with_name(f".{path.name}-{secrets.token_hex(6)}.tmp")
    with temporary.open("xb") as stream:
        stream.write(value)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)
