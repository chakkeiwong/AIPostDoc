from __future__ import annotations

import hashlib
import os
from pathlib import Path
import subprocess
import sys
from typing import Any

from aipostdoc.audit_replicate_profiles import GENERIC_PROFILE_ID, ResolvedRunIdentity, resolve_initialization_profile

from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_FRONTIER_CLOSE_MANIFEST_SCHEMA_VERSION,
    AUDIT_REPLICATE_REVIEWED_EVIDENCE_CLOSE_SCHEMA_VERSION,
    AUDIT_REPLICATE_REVIEWED_EVIDENCE_RECEIPT_SCHEMA_VERSION,
    AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION,
    AUDIT_REPLICATE_REVIEWED_EVIDENCE_REQUEST_SCHEMA_VERSION,
    GENERIC_FRONTIER_CLOSE_GATE_ID,
    GENERIC_FRONTIER_EVIDENCE_PATH,
    GENERIC_FRONTIER_NODE_ID,
    REVIEWED_EVIDENCE_ADAPTER_ID,
    REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH,
    REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH,
    REVIEWED_EVIDENCE_CLOSE_PATH,
    REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH,
    REVIEWED_EVIDENCE_RECEIPTS_PATH,
    REVIEWED_EVIDENCE_REPLAY_FILES,
    REVIEWED_EVIDENCE_REPLAY_NONCLAIMS,
    REVIEWED_EVIDENCE_REQUEST_PATH,
    REVIEWED_EVIDENCE_TRANSACTION_FILENAME,
    REVIEWED_EVIDENCE_TRANSITIONS_PATH,
)


def run_reviewed_evidence_replay(
    output_dir: Path,
    *,
    paper_id: str,
    paper_title: str,
    package_manifest: Path,
    package_validation: Path,
    evidence_root: Path,
    adapter_id: str = REVIEWED_EVIDENCE_ADAPTER_ID,
    interrupt_after: str | None = None,
) -> dict[str, Any]:
    """Replay frozen reviewed evidence through controller-owned local transitions."""
    from aipostdoc.audit.legacy.initialization import _ensure_initialization_lock_parent
    from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
    if adapter_id != REVIEWED_EVIDENCE_ADAPTER_ID:
        return _reviewed_evidence_blocked(
            output_dir, [f"reviewed_evidence_unknown_adapter:{adapter_id}"]
        )
    if interrupt_after not in {None, "request", "adapter_receipt", "close"}:
        return _reviewed_evidence_blocked(
            output_dir, [f"reviewed_evidence_invalid_interrupt_after:{interrupt_after}"]
        )
    try:
        identity = resolve_initialization_profile(
            legacy_paper=None,
            profile_id=GENERIC_PROFILE_ID,
            paper_id=paper_id,
            paper_title=paper_title,
        )
    except ValueError as exc:
        return _reviewed_evidence_blocked(output_dir, [str(exc)])
    try:
        _ensure_initialization_lock_parent(output_dir)
        with _frontier_mutation_lock(output_dir):
            return _run_reviewed_evidence_replay_locked(
                output_dir,
                identity=identity,
                package_manifest=package_manifest,
                package_validation=package_validation,
                evidence_root=evidence_root,
                adapter_id=adapter_id,
                interrupt_after=interrupt_after,
            )
    except OSError as exc:
        return _reviewed_evidence_blocked(
            output_dir, [f"reviewed_evidence_replay_failed:{exc}"]
        )



def _run_reviewed_evidence_replay_locked(
    output_dir: Path,
    *,
    identity: ResolvedRunIdentity,
    package_manifest: Path,
    package_validation: Path,
    evidence_root: Path,
    adapter_id: str,
    interrupt_after: str | None,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.frontier_projection import _resolve_authority_identity
    from aipostdoc.audit.legacy.initialization import _generic_controller_state, _generic_run_manifest, _identity_fields, _initialize_generic_audit_replicate_run_locked
    from aipostdoc.audit.legacy.scheduler import _append_exact_jsonl_row
    from aipostdoc.audit.legacy.storage import _fsync_directory, _read_json, _write_json
    from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
    transaction_path = output_dir / REVIEWED_EVIDENCE_TRANSACTION_FILENAME
    if not output_dir.exists():
        init = _initialize_generic_audit_replicate_run_locked(
            output_dir, identity=identity
        )
        if not init["accepted"]:
            return _reviewed_evidence_blocked(output_dir, init["validation"]["errors"])
    current_identity, identity_errors = _resolve_authority_identity(output_dir)
    if identity_errors or current_identity is None:
        return _reviewed_evidence_blocked(output_dir, identity_errors)
    if _identity_fields(current_identity) != _identity_fields(identity):
        return _reviewed_evidence_blocked(
            output_dir, ["reviewed_evidence_replay_identity_mismatch"]
        )
    if not transaction_path.exists():
        close_errors = _ensure_generic_intake_frontier_closed(output_dir, identity)
        if close_errors:
            return _reviewed_evidence_blocked(output_dir, close_errors)

    request = _reviewed_evidence_request_payload(
        identity=identity,
        package_manifest=package_manifest,
        package_validation=package_validation,
        evidence_root=evidence_root,
        adapter_id=adapter_id,
    )
    request_errors = _validate_reviewed_evidence_request(request)
    if request_errors:
        return _reviewed_evidence_blocked(output_dir, request_errors)

    if transaction_path.exists():
        transaction = _read_json(transaction_path, [])
        if transaction.get("request") != request:
            return _reviewed_evidence_blocked(
                output_dir, ["reviewed_evidence_replay_transaction_request_mismatch"]
            )
        transaction_errors = _validate_reviewed_evidence_transaction(
            output_dir,
            transaction=transaction,
            request=request,
            identity=identity,
        )
        if transaction_errors:
            return _reviewed_evidence_blocked(output_dir, transaction_errors)
        request_path = output_dir / REVIEWED_EVIDENCE_REQUEST_PATH
        if not request_path.exists():
            _write_json(request_path, request)
    else:
        if _reviewed_evidence_replay_is_complete(output_dir):
            stored_request = _read_json(
                output_dir / REVIEWED_EVIDENCE_REQUEST_PATH, []
            )
            if stored_request != request:
                return _reviewed_evidence_blocked(
                    output_dir, ["reviewed_evidence_replay_completed_request_mismatch"]
                )
            return _reviewed_evidence_result(
                output_dir, validate_audit_replicate_run(output_dir)
            )
        transaction = {
            "schema_version": AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION,
            "stage": "prepared",
            "request": request,
        }
        _write_json(transaction_path, transaction)
        _write_json(output_dir / REVIEWED_EVIDENCE_REQUEST_PATH, request)

    if interrupt_after == "request" and transaction.get("stage") == "prepared":
        return _reviewed_evidence_interrupted(output_dir, "request")

    adapter_output_path = output_dir / REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH
    if transaction.get("stage") == "prepared":
        adapter_errors: list[str] = []
        if not adapter_output_path.exists():
            adapter_errors.extend(
                _dispatch_reviewed_evidence_adapter(
                    output_dir / REVIEWED_EVIDENCE_REQUEST_PATH,
                    adapter_output_path,
                    adapter_id=adapter_id,
                )
            )
        adapter_output = _read_json(adapter_output_path, adapter_errors)
        adapter_errors.extend(
            _validate_reviewed_evidence_adapter_output(adapter_output, request)
        )
        if adapter_errors:
            return _reviewed_evidence_blocked(output_dir, adapter_errors)
        receipt = _reviewed_evidence_receipt_payload(
            request=request, adapter_output=adapter_output
        )
        _append_exact_jsonl_row(
            output_dir / REVIEWED_EVIDENCE_RECEIPTS_PATH,
            receipt,
            id_field="receipt_id",
            row_label="reviewed_evidence_adapter_receipt",
        )
        transaction = {**transaction, "stage": "adapter_receipt_recorded"}
        _write_json(transaction_path, transaction)

    if (
        interrupt_after == "adapter_receipt"
        and transaction.get("stage") == "adapter_receipt_recorded"
    ):
        return _reviewed_evidence_interrupted(output_dir, "adapter_receipt")

    if transaction.get("stage") == "adapter_receipt_recorded":
        adapter_output = _read_json(adapter_output_path, [])
        controller_validation = _controller_validate_reviewed_evidence(
            request, adapter_output
        )
        if not controller_validation["accepted"]:
            return _reviewed_evidence_blocked(
                output_dir, controller_validation["errors"]
            )
        _write_json(
            output_dir / REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH,
            controller_validation,
        )
        for transition in _reviewed_evidence_transition_payloads(
            identity, request=request, controller_validation=controller_validation
        ):
            _append_exact_jsonl_row(
                output_dir / REVIEWED_EVIDENCE_TRANSITIONS_PATH,
                transition,
                id_field="transition_id",
                row_label="reviewed_evidence_transition",
            )
        _write_json(
            output_dir / REVIEWED_EVIDENCE_CLOSE_PATH,
            _reviewed_evidence_close_payload(
                identity,
                request=request,
                controller_validation=controller_validation,
            ),
        )
        _write_json(
            output_dir / REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH,
            _reviewed_evidence_close_manifest(output_dir, request=request),
        )
        _write_json(
            output_dir / "run_manifest.json",
            _generic_run_manifest(output_dir, identity, replay_request=request),
        )
        _write_json(
            output_dir / "controller_state.json",
            _generic_controller_state(output_dir, identity, replay_request=request),
        )
        transaction = {**transaction, "stage": "close_committed"}
        _write_json(transaction_path, transaction)

    if interrupt_after == "close" and transaction.get("stage") == "close_committed":
        return _reviewed_evidence_interrupted(output_dir, "close")

    validation = validate_audit_replicate_run(
        output_dir, _ignore_reviewed_evidence_transaction=True
    )
    if not validation["accepted"]:
        return _reviewed_evidence_blocked(output_dir, validation["errors"])
    transaction_path.unlink()
    _fsync_directory(output_dir)
    return _reviewed_evidence_result(output_dir, validate_audit_replicate_run(output_dir))



def _ensure_generic_intake_frontier_closed(
    run_dir: Path, identity: ResolvedRunIdentity
) -> list[str]:
    from aipostdoc.audit.legacy.frontier import _close_audit_replicate_frontier_node_locked
    from aipostdoc.audit.legacy.initialization import _generic_frontier_node_records
    from aipostdoc.audit.legacy.scheduler import inspect_audit_replicate_frontier_status
    from aipostdoc.audit.legacy.storage import _write_json
    frontier = inspect_audit_replicate_frontier_status(run_dir)
    if not frontier["accepted"]:
        return list(frontier["errors"])
    if GENERIC_FRONTIER_NODE_ID in frontier["summary"]["closed_node_ids"]:
        return []
    evidence = {
        "schema_version": "audit_replicate_generic_intake_close_evidence.v1",
        "node_id": GENERIC_FRONTIER_NODE_ID,
        "close_gate_id": GENERIC_FRONTIER_CLOSE_GATE_ID,
        "intake_contract_reviewed": True,
        "identity_scope_confirmed": True,
        "protected_boundaries_confirmed": True,
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
    }
    evidence_path = run_dir / GENERIC_FRONTIER_EVIDENCE_PATH
    _write_json(evidence_path, evidence)
    evidence_bytes = evidence_path.read_bytes()
    node = _generic_frontier_node_records(identity)[0]
    artifact = node["close_gate"]["required_artifacts"][0]
    manifest = {
        "schema_version": AUDIT_REPLICATE_FRONTIER_CLOSE_MANIFEST_SCHEMA_VERSION,
        "manifest_id": "generic_intake_scope_close_manifest_0001",
        "node_id": GENERIC_FRONTIER_NODE_ID,
        "close_gate_id": GENERIC_FRONTIER_CLOSE_GATE_ID,
        "artifacts": [
            {
                "role": artifact["role"],
                "path": GENERIC_FRONTIER_EVIDENCE_PATH,
                "expected_size_bytes": len(evidence_bytes),
                "expected_sha256": hashlib.sha256(evidence_bytes).hexdigest(),
                "validators": artifact["validators"],
            }
        ],
        "nonclaim_boundary": list(identity.profile.required_nonclaims),
    }
    manifest_path = "diagnostics/generic_intake_scope_close_manifest.json"
    _write_json(run_dir / manifest_path, manifest)
    result = _close_audit_replicate_frontier_node_locked(
        run_dir,
        node_id=GENERIC_FRONTIER_NODE_ID,
        evidence_manifest=manifest_path,
    )
    return [] if result["accepted"] else list(result["errors"])



def _reviewed_evidence_request_payload(
    *,
    identity: ResolvedRunIdentity,
    package_manifest: Path,
    package_validation: Path,
    evidence_root: Path,
    adapter_id: str,
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.initialization import _identity_fields
    declared_root = Path(os.path.abspath(evidence_root))
    root = declared_root.resolve()
    errors: list[str] = []
    if (
        declared_root.is_symlink()
        or _reviewed_evidence_path_has_symlink_component(declared_root)
        or not declared_root.is_dir()
    ):
        errors.append("reviewed_evidence_root_must_be_real_directory")
    resolved_paths: dict[str, Path] = {}
    hashes: dict[str, str | None] = {}
    for label, declared_path in (
        ("package_manifest", Path(os.path.abspath(package_manifest))),
        ("package_validation", Path(os.path.abspath(package_validation))),
    ):
        path = declared_path.resolve()
        resolved_paths[label] = path
        try:
            path.relative_to(root)
        except ValueError:
            errors.append(f"reviewed_evidence_{label}_outside_evidence_root")
        if (
            declared_path.is_symlink()
            or _reviewed_evidence_path_has_symlink_component(declared_path, root=root)
            or not path.is_file()
        ):
            errors.append(f"reviewed_evidence_{label}_must_be_regular_file")
            hashes[label] = None
        else:
            hashes[label] = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest_path = resolved_paths["package_manifest"]
    validation_path = resolved_paths["package_validation"]
    return {
        "schema_version": AUDIT_REPLICATE_REVIEWED_EVIDENCE_REQUEST_SCHEMA_VERSION,
        **_identity_fields(identity),
        "adapter_id": adapter_id,
        "evidence_class": "preexisting_reviewed_evidence_replay",
        "evidence_root": str(root),
        "package_manifest": str(manifest_path),
        "package_manifest_sha256": hashes["package_manifest"],
        "package_validation": str(validation_path),
        "package_validation_sha256": hashes["package_validation"],
        "request_errors": errors,
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _validate_reviewed_evidence_request(request: dict[str, Any]) -> list[str]:
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _is_sha256
    errors = list(request.get("request_errors", []))
    expected_fields = {
        "schema_version",
        "profile_id",
        "paper_id",
        "paper_title",
        "adapter_id",
        "evidence_class",
        "evidence_root",
        "package_manifest",
        "package_manifest_sha256",
        "package_validation",
        "package_validation_sha256",
        "request_errors",
        "nonclaim_boundary",
    }
    if set(request) != expected_fields:
        errors.append("reviewed_evidence_request_fields_mismatch")
    if request.get("schema_version") != AUDIT_REPLICATE_REVIEWED_EVIDENCE_REQUEST_SCHEMA_VERSION:
        errors.append("reviewed_evidence_request_bad_schema_version")
    if request.get("adapter_id") != REVIEWED_EVIDENCE_ADAPTER_ID:
        errors.append("reviewed_evidence_request_bad_adapter_id")
    if request.get("evidence_class") != "preexisting_reviewed_evidence_replay":
        errors.append("reviewed_evidence_request_bad_evidence_class")
    for field in ("package_manifest_sha256", "package_validation_sha256"):
        if not _is_sha256(request.get(field)):
            errors.append(f"reviewed_evidence_request_bad_hash:{field}")
    for field in ("evidence_root", "package_manifest", "package_validation"):
        value = request.get(field)
        if not isinstance(value, str) or not Path(value).is_absolute():
            errors.append(f"reviewed_evidence_request_bad_absolute_path:{field}")
    if request.get("request_errors") != []:
        errors.append("reviewed_evidence_request_contains_preflight_errors")
    if request.get("nonclaim_boundary") != list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS):
        errors.append("reviewed_evidence_request_nonclaims_mismatch")
    return _dedupe_errors(errors)



def _reviewed_evidence_path_has_symlink_component(
    path: Path, *, root: Path | None = None
) -> bool:
    absolute = Path(os.path.abspath(path))
    if root is None:
        current = Path(absolute.anchor)
        parts = absolute.parts[1:]
    else:
        try:
            relative = absolute.relative_to(root)
        except ValueError:
            return absolute.is_symlink()
        current = root
        parts = relative.parts
    for part in parts:
        current = current / part
        if current.is_symlink():
            return True
    return False



def _validate_reviewed_evidence_transaction(
    run_dir: Path,
    *,
    transaction: dict[str, Any],
    request: dict[str, Any],
    identity: ResolvedRunIdentity,
) -> list[str]:
    from aipostdoc.audit.legacy.storage import _dedupe_errors
    errors: list[str] = []
    expected_fields = {"schema_version", "stage", "request"}
    if set(transaction) != expected_fields:
        errors.append("reviewed_evidence_transaction_fields_mismatch")
    if transaction.get("schema_version") != AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION:
        errors.append("reviewed_evidence_transaction_bad_schema_version")
    stage = transaction.get("stage")
    if stage not in {"prepared", "adapter_receipt_recorded", "close_committed"}:
        errors.append("reviewed_evidence_transaction_bad_stage")
        return _dedupe_errors(errors)
    if transaction.get("request") != request:
        errors.append("reviewed_evidence_transaction_request_mismatch")

    request_path = run_dir / REVIEWED_EVIDENCE_REQUEST_PATH
    if request_path.exists() or request_path.is_symlink():
        _validate_exact_json_artifact(
            request_path,
            request,
            "reviewed_evidence_transaction_request_artifact",
            errors,
        )
    if stage == "prepared":
        _validate_reviewed_evidence_prepared_prefix(run_dir, request, errors)
        return _dedupe_errors(errors)

    adapter_output = _read_replay_json_artifact(
        run_dir / REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH,
        "reviewed_evidence_transaction_adapter_output",
        errors,
    )
    errors.extend(_validate_reviewed_evidence_adapter_output(adapter_output, request))
    expected_receipt = _reviewed_evidence_receipt_payload(
        request=request, adapter_output=adapter_output
    )
    _validate_exact_jsonl_artifact(
        run_dir / REVIEWED_EVIDENCE_RECEIPTS_PATH,
        [expected_receipt],
        "reviewed_evidence_transaction_receipts",
        errors,
    )
    controller_validation = _controller_validate_reviewed_evidence(
        request, adapter_output
    )
    errors.extend(controller_validation["errors"])
    expected_transitions = _reviewed_evidence_transition_payloads(
        identity,
        request=request,
        controller_validation=controller_validation,
    )
    expected_close = _reviewed_evidence_close_payload(
        identity,
        request=request,
        controller_validation=controller_validation,
    )
    _validate_reviewed_evidence_close_prefix(
        run_dir,
        identity=identity,
        request=request,
        controller_validation=controller_validation,
        expected_transitions=expected_transitions,
        expected_close=expected_close,
        require_complete=stage == "close_committed",
        errors=errors,
    )
    return _dedupe_errors(errors)



def _validate_reviewed_evidence_prepared_prefix(
    run_dir: Path, request: dict[str, Any], errors: list[str]
) -> None:
    adapter_path = run_dir / REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH
    receipt_path = run_dir / REVIEWED_EVIDENCE_RECEIPTS_PATH
    if adapter_path.exists() or adapter_path.is_symlink():
        adapter_output = _read_replay_json_artifact(
            adapter_path,
            "reviewed_evidence_transaction_prepared_adapter_output",
            errors,
        )
        errors.extend(_validate_reviewed_evidence_adapter_output(adapter_output, request))
        if receipt_path.exists() or receipt_path.is_symlink():
            _validate_exact_jsonl_artifact(
                receipt_path,
                [
                    _reviewed_evidence_receipt_payload(
                        request=request, adapter_output=adapter_output
                    )
                ],
                "reviewed_evidence_transaction_prepared_receipts",
                errors,
            )
    elif receipt_path.exists() or receipt_path.is_symlink():
        errors.append("reviewed_evidence_transaction_receipt_without_adapter_output")
    for relative in (
        REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH,
        REVIEWED_EVIDENCE_TRANSITIONS_PATH,
        REVIEWED_EVIDENCE_CLOSE_PATH,
        REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH,
    ):
        path = run_dir / relative
        if path.exists() or path.is_symlink():
            errors.append(f"reviewed_evidence_transaction_prepared_unexpected_artifact:{relative}")



def _validate_reviewed_evidence_close_prefix(
    run_dir: Path,
    *,
    identity: ResolvedRunIdentity,
    request: dict[str, Any],
    controller_validation: dict[str, Any],
    expected_transitions: list[dict[str, Any]],
    expected_close: dict[str, Any],
    require_complete: bool,
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.initialization import _generic_controller_state, _generic_run_manifest
    validation_path = run_dir / REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH
    transitions_path = run_dir / REVIEWED_EVIDENCE_TRANSITIONS_PATH
    close_path = run_dir / REVIEWED_EVIDENCE_CLOSE_PATH
    close_manifest_path = run_dir / REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH
    expected_manifest = _generic_run_manifest(
        run_dir, identity, replay_request=request
    )
    expected_state = _generic_controller_state(
        run_dir, identity, replay_request=request
    )
    initial_manifest = _generic_run_manifest(run_dir, identity)
    initial_state = _generic_controller_state(run_dir, identity)

    validation_exists = validation_path.exists() or validation_path.is_symlink()
    transitions_exists = transitions_path.exists() or transitions_path.is_symlink()
    close_exists = close_path.exists() or close_path.is_symlink()
    close_manifest_exists = close_manifest_path.exists() or close_manifest_path.is_symlink()

    if validation_exists:
        _validate_exact_json_artifact(
            validation_path,
            controller_validation,
            "reviewed_evidence_transaction_controller_validation",
            errors,
        )
    elif require_complete:
        errors.append("reviewed_evidence_transaction_controller_validation_missing")

    observed_transitions: list[dict[str, Any]] = []
    if transitions_exists:
        observed_transitions = _read_replay_jsonl_artifact(
            transitions_path,
            "reviewed_evidence_transaction_transitions",
            errors,
        )
        if observed_transitions != expected_transitions[: len(observed_transitions)]:
            errors.append("reviewed_evidence_transaction_transition_prefix_mismatch")
        if len(observed_transitions) > len(expected_transitions):
            errors.append("reviewed_evidence_transaction_too_many_transitions")
    elif require_complete:
        errors.append("reviewed_evidence_transaction_transitions_missing")

    transitions_complete = observed_transitions == expected_transitions
    if close_exists:
        if not transitions_complete:
            errors.append("reviewed_evidence_transaction_close_before_transitions")
        _validate_exact_json_artifact(
            close_path,
            expected_close,
            "reviewed_evidence_transaction_close",
            errors,
        )
    elif require_complete:
        errors.append("reviewed_evidence_transaction_close_missing")

    if close_manifest_exists:
        if not close_exists:
            errors.append("reviewed_evidence_transaction_close_manifest_before_close")
        else:
            _validate_reviewed_evidence_close_manifest_artifact(
                run_dir,
                request=request,
                label="reviewed_evidence_transaction_close_manifest",
                errors=errors,
            )
    elif require_complete:
        errors.append("reviewed_evidence_transaction_close_manifest_missing")

    manifest = _read_replay_json_artifact(
        run_dir / "run_manifest.json",
        "reviewed_evidence_transaction_run_manifest",
        errors,
    )
    state = _read_replay_json_artifact(
        run_dir / "controller_state.json",
        "reviewed_evidence_transaction_controller_state",
        errors,
    )
    allowed_manifests = [expected_manifest] if require_complete else [initial_manifest, expected_manifest]
    allowed_states = [expected_state] if require_complete else [initial_state, expected_state]
    if manifest not in allowed_manifests:
        errors.append("reviewed_evidence_transaction_run_manifest_prefix_mismatch")
    if state not in allowed_states:
        errors.append("reviewed_evidence_transaction_controller_state_prefix_mismatch")
    if not close_manifest_exists and (manifest == expected_manifest or state == expected_state):
        errors.append("reviewed_evidence_transaction_final_state_before_close_manifest")
    if manifest == initial_manifest and state == expected_state:
        errors.append("reviewed_evidence_transaction_state_advanced_before_manifest")



def _read_replay_json_artifact(
    path: Path, label: str, errors: list[str]
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _read_json
    if path.is_symlink() or not path.is_file():
        errors.append(f"{label}_must_be_regular_file")
        return {}
    read_errors: list[str] = []
    payload = _read_json(path, read_errors)
    errors.extend(f"{label}:{error}" for error in read_errors)
    return payload



def _read_replay_jsonl_artifact(
    path: Path, label: str, errors: list[str]
) -> list[dict[str, Any]]:
    from aipostdoc.audit.legacy.storage import _read_jsonl
    if path.is_symlink() or not path.is_file():
        errors.append(f"{label}_must_be_regular_file")
        return []
    read_errors: list[str] = []
    payload = _read_jsonl(path, read_errors)
    errors.extend(f"{label}:{error}" for error in read_errors)
    return payload



def _validate_exact_json_artifact(
    path: Path,
    expected: dict[str, Any],
    label: str,
    errors: list[str],
) -> None:
    observed = _read_replay_json_artifact(path, label, errors)
    if observed != expected:
        errors.append(f"{label}_mismatch")



def _validate_exact_jsonl_artifact(
    path: Path,
    expected: list[dict[str, Any]],
    label: str,
    errors: list[str],
) -> None:
    observed = _read_replay_jsonl_artifact(path, label, errors)
    if observed != expected:
        errors.append(f"{label}_mismatch")



def _dispatch_reviewed_evidence_adapter(
    request_path: Path, output_path: Path, *, adapter_id: str
) -> list[str]:
    command = [
        sys.executable,
        str(
            Path(__file__).resolve().parents[2]
            / "audit_replicate_reviewed_evidence_adapter.py"
        ),
        "--adapter-id",
        adapter_id,
        "--request",
        str(request_path),
        "--output",
        str(output_path),
    ]
    completed = subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
        env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1", "PYTHONDONTWRITEBYTECODE": "1"},
    )
    errors: list[str] = []
    if completed.returncode != 0:
        errors.append(f"reviewed_evidence_adapter_exit_nonzero:{completed.returncode}")
    if not output_path.is_file():
        errors.append("reviewed_evidence_adapter_output_missing")
    return errors



def _validate_reviewed_evidence_adapter_output(
    payload: dict[str, Any], request: dict[str, Any]
) -> list[str]:
    errors: list[str] = []
    expected_fields = {
        "schema_version",
        "adapter_id",
        "evidence_class",
        "package_id",
        "package_schema_version",
        "package_scientific_status",
        "package_nonclaims",
        "package_file_count",
        "package_roles",
        "validation_schema_version",
        "validation_accepted_observation",
        "validation_scientific_status",
        "non_authoritative",
    }
    if set(payload) != expected_fields:
        errors.append("reviewed_evidence_adapter_output_fields_mismatch")
    if payload.get("schema_version") != "audit_replicate_reviewed_package_observation.v1":
        errors.append("reviewed_evidence_adapter_output_bad_schema_version")
    if payload.get("adapter_id") != request.get("adapter_id"):
        errors.append("reviewed_evidence_adapter_output_adapter_mismatch")
    if payload.get("evidence_class") != request.get("evidence_class"):
        errors.append("reviewed_evidence_adapter_output_evidence_class_mismatch")
    if payload.get("non_authoritative") is not True:
        errors.append("reviewed_evidence_adapter_output_claims_authority")
    if not isinstance(payload.get("package_id"), str) or not payload.get("package_id"):
        errors.append("reviewed_evidence_adapter_output_missing_package_id")
    if not isinstance(payload.get("package_roles"), list):
        errors.append("reviewed_evidence_adapter_output_roles_not_list")
    return errors



def _reviewed_evidence_receipt_payload(
    *, request: dict[str, Any], adapter_output: dict[str, Any]
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _json_bytes
    return {
        "schema_version": AUDIT_REPLICATE_REVIEWED_EVIDENCE_RECEIPT_SCHEMA_VERSION,
        "receipt_id": "reviewed_evidence_adapter_receipt_0001",
        "adapter_id": request["adapter_id"],
        "evidence_class": request["evidence_class"],
        "request_sha256": hashlib.sha256(_json_bytes(request)).hexdigest(),
        "adapter_output_sha256": hashlib.sha256(_json_bytes(adapter_output)).hexdigest(),
        "non_authoritative": True,
        "controller_transition_authority": False,
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _controller_validate_reviewed_evidence(
    request: dict[str, Any], adapter_output: dict[str, Any]
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _dedupe_errors, _is_sha256, _read_json
    from aipostdoc.audit.legacy.validation import _safe_run_relative_file_token
    errors = _validate_reviewed_evidence_adapter_output(adapter_output, request)
    root = Path(request["evidence_root"])
    manifest_path = Path(request["package_manifest"])
    validation_path = Path(request["package_validation"])
    if root.is_symlink() or not root.is_dir():
        errors.append("reviewed_evidence_root_must_be_real_directory")
    for label, path, expected_hash in (
        ("manifest", manifest_path, request["package_manifest_sha256"]),
        ("validation", validation_path, request["package_validation_sha256"]),
    ):
        try:
            path.resolve().relative_to(root)
        except ValueError:
            errors.append(f"reviewed_evidence_{label}_path_escape")
            continue
        if (
            path.is_symlink()
            or _reviewed_evidence_path_has_symlink_component(path, root=root)
            or not path.is_file()
        ):
            errors.append(f"reviewed_evidence_{label}_must_be_regular_file")
            continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected_hash:
            errors.append(f"reviewed_evidence_{label}_hash_drift")
    manifest = _read_json(manifest_path, errors)
    validation = _read_json(validation_path, errors)
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        errors.append("reviewed_evidence_manifest_files_missing")
        files = []
    required_roles = {
        "corpus_manifest",
        "technical_reading",
        "source_code_alignment",
        "package_readme",
        "report_pdf",
        "package_verifier",
        "reader_readback",
    }
    observed_roles: set[str] = set()
    file_results: list[dict[str, Any]] = []
    seen_paths: set[str] = set()
    for index, row in enumerate(files, start=1):
        if not isinstance(row, dict):
            errors.append(f"reviewed_evidence_manifest_row_not_object:{index}")
            continue
        relative = row.get("path")
        role = row.get("role")
        expected_hash = row.get("sha256")
        safe_relative = _safe_run_relative_file_token(relative)
        if safe_relative is None or safe_relative in seen_paths:
            errors.append(f"reviewed_evidence_manifest_bad_or_duplicate_path:{index}")
            continue
        relative = safe_relative
        seen_paths.add(relative)
        if not isinstance(role, str) or not role:
            errors.append(f"reviewed_evidence_manifest_bad_role:{index}")
        else:
            observed_roles.add(role)
        if not _is_sha256(expected_hash):
            errors.append(f"reviewed_evidence_manifest_bad_sha256:{index}")
            continue
        path = root / relative
        try:
            path.resolve().relative_to(root)
        except ValueError:
            errors.append(f"reviewed_evidence_manifest_path_escape:{index}")
            continue
        if (
            path.is_symlink()
            or _reviewed_evidence_path_has_symlink_component(path, root=root)
            or not path.is_file()
        ):
            errors.append(f"reviewed_evidence_manifest_file_missing_or_nonregular:{index}")
            continue
        actual_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual_hash != expected_hash:
            errors.append(f"reviewed_evidence_manifest_file_hash_mismatch:{index}")
        file_results.append(
            {"path": relative, "role": role, "sha256": actual_hash, "matched": actual_hash == expected_hash}
        )
    missing_roles = sorted(required_roles - observed_roles)
    if missing_roles:
        errors.append("reviewed_evidence_manifest_missing_roles:" + ",".join(missing_roles))
    for field in ("schema_version", "package_id", "scientific_status"):
        if not isinstance(manifest.get(field), str) or not manifest.get(field):
            errors.append(f"reviewed_evidence_manifest_missing_field:{field}")
    manifest_nonclaims = manifest.get("nonclaims")
    if not isinstance(manifest_nonclaims, list):
        errors.append("reviewed_evidence_manifest_nonclaims_not_list")
        manifest_nonclaims = []
    if "product_readiness" not in manifest_nonclaims:
        errors.append("reviewed_evidence_manifest_missing_product_nonclaim")
    if validation.get("accepted") is not True or validation.get("errors") != []:
        errors.append("reviewed_evidence_package_validation_not_accepted")
    if not isinstance(validation.get("schema_version"), str):
        errors.append("reviewed_evidence_validation_missing_schema_version")
    if "product readiness" not in str(validation.get("nonclaim", "")).lower():
        errors.append("reviewed_evidence_validation_missing_product_nonclaim")
    observed_expected = {
        "package_id": manifest.get("package_id"),
        "package_schema_version": manifest.get("schema_version"),
        "package_scientific_status": manifest.get("scientific_status"),
        "package_nonclaims": manifest.get("nonclaims"),
        "package_file_count": len(files),
        "package_roles": sorted(observed_roles),
        "validation_schema_version": validation.get("schema_version"),
        "validation_accepted_observation": validation.get("accepted"),
        "validation_scientific_status": validation.get("scientific_status"),
    }
    for field, expected in observed_expected.items():
        if adapter_output.get(field) != expected:
            errors.append(f"reviewed_evidence_adapter_observation_mismatch:{field}")
    return {
        "schema_version": "audit_replicate_reviewed_evidence_controller_validation.v1",
        "accepted": not errors,
        "errors": _dedupe_errors(errors),
        "controller_recomputed_file_count": len(file_results),
        "required_roles": sorted(required_roles),
        "observed_roles": sorted(observed_roles),
        "all_manifest_hashes_match": bool(file_results) and all(row["matched"] for row in file_results),
        "package_id": manifest.get("package_id"),
        "preexisting_scientific_status": manifest.get("scientific_status"),
        "evidence_class": request["evidence_class"],
        "model_execution_performed": False,
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _reviewed_evidence_transition_payloads(
    identity: ResolvedRunIdentity,
    *,
    request: dict[str, Any],
    controller_validation: dict[str, Any],
) -> list[dict[str, Any]]:
    from aipostdoc.audit.legacy.initialization import _identity_fields
    from aipostdoc.audit.legacy.storage import _json_bytes
    phases = (
        "local_package_identity_bound",
        "adapter_observation_received_non_authoritative",
        "controller_manifest_hashes_recomputed",
        "preexisting_package_validation_replayed",
        "limited_replay_close_emitted",
    )
    return [
        {
            "schema_version": "audit_replicate_reviewed_evidence_transition.v1",
            "transition_id": f"reviewed_evidence_transition_{index:04d}",
            **_identity_fields(identity),
            "phase": phase,
            "status": "accepted_replay_evidence_only",
            "package_id": controller_validation["package_id"],
            "request_sha256": hashlib.sha256(_json_bytes(request)).hexdigest(),
            "controller_owned": True,
            "scientific_gate": False,
            "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
        }
        for index, phase in enumerate(phases, start=1)
    ]



def _reviewed_evidence_close_payload(
    identity: ResolvedRunIdentity,
    *,
    request: dict[str, Any],
    controller_validation: dict[str, Any],
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.initialization import _identity_fields
    return {
        "schema_version": AUDIT_REPLICATE_REVIEWED_EVIDENCE_CLOSE_SCHEMA_VERSION,
        **_identity_fields(identity),
        "verdict": "REVIEWED_EVIDENCE_REPLAY_ACCEPTED_WITH_LIMITS",
        "evidence_class": request["evidence_class"],
        "package_id": controller_validation["package_id"],
        "preexisting_scientific_status": controller_validation["preexisting_scientific_status"],
        "controller_scientific_status": "not_established_by_replay",
        "report_status": "preexisting_report_bound_not_controller_authored",
        "model_execution_performed": False,
        "product_readiness": False,
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _reviewed_evidence_close_manifest(
    run_dir: Path, *, request: dict[str, Any]
) -> dict[str, Any]:
    paths = (
        REVIEWED_EVIDENCE_REQUEST_PATH,
        REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH,
        REVIEWED_EVIDENCE_RECEIPTS_PATH,
        REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH,
        REVIEWED_EVIDENCE_TRANSITIONS_PATH,
        REVIEWED_EVIDENCE_CLOSE_PATH,
    )
    return {
        "schema_version": "audit_replicate_reviewed_evidence_close_manifest.v1",
        "evidence_class": request["evidence_class"],
        "artifacts": [
            {
                "path": relative,
                "size_bytes": (run_dir / relative).stat().st_size,
                "sha256": hashlib.sha256((run_dir / relative).read_bytes()).hexdigest(),
            }
            for relative in paths
        ],
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _reviewed_evidence_replay_is_complete(run_dir: Path) -> bool:
    return all((run_dir / relative).is_file() for relative in REVIEWED_EVIDENCE_REPLAY_FILES)



def _reviewed_evidence_interrupted(run_dir: Path, stage: str) -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION,
        "operation": "reviewed_evidence_replay",
        "artifact": str(run_dir),
        "status": "interrupted_replay_state_preserved",
        "accepted": False,
        "interrupted_after": stage,
        "resume_required": True,
        "errors": ["reviewed_evidence_replay_interrupted_for_test"],
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _reviewed_evidence_blocked(run_dir: Path, errors: list[str]) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _dedupe_errors
    return {
        "schema_version": AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION,
        "operation": "reviewed_evidence_replay",
        "artifact": str(run_dir),
        "status": "blocked",
        "accepted": False,
        "errors": _dedupe_errors(errors),
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _reviewed_evidence_result(
    run_dir: Path, validation: dict[str, Any]
) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _read_json, _read_jsonl
    close = _read_json(run_dir / REVIEWED_EVIDENCE_CLOSE_PATH, [])
    receipts = _read_jsonl(run_dir / REVIEWED_EVIDENCE_RECEIPTS_PATH, [])
    transitions = _read_jsonl(run_dir / REVIEWED_EVIDENCE_TRANSITIONS_PATH, [])
    return {
        "schema_version": AUDIT_REPLICATE_REVIEWED_EVIDENCE_REPLAY_SCHEMA_VERSION,
        "operation": "reviewed_evidence_replay",
        "artifact": str(run_dir),
        "status": "accepted" if validation["accepted"] else "blocked",
        "accepted": validation["accepted"],
        "verdict": close.get("verdict"),
        "adapter_receipt_count": len(receipts),
        "transition_count": len(transitions),
        "model_execution_performed": False,
        "validation": validation,
        "errors": validation["errors"],
        "nonclaim_boundary": list(REVIEWED_EVIDENCE_REPLAY_NONCLAIMS),
    }



def _validate_reviewed_evidence_replay_artifacts(
    run_dir: Path,
    identity: ResolvedRunIdentity,
    request: dict[str, Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_identity_fields
    request_errors = _validate_reviewed_evidence_request(request)
    errors.extend(request_errors)
    _validate_identity_fields(request, identity, "reviewed_evidence_request", errors)
    _validate_exact_json_artifact(
        run_dir / REVIEWED_EVIDENCE_REQUEST_PATH,
        request,
        "reviewed_evidence_request_artifact",
        errors,
    )

    adapter_output = _read_replay_json_artifact(
        run_dir / REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH,
        "reviewed_evidence_adapter_output_artifact",
        errors,
    )
    errors.extend(_validate_reviewed_evidence_adapter_output(adapter_output, request))
    receipt = _reviewed_evidence_receipt_payload(
        request=request, adapter_output=adapter_output
    )
    _validate_exact_jsonl_artifact(
        run_dir / REVIEWED_EVIDENCE_RECEIPTS_PATH,
        [receipt],
        "reviewed_evidence_adapter_receipts_artifact",
        errors,
    )

    controller_validation = _controller_validate_reviewed_evidence(
        request, adapter_output
    )
    errors.extend(controller_validation["errors"])
    if controller_validation.get("accepted") is not True:
        errors.append("reviewed_evidence_controller_validation_not_accepted")
    if controller_validation.get("all_manifest_hashes_match") is not True:
        errors.append("reviewed_evidence_controller_hash_validation_not_complete")
    _validate_exact_json_artifact(
        run_dir / REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH,
        controller_validation,
        "reviewed_evidence_controller_validation_artifact",
        errors,
    )

    transitions = _reviewed_evidence_transition_payloads(
        identity,
        request=request,
        controller_validation=controller_validation,
    )
    _validate_exact_jsonl_artifact(
        run_dir / REVIEWED_EVIDENCE_TRANSITIONS_PATH,
        transitions,
        "reviewed_evidence_transitions_artifact",
        errors,
    )
    close = _reviewed_evidence_close_payload(
        identity,
        request=request,
        controller_validation=controller_validation,
    )
    _validate_exact_json_artifact(
        run_dir / REVIEWED_EVIDENCE_CLOSE_PATH,
        close,
        "reviewed_evidence_close_artifact",
        errors,
    )
    _validate_reviewed_evidence_close_manifest_artifact(
        run_dir,
        request=request,
        label="reviewed_evidence_close_manifest_artifact",
        errors=errors,
    )
    if close.get("controller_scientific_status") != "not_established_by_replay":
        errors.append("reviewed_evidence_close_scientific_status_overclaim")
    if close.get("report_status") != "preexisting_report_bound_not_controller_authored":
        errors.append("reviewed_evidence_close_report_status_overclaim")
    if close.get("product_readiness") is not False:
        errors.append("reviewed_evidence_close_product_readiness_overclaim")
    if close.get("model_execution_performed") is not False:
        errors.append("reviewed_evidence_close_model_execution_mismatch")



def _validate_reviewed_evidence_close_manifest_artifact(
    run_dir: Path,
    *,
    request: dict[str, Any],
    label: str,
    errors: list[str],
) -> None:
    source_paths = (
        REVIEWED_EVIDENCE_REQUEST_PATH,
        REVIEWED_EVIDENCE_ADAPTER_OUTPUT_PATH,
        REVIEWED_EVIDENCE_RECEIPTS_PATH,
        REVIEWED_EVIDENCE_CONTROLLER_VALIDATION_PATH,
        REVIEWED_EVIDENCE_TRANSITIONS_PATH,
        REVIEWED_EVIDENCE_CLOSE_PATH,
    )
    missing = [
        relative
        for relative in source_paths
        if (run_dir / relative).is_symlink() or not (run_dir / relative).is_file()
    ]
    if missing:
        errors.extend(
            f"{label}_source_missing_or_nonregular:{relative}"
            for relative in missing
        )
        return
    _validate_exact_json_artifact(
        run_dir / REVIEWED_EVIDENCE_CLOSE_MANIFEST_PATH,
        _reviewed_evidence_close_manifest(run_dir, request=request),
        label,
        errors,
    )



__all__ = (
    "run_reviewed_evidence_replay",
    "_run_reviewed_evidence_replay_locked",
    "_ensure_generic_intake_frontier_closed",
    "_reviewed_evidence_request_payload",
    "_validate_reviewed_evidence_request",
    "_reviewed_evidence_path_has_symlink_component",
    "_validate_reviewed_evidence_transaction",
    "_validate_reviewed_evidence_prepared_prefix",
    "_validate_reviewed_evidence_close_prefix",
    "_read_replay_json_artifact",
    "_read_replay_jsonl_artifact",
    "_validate_exact_json_artifact",
    "_validate_exact_jsonl_artifact",
    "_dispatch_reviewed_evidence_adapter",
    "_validate_reviewed_evidence_adapter_output",
    "_reviewed_evidence_receipt_payload",
    "_controller_validate_reviewed_evidence",
    "_reviewed_evidence_transition_payloads",
    "_reviewed_evidence_close_payload",
    "_reviewed_evidence_close_manifest",
    "_reviewed_evidence_replay_is_complete",
    "_reviewed_evidence_interrupted",
    "_reviewed_evidence_blocked",
    "_reviewed_evidence_result",
    "_validate_reviewed_evidence_replay_artifacts",
    "_validate_reviewed_evidence_close_manifest_artifact",
)
