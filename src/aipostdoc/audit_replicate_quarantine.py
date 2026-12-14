from __future__ import annotations

import base64
from contextlib import contextmanager
import ctypes
from dataclasses import dataclass
import errno
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import time
from typing import Any, Iterator

from aipostdoc.audit.legacy.scheduler import (
    inspect_audit_replicate_frontier_status,
    inspect_audit_replicate_scheduler_next,
)
from aipostdoc.audit.legacy.status import inspect_audit_replicate_status
from aipostdoc.audit.legacy.storage import _frontier_mutation_lock
from aipostdoc.audit.legacy.validation import validate_audit_replicate_run
from aipostdoc.audit.legacy.writers import check_audit_replicate_action
from aipostdoc.audit_replicate_profiles import resolve_run_profile


QUARANTINE_MANIFEST_SCHEMA_VERSION = "audit_replicate_quarantine_manifest.v1"
QUARANTINE_OPERATION_SCHEMA_VERSION = "audit_replicate_quarantine_operation.v1"
QUARANTINE_FINALIZATION_SCHEMA_VERSION = "audit_replicate_quarantine_finalization.v1"
WORKER_OUTPUT_ENVELOPE_SCHEMA_VERSION = "audit_replicate_worker_output_envelope.v1"
WORKER_OUTPUT_RECEIPT_SCHEMA_VERSION = "audit_replicate_worker_output_receipt.v1"
FRONTIER_NODE_PROPOSAL_SCHEMA_VERSION = "audit_replicate_frontier_node_proposal.v1"
QUARANTINE_INGEST_RESULT_SCHEMA_VERSION = "audit_replicate_quarantine_ingest_result.v1"
QUARANTINE_PROJECTION_SCHEMA_VERSION = "audit_replicate_quarantine_projection.v1"

MAXIMUM_INPUT_BYTES = 1_048_576
MAXIMUM_JSON_NESTING_DEPTH = 16
MAXIMUM_TOTAL_JSON_NODES = 4096
MAXIMUM_OBJECT_MEMBERS = 256
MAXIMUM_ARRAY_ELEMENTS = 64
MAXIMUM_PROPOSALS = 32
MAXIMUM_STRING_UTF8_BYTES = 4096
MAXIMUM_TITLE_UTF8_BYTES = 256
MAXIMUM_REFERENCE_COUNT = 16
MAXIMUM_REFERENCE_UTF8_BYTES = 512
MAXIMUM_REJECTION_REASONS = 32
MAXIMUM_FINALIZED_OPERATIONS = 1024
MAXIMUM_QUARANTINE_BYTES = 1_073_741_824
LOCK_WAIT_SECONDS = 30.0
RECOVERY_ATTEMPTS_PER_INVOCATION = 1
FILE_MODE = 0o600
DIRECTORY_MODE = 0o700

IDENTIFIER_PATTERN = r"^[a-z][a-z0-9_.-]{0,127}$"

ENVELOPE_NONCLAIMS = (
    "untrusted_worker_output",
    "not_run_authority",
    "not_scientific_truth",
    "not_true_blocker",
    "not_review_acceptance",
    "not_protected_authorization",
    "not_frontier_or_scheduler_state",
)

CONTROLLER_NONCLAIMS = ENVELOPE_NONCLAIMS + (
    "not_worker_execution_evidence",
    "not_definition_or_transition_state",
    "not_scheduler_or_stop_state",
    "not_coherent_history_rewrite_or_rollback_resistant_without_external_head",
)

PROPOSAL_CLASSES = (
    "safe_task",
    "evidence_gap",
    "protected_action_request",
    "review_pending",
    "blocker_candidate",
    "candidate_branch",
)

AUTHORITY_SNAPSHOT_PATHS = (
    "run_manifest.json",
    "controller_state.json",
    "frontier_node_ledger.jsonl",
    "frontier_definition_anchor.json",
    "frontier_transition_ledger.jsonl",
    "frontier_migration_ledger.jsonl",
    "controller_state_machine.json",
    "scheduler_progress_ledger.jsonl",
    "scheduler_heartbeat.jsonl",
    "stop_checks.jsonl",
    "protected_actions.json",
    "authorization_records.jsonl",
)

REJECTION_CODES = (
    "input_not_regular_file",
    "input_symlink_forbidden",
    "input_special_file_forbidden",
    "input_too_large",
    "input_invalid_utf8",
    "input_bom_forbidden",
    "input_duplicate_json_key",
    "input_json_limit_exceeded",
    "input_not_json",
    "input_json_root_not_object",
    "envelope_field_set_mismatch",
    "envelope_schema_version_mismatch",
    "worker_output_id_invalid",
    "producer_claim_invalid",
    "run_binding_field_set_mismatch",
    "run_binding_mismatch",
    "payload_class_mismatch",
    "nonclaims_mismatch",
    "proposals_invalid",
    "proposal_field_set_mismatch",
    "proposal_class_unknown",
    "proposal_value_invalid",
    "proposal_reserved_field",
    "evidence_ref_invalid",
    "conflicting_worker_output_id",
    "quarantine_capacity_exceeded",
    "quarantine_lock_timeout",
)

RECORDED_DISPOSITIONS = (
    "blocked_untyped_worker_output",
    "blocked_invalid_structured_envelope",
    "accepted_quarantined_structured_output",
)

NO_WRITE_DISPOSITIONS = (
    "unsafe_input_rejected_no_write",
    "conflicting_worker_output_id_rejected_no_write",
    "quarantine_capacity_rejected_no_write",
    "quarantine_lock_timeout_no_write",
)

LIMITS = {
    "maximum_input_bytes": MAXIMUM_INPUT_BYTES,
    "encoding": "UTF-8_strict_no_BOM",
    "maximum_json_nesting_depth": MAXIMUM_JSON_NESTING_DEPTH,
    "maximum_total_json_nodes": MAXIMUM_TOTAL_JSON_NODES,
    "maximum_object_members": MAXIMUM_OBJECT_MEMBERS,
    "maximum_array_elements": MAXIMUM_ARRAY_ELEMENTS,
    "maximum_proposals": MAXIMUM_PROPOSALS,
    "maximum_string_utf8_bytes": MAXIMUM_STRING_UTF8_BYTES,
    "maximum_title_utf8_bytes": MAXIMUM_TITLE_UTF8_BYTES,
    "maximum_reference_count": MAXIMUM_REFERENCE_COUNT,
    "maximum_reference_utf8_bytes": MAXIMUM_REFERENCE_UTF8_BYTES,
    "maximum_rejection_reasons": MAXIMUM_REJECTION_REASONS,
    "maximum_finalized_operations": MAXIMUM_FINALIZED_OPERATIONS,
    "maximum_quarantine_bytes": MAXIMUM_QUARANTINE_BYTES,
    "lock_wait_seconds": 30,
    "recovery_attempts_per_invocation": RECOVERY_ATTEMPTS_PER_INVOCATION,
    "identifier_regex": IDENTIFIER_PATTERN,
    "file_mode": "0600",
    "directory_mode": "0700",
}

MANIFEST_FIELDS = frozenset(
    {
        "schema_version",
        "manifest_id",
        "run_basename",
        "run_binding",
        "authority_snapshot",
        "authority_snapshot_sha256",
        "run_tree_manifest",
        "run_tree_manifest_sha256",
        "limits",
        "proposal_classes",
        "nonclaims",
    }
)

OPERATION_FIELDS = frozenset(
    {
        "schema_version",
        "operation_id",
        "manifest_id",
        "manifest_sha256",
        "prior_finalization_id",
        "prior_finalization_sha256",
        "live_binding_hash",
        "worker_output_id",
        "payload_sha256",
        "payload_size_bytes",
        "payload_base64",
        "payload_relative_path",
        "disposition",
        "rejection_reasons",
        "receipt_row",
        "proposal_rows",
        "pre_receipt_ledger",
        "post_receipt_ledger",
        "pre_proposal_ledger",
        "post_proposal_ledger",
        "verified_run_comparator_hash",
        "verified_authority_outputs_sha256",
        "recovery_policy",
        "nonclaims",
    }
)

RECEIPT_FIELDS = frozenset(
    {
        "schema_version",
        "receipt_id",
        "receipt_index",
        "operation_id",
        "manifest_id",
        "manifest_sha256",
        "prior_receipt_row_sha256",
        "live_binding_hash",
        "worker_output_id",
        "producer_claim",
        "payload_sha256",
        "payload_size_bytes",
        "payload_relative_path",
        "disposition",
        "rejection_reasons",
        "proposal_ids",
        "nonclaims",
    }
)

PROPOSAL_FIELDS = frozenset(
    {
        "schema_version",
        "proposal_id",
        "proposal_ledger_index",
        "proposal_index_in_receipt",
        "operation_id",
        "receipt_id",
        "prior_proposal_row_sha256",
        "manifest_id",
        "live_binding_hash",
        "source_json_pointer",
        "proposal_class",
        "proposal_payload",
        "proposal_payload_sha256",
        "nonclaims",
    }
)

FINALIZATION_FIELDS = frozenset(
    {
        "schema_version",
        "finalization_id",
        "operation_id",
        "operation_sha256",
        "manifest_id",
        "manifest_sha256",
        "prior_finalization_id",
        "prior_finalization_sha256",
        "payload_sha256",
        "receipt_ledger",
        "proposal_ledger",
        "verified_run_comparator_hash",
        "verified_authority_outputs_sha256",
        "disposition",
        "nonclaims",
    }
)

ENVELOPE_FIELDS = frozenset(
    {
        "schema_version",
        "worker_output_id",
        "producer_claim",
        "run_binding",
        "payload_class",
        "proposals",
        "nonclaims",
    }
)

RUN_BINDING_FIELDS = frozenset(
    {
        "run_id",
        "paper_id",
        "profile_schema_version",
        "profile_id",
        "run_manifest_sha256",
        "frontier_definition_anchor_sha256",
        "authority_snapshot_sha256",
    }
)

PROPOSAL_EXTRA_FIELDS = {
    "safe_task": frozenset({"task", "expected_artifacts", "required_checks"}),
    "evidence_gap": frozenset({"gap", "missing_evidence", "smallest_diagnostic"}),
    "protected_action_request": frozenset(
        {"action_id", "justification", "required_authority"}
    ),
    "review_pending": frozenset(
        {"review_target", "review_question", "required_review_class"}
    ),
    "blocker_candidate": frozenset({"blocker", "observed_evidence", "unblocker"}),
    "candidate_branch": frozenset({"branch", "supporting_evidence", "falsifier"}),
}

RESERVED_AUTHORITY_FIELDS = frozenset(
    {
        "true_blocker",
        "frontier_status",
        "effective_frontier_status",
        "close_gate_acceptance",
        "authorization_status",
        "authorization_type",
        "authorization_scope",
        "scheduler_selection",
        "stop_verdict",
        "profile_definition",
        "promotion",
        "promotion_status",
        "final_packet",
        "review_acceptance",
        "scientific_truth",
    }
)

ROOT_FILE_NAMES = frozenset(
    {
        "quarantine_manifest.json",
        "worker_output_receipts.jsonl",
        "frontier_node_proposals.jsonl",
    }
)
SUBDIRECTORY_NAMES = frozenset({"payloads", "operations", "finalizations"})


class QuarantineError(RuntimeError):
    pass


class _DuplicateKeyError(ValueError):
    pass


class _NonFiniteNumberError(ValueError):
    pass


@dataclass(frozen=True)
class _JSONNumberToken:
    text: str


@dataclass(frozen=True)
class SafeInput:
    payload: bytes
    text: str
    parsed: Any
    parse_code: str | None


@dataclass(frozen=True)
class FrozenRun:
    run_dir: Path
    run_binding: dict[str, str]
    authority_snapshot: list[dict[str, Any]]
    authority_snapshot_sha256: str
    run_tree_manifest: list[dict[str, Any]]
    run_tree_manifest_sha256: str
    live_binding_hash: str
    authority_outputs_sha256: str


@dataclass(frozen=True)
class LedgerState:
    size_bytes: int
    sha256: str
    row_count: int

    def as_dict(self) -> dict[str, Any]:
        return {
            "size_bytes": self.size_bytes,
            "sha256": self.sha256,
            "row_count": self.row_count,
        }


@dataclass
class StoreView:
    manifest: dict[str, Any]
    manifest_bytes: bytes
    manifest_sha256: str
    receipt_rows: list[dict[str, Any]]
    receipt_bytes: bytes
    proposal_rows: list[dict[str, Any]]
    proposal_bytes: bytes
    operations: dict[str, dict[str, Any]]
    operation_bytes: dict[str, bytes]
    finalizations: dict[str, dict[str, Any]]
    finalization_bytes: dict[str, bytes]
    finalized_operation_ids: list[str]
    incomplete_operation_id: str | None
    logical_size_bytes: int


@dataclass(frozen=True)
class ClassifiedEnvelope:
    disposition: str
    rejection_reasons: list[str]
    worker_output_id: str | None
    producer_claim: dict[str, str] | None
    proposals: list[dict[str, Any]]


def _canonical_json(value: Any) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def _canonical_jsonl_row(value: dict[str, Any]) -> bytes:
    return _canonical_json(value) + b"\n"


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha256_canonical(value: Any) -> str:
    return _sha256_bytes(_canonical_json(value))


def _dedupe_codes(codes: list[str]) -> list[str]:
    result: list[str] = []
    for code in codes:
        if code in REJECTION_CODES and code not in result:
            result.append(code)
    return result[:MAXIMUM_REJECTION_REASONS]


def _quarantine_root_for_run(run_dir: Path) -> Path:
    resolved = run_dir.resolve(strict=False)
    return resolved.parent / f".{resolved.name}.audit_replicate_quarantine_v1"


def _quarantine_lock_path(run_dir: Path) -> Path:
    resolved = run_dir.resolve(strict=False)
    return resolved.parent / f".{resolved.name}.audit_replicate_quarantine.lock"


def _unsafe_input_result(input_path: Path, code: str) -> dict[str, Any]:
    return {
        "schema_version": QUARANTINE_INGEST_RESULT_SCHEMA_VERSION,
        "operation": "ingest_audit_replicate_worker_output",
        "input_path": str(input_path),
        "status": "blocked",
        "accepted": False,
        "disposition": "unsafe_input_rejected_no_write",
        "rejection_reasons": [code],
        "receipt_id": None,
        "proposal_ids": [],
        "quarantine_root": None,
        "errors": [],
        "nonclaims": list(CONTROLLER_NONCLAIMS),
    }


def _safe_input_screen(input_path: Path) -> SafeInput | dict[str, Any]:
    flags = (
        os.O_RDONLY
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0)
        | getattr(os, "O_CLOEXEC", 0)
    )
    try:
        fd = os.open(input_path, flags)
    except OSError as exc:
        if input_path.is_symlink() or exc.errno == errno.ELOOP:
            return _unsafe_input_result(input_path, "input_symlink_forbidden")
        return _unsafe_input_result(input_path, "input_not_regular_file")
    try:
        metadata = os.fstat(fd)
        if not stat.S_ISREG(metadata.st_mode):
            return _unsafe_input_result(input_path, "input_special_file_forbidden")
        if metadata.st_size > MAXIMUM_INPUT_BYTES:
            return _unsafe_input_result(input_path, "input_too_large")
        chunks: list[bytes] = []
        remaining = MAXIMUM_INPUT_BYTES + 1
        while remaining:
            chunk = os.read(fd, min(65_536, remaining))
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        payload = b"".join(chunks)
    except OSError:
        return _unsafe_input_result(input_path, "input_not_regular_file")
    finally:
        os.close(fd)
    return _screen_input_payload(input_path, payload)


def _screen_input_payload(
    input_path: Path,
    payload: bytes,
) -> SafeInput | dict[str, Any]:
    if len(payload) > MAXIMUM_INPUT_BYTES:
        return _unsafe_input_result(input_path, "input_too_large")
    if payload.startswith(b"\xef\xbb\xbf"):
        return _unsafe_input_result(input_path, "input_bom_forbidden")
    try:
        text = payload.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return _unsafe_input_result(input_path, "input_invalid_utf8")

    def reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise _DuplicateKeyError(key)
            result[key] = value
        return result

    def preserve_number_token(value: str) -> _JSONNumberToken:
        return _JSONNumberToken(value)

    try:
        parsed = json.loads(
            text,
            object_pairs_hook=reject_duplicate_keys,
            parse_int=preserve_number_token,
            parse_float=preserve_number_token,
            parse_constant=preserve_number_token,
        )
    except _DuplicateKeyError:
        return _unsafe_input_result(input_path, "input_duplicate_json_key")
    except RecursionError:
        return _unsafe_input_result(input_path, "input_json_limit_exceeded")
    except json.JSONDecodeError:
        return SafeInput(payload=payload, text=text, parsed=None, parse_code="input_not_json")

    if not _json_value_within_limits(parsed):
        return _unsafe_input_result(input_path, "input_json_limit_exceeded")
    if not _envelope_resource_limits_within_bounds(parsed):
        return _unsafe_input_result(input_path, "input_json_limit_exceeded")
    return SafeInput(payload=payload, text=text, parsed=parsed, parse_code=None)


def _json_value_within_limits(value: Any) -> bool:
    node_count = 0

    def visit(item: Any, depth: int) -> bool:
        nonlocal node_count
        node_count += 1
        if node_count > MAXIMUM_TOTAL_JSON_NODES:
            return False
        if isinstance(item, bool) or item is None:
            return True
        if isinstance(item, (int, float)):
            return False
        if isinstance(item, str):
            try:
                return len(item.encode("utf-8")) <= MAXIMUM_STRING_UTF8_BYTES
            except UnicodeEncodeError:
                return False
        if isinstance(item, list):
            if depth > MAXIMUM_JSON_NESTING_DEPTH:
                return False
            return len(item) <= MAXIMUM_ARRAY_ELEMENTS and all(
                visit(child, depth + 1) for child in item
            )
        if isinstance(item, dict):
            if depth > MAXIMUM_JSON_NESTING_DEPTH or len(item) > MAXIMUM_OBJECT_MEMBERS:
                return False
            try:
                return all(
                    len(key.encode("utf-8")) <= MAXIMUM_STRING_UTF8_BYTES
                    and visit(child, depth + 1)
                    for key, child in item.items()
                )
            except UnicodeEncodeError:
                return False
        return False

    return visit(value, 1)


def _envelope_resource_limits_within_bounds(value: Any) -> bool:
    if not isinstance(value, dict):
        return True
    proposals = value.get("proposals")
    if isinstance(proposals, list) and len(proposals) > MAXIMUM_PROPOSALS:
        return False
    for item in proposals if isinstance(proposals, list) else []:
        if not isinstance(item, dict):
            continue
        title = item.get("title")
        if isinstance(title, str):
            try:
                if len(title.encode("utf-8")) > MAXIMUM_TITLE_UTF8_BYTES:
                    return False
            except UnicodeEncodeError:
                return False
        references = item.get("evidence_refs")
        if isinstance(references, list):
            if len(references) > MAXIMUM_REFERENCE_COUNT:
                return False
            for reference in references:
                if not isinstance(reference, str):
                    continue
                try:
                    if len(reference.encode("utf-8")) > MAXIMUM_REFERENCE_UTF8_BYTES:
                        return False
                except UnicodeEncodeError:
                    return False
    return True


def _regular_file_bytes(path: Path) -> bytes:
    if path.is_symlink():
        raise QuarantineError(f"run_tree_symlink_forbidden:{path.name}")
    metadata = path.stat()
    if not stat.S_ISREG(metadata.st_mode):
        raise QuarantineError(f"run_tree_special_entry_forbidden:{path.name}")
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    try:
        actual = os.fstat(fd)
        if not stat.S_ISREG(actual.st_mode):
            raise QuarantineError(f"run_tree_special_entry_forbidden:{path.name}")
        chunks: list[bytes] = []
        while True:
            chunk = os.read(fd, 65_536)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)
    finally:
        os.close(fd)


def _run_tree_manifest(run_dir: Path) -> list[dict[str, Any]]:
    resolved_run = run_dir.resolve(strict=True)
    if run_dir.is_symlink() or not resolved_run.is_dir():
        raise QuarantineError("run_directory_must_be_real_directory")
    rows: list[dict[str, Any]] = []
    for path in sorted(resolved_run.rglob("*"), key=lambda item: item.relative_to(resolved_run).as_posix()):
        relative = path.relative_to(resolved_run).as_posix()
        if path.is_symlink():
            raise QuarantineError(f"run_tree_symlink_forbidden:{relative}")
        metadata = path.stat()
        if stat.S_ISDIR(metadata.st_mode):
            rows.append({"path": relative, "entry_type": "directory"})
        elif stat.S_ISREG(metadata.st_mode):
            content = _regular_file_bytes(path)
            rows.append(
                {
                    "path": relative,
                    "entry_type": "regular_file",
                    "size_bytes": len(content),
                    "sha256": _sha256_bytes(content),
                }
            )
        else:
            raise QuarantineError(f"run_tree_special_entry_forbidden:{relative}")
    return rows


def _authority_snapshot(run_dir: Path) -> tuple[list[dict[str, Any]], str]:
    rows: list[dict[str, Any]] = []
    resolved_run = run_dir.resolve(strict=True)
    for relative in AUTHORITY_SNAPSHOT_PATHS:
        path = resolved_run / relative
        content = _regular_file_bytes(path)
        rows.append(
            {
                "path": relative,
                "size_bytes": len(content),
                "sha256": _sha256_bytes(content),
            }
        )
    return rows, _sha256_canonical(rows)


def _authority_outputs(run_dir: Path) -> tuple[list[dict[str, Any]], str]:
    protected_actions_bytes = _regular_file_bytes(run_dir / "protected_actions.json")
    try:
        protected_actions = json.loads(protected_actions_bytes)
    except json.JSONDecodeError as exc:
        raise QuarantineError("protected_actions_invalid_json") from exc
    action_ids = sorted(
        row["action_id"]
        for row in protected_actions.get("actions", [])
        if isinstance(row, dict) and isinstance(row.get("action_id"), str)
    )
    outputs = [
        {"probe": "validate", "output": validate_audit_replicate_run(run_dir)},
        {"probe": "status", "output": inspect_audit_replicate_status(run_dir)},
        {
            "probe": "frontier_status",
            "output": inspect_audit_replicate_frontier_status(run_dir),
        },
        {
            "probe": "scheduler_next",
            "output": inspect_audit_replicate_scheduler_next(run_dir),
        },
    ]
    outputs.extend(
        {
            "probe": "check_action",
            "action_id": action_id,
            "output": check_audit_replicate_action(run_dir, action_id),
        }
        for action_id in action_ids
    )
    return outputs, _sha256_canonical(outputs)


def _freeze_run(run_dir: Path) -> FrozenRun:
    if run_dir.is_symlink():
        raise QuarantineError("run_directory_must_be_real_directory")
    resolved_run = run_dir.resolve(strict=True)
    validation = validate_audit_replicate_run(resolved_run)
    if not validation.get("accepted"):
        raise QuarantineError("run_validation_not_accepted")
    identity = resolve_run_profile(resolved_run)
    if identity.resolution_mode == "legacy_phase1_bgs_read_only":
        raise QuarantineError("legacy_run_requires_explicit_v39_migration")
    manifest_bytes = _regular_file_bytes(resolved_run / "run_manifest.json")
    anchor_bytes = _regular_file_bytes(resolved_run / "frontier_definition_anchor.json")
    try:
        run_manifest = json.loads(manifest_bytes)
    except json.JSONDecodeError as exc:
        raise QuarantineError("run_manifest_invalid_json") from exc
    authority_snapshot, authority_snapshot_sha256 = _authority_snapshot(resolved_run)
    run_tree = _run_tree_manifest(resolved_run)
    run_tree_sha256 = _sha256_canonical(run_tree)
    run_binding = {
        "run_id": run_manifest["run_id"],
        "paper_id": identity.paper_id,
        "profile_schema_version": identity.profile.schema_version,
        "profile_id": identity.profile.profile_id,
        "run_manifest_sha256": _sha256_bytes(manifest_bytes),
        "frontier_definition_anchor_sha256": _sha256_bytes(anchor_bytes),
        "authority_snapshot_sha256": authority_snapshot_sha256,
    }
    live_binding_hash = _sha256_canonical(
        {
            "run_binding": run_binding,
            "authority_snapshot_sha256": authority_snapshot_sha256,
            "run_tree_manifest_sha256": run_tree_sha256,
        }
    )
    _, authority_outputs_sha256 = _authority_outputs(resolved_run)
    return FrozenRun(
        run_dir=resolved_run,
        run_binding=run_binding,
        authority_snapshot=authority_snapshot,
        authority_snapshot_sha256=authority_snapshot_sha256,
        run_tree_manifest=run_tree,
        run_tree_manifest_sha256=run_tree_sha256,
        live_binding_hash=live_binding_hash,
        authority_outputs_sha256=authority_outputs_sha256,
    )


def build_worker_output_run_binding(run_dir: Path) -> dict[str, str]:
    """Return the controller-recomputed binding needed by a local fixture."""
    with _frontier_mutation_lock(run_dir):
        return dict(_freeze_run(run_dir).run_binding)


def _manifest_for_frozen_run(frozen: FrozenRun) -> tuple[dict[str, Any], bytes]:
    core = {
        "schema_version": QUARANTINE_MANIFEST_SCHEMA_VERSION,
        "run_basename": frozen.run_dir.name,
        "run_binding": frozen.run_binding,
        "authority_snapshot": frozen.authority_snapshot,
        "authority_snapshot_sha256": frozen.authority_snapshot_sha256,
        "run_tree_manifest": frozen.run_tree_manifest,
        "run_tree_manifest_sha256": frozen.run_tree_manifest_sha256,
        "limits": LIMITS,
        "proposal_classes": list(PROPOSAL_CLASSES),
        "nonclaims": list(CONTROLLER_NONCLAIMS),
    }
    manifest = {
        **core,
        "manifest_id": "qmanifest_" + _sha256_canonical(core),
    }
    return manifest, _canonical_json(manifest)


@contextmanager
def _quarantine_lock(run_dir: Path, *, timeout_seconds: float) -> Iterator[None]:
    lock_path = _quarantine_lock_path(run_dir)
    flags = os.O_RDWR | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    created = False
    try:
        fd = os.open(lock_path, flags, FILE_MODE)
        created = True
    except FileExistsError:
        fd = os.open(
            lock_path,
            os.O_RDWR | getattr(os, "O_NOFOLLOW", 0),
        )
    try:
        metadata = os.fstat(fd)
        if not stat.S_ISREG(metadata.st_mode) or metadata.st_nlink != 1:
            raise QuarantineError("quarantine_lock_must_be_single_link_regular_file")
        if created:
            os.fchmod(fd, FILE_MODE)
            metadata = os.fstat(fd)
        if stat.S_IMODE(metadata.st_mode) != FILE_MODE:
            raise QuarantineError("quarantine_lock_mode_mismatch")
        deadline = time.monotonic() + max(timeout_seconds, 0.0)
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise QuarantineError("quarantine_lock_timeout")
                time.sleep(min(0.01, max(0.0, deadline - time.monotonic())))
        try:
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


@contextmanager
def _locked_run_and_quarantine(run_dir: Path) -> Iterator[None]:
    deadline = time.monotonic() + LOCK_WAIT_SECONDS
    try:
        with _frontier_mutation_lock(
            run_dir,
            timeout_seconds=max(0.0, deadline - time.monotonic()),
        ):
            with _quarantine_lock(
                run_dir,
                timeout_seconds=max(0.0, deadline - time.monotonic()),
            ):
                yield
    except OSError as exc:
        if "timeout" in str(exc):
            raise QuarantineError("quarantine_lock_timeout") from exc
        raise


class _QuarantineCapability:
    def __init__(self, run_dir: Path, root: Path, parent_fd: int, root_fd: int):
        self.run_dir = run_dir.resolve(strict=True)
        self.root = root
        self._parent_fd = parent_fd
        self._root_fd = root_fd
        self._subdir_fds: dict[str, int] = {}
        self._subdir_identities: dict[str, tuple[int, int]] = {}
        self.attempted_targets: list[str] = []
        self._root_identity = (os.fstat(root_fd).st_dev, os.fstat(root_fd).st_ino)

    @classmethod
    def open_existing(cls, run_dir: Path) -> _QuarantineCapability:
        resolved_run = run_dir.resolve(strict=True)
        root = _quarantine_root_for_run(resolved_run)
        parent_fd = os.open(
            root.parent,
            os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_CLOEXEC", 0),
        )
        try:
            root_fd = os.open(
                root.name,
                os.O_RDONLY
                | getattr(os, "O_DIRECTORY", 0)
                | getattr(os, "O_NOFOLLOW", 0)
                | getattr(os, "O_CLOEXEC", 0),
                dir_fd=parent_fd,
            )
        except BaseException:
            os.close(parent_fd)
            raise
        capability = cls(resolved_run, root, parent_fd, root_fd)
        capability._verify_directory_fd(root_fd, "root")
        capability._open_fixed_subdirectories()
        return capability

    @classmethod
    def bootstrap(
        cls,
        frozen: FrozenRun,
        manifest_bytes: bytes,
        *,
        fault_after: str | None = None,
    ) -> _QuarantineCapability:
        root = _quarantine_root_for_run(frozen.run_dir)
        parent_fd = os.open(
            root.parent,
            os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_CLOEXEC", 0),
        )
        cls._prove_rename_noreplace(parent_fd)
        try:
            os.mkdir(root.name, DIRECTORY_MODE, dir_fd=parent_fd)
            root_created = True
        except FileExistsError:
            root_created = False
        try:
            root_fd = os.open(
                root.name,
                os.O_RDONLY
                | getattr(os, "O_DIRECTORY", 0)
                | getattr(os, "O_NOFOLLOW", 0)
                | getattr(os, "O_CLOEXEC", 0),
                dir_fd=parent_fd,
            )
        except BaseException:
            os.close(parent_fd)
            raise
        capability = cls(frozen.run_dir, root, parent_fd, root_fd)
        try:
            if root_created:
                os.fchmod(root_fd, DIRECTORY_MODE)
                capability._verify_directory_fd(root_fd, "root")
                os.fsync(root_fd)
                os.fsync(parent_fd)
                _fault_if_requested(fault_after, "bootstrap_root_fsync")
            else:
                capability._verify_directory_fd(root_fd, "root")
                if not capability.exists("root", "quarantine_manifest.json"):
                    capability._clean_partial_bootstrap(manifest_bytes)
                    capability.close()
                    return cls.bootstrap(
                        frozen,
                        manifest_bytes,
                        fault_after=fault_after,
                    )
                capability._open_fixed_subdirectories()
                return capability

            for dirname in sorted(SUBDIRECTORY_NAMES):
                capability._mkdir_fixed(dirname)
            _fault_if_requested(fault_after, "bootstrap_directories_fsync")
            capability._open_fixed_subdirectories()
            capability.write_once("root", "worker_output_receipts.jsonl", b"")
            capability.write_once("root", "frontier_node_proposals.jsonl", b"")
            os.fsync(parent_fd)
            _fault_if_requested(fault_after, "bootstrap_ledgers_fsync")
            manifest = json.loads(manifest_bytes)
            temp_name = f".quarantine_manifest.{manifest['manifest_id']}.tmp"
            capability.write_once("root", temp_name, manifest_bytes)
            capability.fsync_directory("root")
            _fault_if_requested(fault_after, "bootstrap_manifest_temp_fsync")
            _fault_if_requested(fault_after, "bootstrap_before_commit")
            capability._rename_noreplace(temp_name, "quarantine_manifest.json")
            capability.fsync_directory("root")
            os.fsync(parent_fd)
            _fault_if_requested(fault_after, "bootstrap_commit")
            return capability
        except BaseException:
            capability.close()
            raise

    @staticmethod
    def _prove_rename_noreplace(parent_fd: int) -> None:
        result = _libc_renameat2(parent_fd, b"", parent_fd, b"", 1)
        if result == 0:
            raise QuarantineError("rename_noreplace_probe_unexpected_mutation")
        error_number = ctypes.get_errno()
        if error_number in {errno.ENOSYS, errno.EINVAL, errno.EOPNOTSUPP}:
            raise QuarantineError(f"rename_noreplace_unavailable:{error_number}")

    def _rename_noreplace(self, source: str, target: str) -> None:
        self._validate_component(source, allow_manifest_temp=True)
        self._validate_component(target)
        self._record_target("root", target)
        result = _libc_renameat2(
            self._root_fd,
            source.encode("utf-8"),
            self._root_fd,
            target.encode("utf-8"),
            1,
        )
        if result != 0:
            error_number = ctypes.get_errno()
            if error_number == errno.EEXIST:
                raise QuarantineError("quarantine_manifest_destination_exists")
            raise QuarantineError(f"rename_noreplace_failed:{error_number}")

    def _verify_root_identity(self) -> None:
        metadata = os.fstat(self._root_fd)
        if (metadata.st_dev, metadata.st_ino) != self._root_identity:
            raise QuarantineError("quarantine_root_descriptor_identity_changed")
        path_metadata = os.stat(
            self.root.name,
            dir_fd=self._parent_fd,
            follow_symlinks=False,
        )
        if (
            not stat.S_ISDIR(path_metadata.st_mode)
            or (path_metadata.st_dev, path_metadata.st_ino) != self._root_identity
        ):
            raise QuarantineError("quarantine_root_entry_replaced")

    @staticmethod
    def _verify_directory_fd(fd: int, label: str) -> None:
        metadata = os.fstat(fd)
        if not stat.S_ISDIR(metadata.st_mode):
            raise QuarantineError(f"quarantine_directory_type_mismatch:{label}")
        if metadata.st_uid != os.geteuid():
            raise QuarantineError(f"quarantine_directory_owner_mismatch:{label}")
        if stat.S_IMODE(metadata.st_mode) != DIRECTORY_MODE:
            raise QuarantineError(f"quarantine_directory_mode_mismatch:{label}")

    @staticmethod
    def _verify_file_metadata(metadata: os.stat_result, label: str) -> None:
        if not stat.S_ISREG(metadata.st_mode):
            raise QuarantineError(f"quarantine_file_type_mismatch:{label}")
        if metadata.st_nlink != 1:
            raise QuarantineError(f"quarantine_hardlink_forbidden:{label}")
        if metadata.st_uid != os.geteuid():
            raise QuarantineError(f"quarantine_file_owner_mismatch:{label}")
        if stat.S_IMODE(metadata.st_mode) != FILE_MODE:
            raise QuarantineError(f"quarantine_file_mode_mismatch:{label}")

    def _mkdir_fixed(self, dirname: str) -> None:
        if dirname not in SUBDIRECTORY_NAMES:
            raise QuarantineError(f"quarantine_unknown_directory:{dirname}")
        self._record_target("root", dirname)
        os.mkdir(dirname, DIRECTORY_MODE, dir_fd=self._root_fd)
        fd = os.open(
            dirname,
            os.O_RDONLY
            | getattr(os, "O_DIRECTORY", 0)
            | getattr(os, "O_NOFOLLOW", 0),
            dir_fd=self._root_fd,
        )
        try:
            os.fchmod(fd, DIRECTORY_MODE)
            self._verify_directory_fd(fd, dirname)
            os.fsync(fd)
        finally:
            os.close(fd)
        self.fsync_directory("root")

    def _open_fixed_subdirectories(self) -> None:
        for dirname in sorted(SUBDIRECTORY_NAMES):
            if dirname in self._subdir_fds:
                continue
            fd = os.open(
                dirname,
                os.O_RDONLY
                | getattr(os, "O_DIRECTORY", 0)
                | getattr(os, "O_NOFOLLOW", 0)
                | getattr(os, "O_CLOEXEC", 0),
                dir_fd=self._root_fd,
            )
            try:
                self._verify_directory_fd(fd, dirname)
            except BaseException:
                os.close(fd)
                raise
            self._subdir_fds[dirname] = fd
            metadata = os.fstat(fd)
            self._subdir_identities[dirname] = (metadata.st_dev, metadata.st_ino)

    def _directory_fd(self, directory: str) -> int:
        self._verify_root_identity()
        if directory == "root":
            return self._root_fd
        try:
            fd = self._subdir_fds[directory]
        except KeyError as exc:
            raise QuarantineError(f"quarantine_unknown_directory:{directory}") from exc
        metadata = os.fstat(fd)
        expected_identity = self._subdir_identities[directory]
        path_metadata = os.stat(
            directory,
            dir_fd=self._root_fd,
            follow_symlinks=False,
        )
        if (
            (metadata.st_dev, metadata.st_ino) != expected_identity
            or not stat.S_ISDIR(path_metadata.st_mode)
            or (path_metadata.st_dev, path_metadata.st_ino) != expected_identity
        ):
            raise QuarantineError(f"quarantine_directory_entry_replaced:{directory}")
        return fd

    def _validate_component(self, name: str, *, allow_manifest_temp: bool = False) -> None:
        if not name or name in {".", ".."} or "/" in name or "\x00" in name:
            raise QuarantineError(f"quarantine_invalid_component:{name}")
        if name.startswith(".quarantine_manifest.") and name.endswith(".tmp"):
            if allow_manifest_temp:
                return
            raise QuarantineError("quarantine_manifest_temp_not_allowed")

    def _record_target(self, directory: str, name: str) -> None:
        self._validate_component(name, allow_manifest_temp=True)
        relative = name if directory == "root" else f"{directory}/{name}"
        target = self.root / relative
        lexical = Path(os.path.abspath(target))
        try:
            lexical.relative_to(self.root)
        except ValueError as exc:
            raise QuarantineError("quarantine_target_outside_root") from exc
        try:
            lexical.relative_to(self.run_dir)
        except ValueError:
            pass
        else:
            raise QuarantineError("quarantine_target_inside_run_tree")
        self.attempted_targets.append(relative)

    def exists(self, directory: str, name: str) -> bool:
        self._validate_component(name, allow_manifest_temp=True)
        try:
            os.stat(name, dir_fd=self._directory_fd(directory), follow_symlinks=False)
        except FileNotFoundError:
            return False
        return True

    def stat(self, directory: str, name: str) -> os.stat_result:
        self._validate_component(name, allow_manifest_temp=True)
        return os.stat(name, dir_fd=self._directory_fd(directory), follow_symlinks=False)

    def list_directory(self, directory: str) -> list[str]:
        return sorted(os.listdir(self._directory_fd(directory)))

    def read_file(self, directory: str, name: str) -> bytes:
        self._validate_component(name, allow_manifest_temp=True)
        directory_fd = self._directory_fd(directory)
        fd = os.open(
            name,
            os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_CLOEXEC", 0),
            dir_fd=directory_fd,
        )
        try:
            metadata = os.fstat(fd)
            self._verify_file_metadata(metadata, f"{directory}/{name}")
            chunks: list[bytes] = []
            while True:
                chunk = os.read(fd, 65_536)
                if not chunk:
                    break
                chunks.append(chunk)
            path_metadata = os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
            if (path_metadata.st_dev, path_metadata.st_ino) != (
                metadata.st_dev,
                metadata.st_ino,
            ):
                raise QuarantineError(f"quarantine_file_entry_replaced:{directory}/{name}")
            return b"".join(chunks)
        finally:
            os.close(fd)

    def write_once(
        self,
        directory: str,
        name: str,
        payload: bytes,
        *,
        idempotent: bool = False,
    ) -> bool:
        self._record_target(directory, name)
        directory_fd = self._directory_fd(directory)
        flags = (
            os.O_WRONLY
            | os.O_CREAT
            | os.O_EXCL
            | getattr(os, "O_NOFOLLOW", 0)
            | getattr(os, "O_CLOEXEC", 0)
        )
        try:
            fd = os.open(name, flags, FILE_MODE, dir_fd=directory_fd)
        except FileExistsError:
            if idempotent and self.read_file(directory, name) == payload:
                return False
            raise QuarantineError(f"quarantine_existing_target_differs:{directory}/{name}")
        try:
            os.fchmod(fd, FILE_MODE)
            metadata = os.fstat(fd)
            self._verify_file_metadata(metadata, f"{directory}/{name}")
            offset = 0
            while offset < len(payload):
                written = os.write(fd, payload[offset:])
                if written <= 0:
                    raise QuarantineError(f"quarantine_short_write:{directory}/{name}")
                offset += written
            os.fsync(fd)
            path_metadata = os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
            if (path_metadata.st_dev, path_metadata.st_ino) != (
                metadata.st_dev,
                metadata.st_ino,
            ):
                raise QuarantineError(f"quarantine_write_once_entry_replaced:{directory}/{name}")
        finally:
            os.close(fd)
        self.fsync_directory(directory)
        return True

    def append_exact(
        self,
        name: str,
        expected_before: bytes,
        append_payload: bytes,
    ) -> None:
        if name not in {
            "worker_output_receipts.jsonl",
            "frontier_node_proposals.jsonl",
        }:
            raise QuarantineError(f"quarantine_append_target_forbidden:{name}")
        self._record_target("root", name)
        directory_fd = self._root_fd
        if self.read_file("root", name) != expected_before:
            raise QuarantineError(f"quarantine_ledger_preimage_mismatch:{name}")
        expected_metadata = os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
        fd = os.open(
            name,
            os.O_WRONLY
            | os.O_APPEND
            | getattr(os, "O_NOFOLLOW", 0)
            | getattr(os, "O_CLOEXEC", 0),
            dir_fd=self._root_fd,
        )
        try:
            metadata = os.fstat(fd)
            self._verify_file_metadata(metadata, f"root/{name}")
            if (metadata.st_dev, metadata.st_ino) != (
                expected_metadata.st_dev,
                expected_metadata.st_ino,
            ):
                raise QuarantineError(f"quarantine_ledger_entry_replaced:{name}")
            offset = 0
            while offset < len(append_payload):
                written = os.write(fd, append_payload[offset:])
                if written <= 0:
                    raise QuarantineError(f"quarantine_short_append:{name}")
                offset += written
            os.fsync(fd)
            path_metadata = os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
            if (path_metadata.st_dev, path_metadata.st_ino) != (
                metadata.st_dev,
                metadata.st_ino,
            ):
                raise QuarantineError(f"quarantine_ledger_entry_replaced:{name}")
        finally:
            os.close(fd)
        self.fsync_directory("root")

    def fsync_directory(self, directory: str) -> None:
        os.fsync(self._directory_fd(directory))

    def _clean_partial_bootstrap(self, expected_manifest_bytes: bytes) -> None:
        entries = self.list_directory("root")
        expected_manifest = json.loads(expected_manifest_bytes)
        expected_temp = f".quarantine_manifest.{expected_manifest['manifest_id']}.tmp"
        allowed = set(SUBDIRECTORY_NAMES) | {
            "worker_output_receipts.jsonl",
            "frontier_node_proposals.jsonl",
            expected_temp,
        }
        if not set(entries) <= allowed:
            raise QuarantineError("quarantine_partial_bootstrap_has_unexpected_entry")
        for ledger in ("worker_output_receipts.jsonl", "frontier_node_proposals.jsonl"):
            if self.exists("root", ledger) and self.read_file("root", ledger) != b"":
                raise QuarantineError("quarantine_partial_bootstrap_nonempty_ledger")
        for dirname in SUBDIRECTORY_NAMES:
            if not self.exists("root", dirname):
                continue
            fd = os.open(
                dirname,
                os.O_RDONLY
                | getattr(os, "O_DIRECTORY", 0)
                | getattr(os, "O_NOFOLLOW", 0),
                dir_fd=self._root_fd,
            )
            try:
                self._verify_directory_fd(fd, dirname)
                if os.listdir(fd):
                    raise QuarantineError("quarantine_partial_bootstrap_nonempty_directory")
            finally:
                os.close(fd)
        if self.exists("root", expected_temp):
            if self.read_file("root", expected_temp) != expected_manifest_bytes:
                raise QuarantineError("quarantine_partial_bootstrap_manifest_temp_mismatch")
        for name in entries:
            self._record_target("root", name)
            metadata = os.stat(name, dir_fd=self._root_fd, follow_symlinks=False)
            if stat.S_ISDIR(metadata.st_mode):
                os.rmdir(name, dir_fd=self._root_fd)
            elif stat.S_ISREG(metadata.st_mode) and metadata.st_nlink == 1:
                os.unlink(name, dir_fd=self._root_fd)
            else:
                raise QuarantineError("quarantine_partial_bootstrap_entry_type_mismatch")
        os.fsync(self._root_fd)
        os.rmdir(self.root.name, dir_fd=self._parent_fd)
        os.fsync(self._parent_fd)

    def close(self) -> None:
        for fd in self._subdir_fds.values():
            os.close(fd)
        self._subdir_fds.clear()
        self._subdir_identities.clear()
        os.close(self._root_fd)
        os.close(self._parent_fd)

    def __enter__(self) -> _QuarantineCapability:
        return self

    def __exit__(self, exc_type: Any, exc: Any, traceback: Any) -> None:
        self.close()


_LIBC = ctypes.CDLL(None, use_errno=True)
_RENAMEAT2 = getattr(_LIBC, "renameat2", None)
if _RENAMEAT2 is not None:
    _RENAMEAT2.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
    _RENAMEAT2.restype = ctypes.c_int


def _libc_renameat2(
    olddirfd: int,
    oldpath: bytes,
    newdirfd: int,
    newpath: bytes,
    flags: int,
) -> int:
    if _RENAMEAT2 is None:
        ctypes.set_errno(errno.ENOSYS)
        return -1
    ctypes.set_errno(0)
    return int(_RENAMEAT2(olddirfd, oldpath, newdirfd, newpath, flags))


def _decode_canonical_json(payload: bytes, label: str) -> Any:
    try:
        text = payload.decode("utf-8", errors="strict")
        value = json.loads(text)
        canonical = _canonical_json(value)
    except (UnicodeDecodeError, json.JSONDecodeError, UnicodeEncodeError, ValueError) as exc:
        raise QuarantineError(f"quarantine_invalid_json:{label}") from exc
    if canonical != payload:
        raise QuarantineError(f"quarantine_noncanonical_json:{label}")
    return value


def _decode_canonical_jsonl(payload: bytes, label: str) -> list[dict[str, Any]]:
    if payload == b"":
        return []
    if not payload.endswith(b"\n"):
        raise QuarantineError(f"quarantine_jsonl_missing_final_newline:{label}")
    rows: list[dict[str, Any]] = []
    for index, line in enumerate(payload.splitlines(keepends=True), start=1):
        if not line.endswith(b"\n"):
            raise QuarantineError(f"quarantine_jsonl_partial_row:{label}:{index}")
        try:
            row = json.loads(line[:-1].decode("utf-8", errors="strict"))
            canonical = _canonical_jsonl_row(row) if isinstance(row, dict) else None
        except (
            UnicodeDecodeError,
            json.JSONDecodeError,
            UnicodeEncodeError,
            ValueError,
        ) as exc:
            raise QuarantineError(f"quarantine_jsonl_invalid_row:{label}:{index}") from exc
        if not isinstance(row, dict) or canonical != line:
            raise QuarantineError(f"quarantine_jsonl_noncanonical_row:{label}:{index}")
        rows.append(row)
    return rows


def _ledger_state(payload: bytes, rows: list[dict[str, Any]]) -> LedgerState:
    return LedgerState(
        size_bytes=len(payload),
        sha256=_sha256_bytes(payload),
        row_count=len(rows),
    )


def _validate_manifest(
    manifest: Any,
    payload: bytes,
    expected_manifest: dict[str, Any],
    expected_bytes: bytes,
) -> None:
    if not isinstance(manifest, dict) or frozenset(manifest) != MANIFEST_FIELDS:
        raise QuarantineError("quarantine_manifest_field_set_mismatch")
    if payload != expected_bytes or manifest != expected_manifest:
        raise QuarantineError("quarantine_manifest_live_binding_mismatch")
    core = {key: value for key, value in manifest.items() if key != "manifest_id"}
    if manifest.get("manifest_id") != "qmanifest_" + _sha256_canonical(core):
        raise QuarantineError("quarantine_manifest_id_mismatch")


def _validate_ledger_record_shape(
    value: Any,
    expected: LedgerState,
    label: str,
) -> None:
    if value != expected.as_dict():
        raise QuarantineError(f"quarantine_ledger_state_mismatch:{label}")


def _validate_receipt_row(row: Any, index: int) -> None:
    if not isinstance(row, dict) or frozenset(row) != RECEIPT_FIELDS:
        raise QuarantineError(f"quarantine_receipt_field_set_mismatch:{index}")
    if row.get("schema_version") != WORKER_OUTPUT_RECEIPT_SCHEMA_VERSION:
        raise QuarantineError(f"quarantine_receipt_schema_mismatch:{index}")
    if row.get("receipt_index") != index:
        raise QuarantineError(f"quarantine_receipt_index_mismatch:{index}")
    if row.get("disposition") not in RECORDED_DISPOSITIONS:
        raise QuarantineError(f"quarantine_receipt_disposition_invalid:{index}")
    if row.get("nonclaims") != list(CONTROLLER_NONCLAIMS):
        raise QuarantineError(f"quarantine_receipt_nonclaims_mismatch:{index}")


def _validate_proposal_row(row: Any, index: int) -> None:
    if not isinstance(row, dict) or frozenset(row) != PROPOSAL_FIELDS:
        raise QuarantineError(f"quarantine_proposal_field_set_mismatch:{index}")
    if row.get("schema_version") != FRONTIER_NODE_PROPOSAL_SCHEMA_VERSION:
        raise QuarantineError(f"quarantine_proposal_schema_mismatch:{index}")
    if row.get("proposal_ledger_index") != index:
        raise QuarantineError(f"quarantine_proposal_index_mismatch:{index}")
    if row.get("proposal_class") not in PROPOSAL_CLASSES:
        raise QuarantineError(f"quarantine_proposal_class_invalid:{index}")
    if row.get("nonclaims") != list(CONTROLLER_NONCLAIMS):
        raise QuarantineError(f"quarantine_proposal_nonclaims_mismatch:{index}")
    if row.get("proposal_payload_sha256") != _sha256_canonical(row.get("proposal_payload")):
        raise QuarantineError(f"quarantine_proposal_payload_hash_mismatch:{index}")


def _expected_finalization_from_operation(
    operation: dict[str, Any],
    operation_bytes: bytes,
) -> dict[str, Any]:
    post_hashes = {
        "receipt_ledger_sha256": operation["post_receipt_ledger"]["sha256"],
        "proposal_ledger_sha256": operation["post_proposal_ledger"]["sha256"],
    }
    finalization_id = "qfinal_" + _sha256_canonical(
        [
            operation["operation_id"],
            post_hashes,
            operation["verified_run_comparator_hash"],
        ]
    )
    return {
        "schema_version": QUARANTINE_FINALIZATION_SCHEMA_VERSION,
        "finalization_id": finalization_id,
        "operation_id": operation["operation_id"],
        "operation_sha256": _sha256_bytes(operation_bytes),
        "manifest_id": operation["manifest_id"],
        "manifest_sha256": operation["manifest_sha256"],
        "prior_finalization_id": operation["prior_finalization_id"],
        "prior_finalization_sha256": operation["prior_finalization_sha256"],
        "payload_sha256": operation["payload_sha256"],
        "receipt_ledger": operation["post_receipt_ledger"],
        "proposal_ledger": operation["post_proposal_ledger"],
        "verified_run_comparator_hash": operation["verified_run_comparator_hash"],
        "verified_authority_outputs_sha256": operation[
            "verified_authority_outputs_sha256"
        ],
        "disposition": operation["disposition"],
        "nonclaims": list(CONTROLLER_NONCLAIMS),
    }


def _validate_operation(
    operation: Any,
    operation_bytes: bytes,
    operation_id: str,
    manifest: dict[str, Any],
    manifest_sha256: str,
    frozen: FrozenRun,
) -> None:
    if not isinstance(operation, dict) or frozenset(operation) != OPERATION_FIELDS:
        raise QuarantineError(f"quarantine_operation_field_set_mismatch:{operation_id}")
    if operation.get("schema_version") != QUARANTINE_OPERATION_SCHEMA_VERSION:
        raise QuarantineError(f"quarantine_operation_schema_mismatch:{operation_id}")
    if operation.get("operation_id") != operation_id:
        raise QuarantineError(f"quarantine_operation_filename_mismatch:{operation_id}")
    expected_id = "qop_" + _sha256_canonical(
        [manifest_sha256, operation.get("live_binding_hash"), operation.get("payload_sha256")]
    )
    if operation_id != expected_id:
        raise QuarantineError(f"quarantine_operation_id_mismatch:{operation_id}")
    if operation.get("manifest_id") != manifest.get("manifest_id"):
        raise QuarantineError(f"quarantine_operation_manifest_id_mismatch:{operation_id}")
    if operation.get("manifest_sha256") != manifest_sha256:
        raise QuarantineError(f"quarantine_operation_manifest_hash_mismatch:{operation_id}")
    expected_live_binding_hash = _sha256_canonical(
        {
            "run_binding": manifest["run_binding"],
            "authority_snapshot_sha256": manifest["authority_snapshot_sha256"],
            "run_tree_manifest_sha256": manifest["run_tree_manifest_sha256"],
        }
    )
    if operation.get("live_binding_hash") != expected_live_binding_hash:
        raise QuarantineError(f"quarantine_operation_live_binding_mismatch:{operation_id}")
    if operation.get("verified_run_comparator_hash") != manifest["run_tree_manifest_sha256"]:
        raise QuarantineError(f"quarantine_operation_run_comparator_mismatch:{operation_id}")
    if operation.get("disposition") not in RECORDED_DISPOSITIONS:
        raise QuarantineError(f"quarantine_operation_disposition_invalid:{operation_id}")
    if operation.get("nonclaims") != list(CONTROLLER_NONCLAIMS):
        raise QuarantineError(f"quarantine_operation_nonclaims_mismatch:{operation_id}")
    if operation.get("recovery_policy") != "append_exact_stored_rows_then_finalize_else_block":
        raise QuarantineError(f"quarantine_operation_recovery_policy_mismatch:{operation_id}")
    try:
        decoded_payload = base64.b64decode(operation.get("payload_base64"), validate=True)
    except (ValueError, TypeError) as exc:
        raise QuarantineError(f"quarantine_operation_payload_base64_invalid:{operation_id}") from exc
    if (
        len(decoded_payload) != operation.get("payload_size_bytes")
        or _sha256_bytes(decoded_payload) != operation.get("payload_sha256")
    ):
        raise QuarantineError(f"quarantine_operation_payload_binding_mismatch:{operation_id}")
    reparsed = _screen_input_payload(Path(operation_id), decoded_payload)
    if isinstance(reparsed, dict):
        reason = reparsed["rejection_reasons"][0]
        raise QuarantineError(
            f"quarantine_operation_payload_reparse_rejected:{operation_id}:{reason}"
        )
    classified = _classify_envelope(reparsed, frozen)
    if (
        operation.get("worker_output_id") != classified.worker_output_id
        or operation.get("disposition") != classified.disposition
        or operation.get("rejection_reasons") != classified.rejection_reasons
    ):
        raise QuarantineError(
            f"quarantine_operation_payload_classification_mismatch:{operation_id}"
        )
    expected_relative = f"payloads/{operation['payload_sha256']}.payload"
    if operation.get("payload_relative_path") != expected_relative:
        raise QuarantineError(f"quarantine_operation_payload_path_mismatch:{operation_id}")
    if not isinstance(operation.get("receipt_row"), dict) or not isinstance(
        operation.get("proposal_rows"), list
    ):
        raise QuarantineError(f"quarantine_operation_rows_invalid:{operation_id}")
    receipt = operation["receipt_row"]
    _validate_receipt_row(receipt, receipt.get("receipt_index"))
    expected_receipt_semantics = {
        "operation_id": operation_id,
        "manifest_id": manifest["manifest_id"],
        "manifest_sha256": manifest_sha256,
        "live_binding_hash": frozen.live_binding_hash,
        "worker_output_id": classified.worker_output_id,
        "producer_claim": classified.producer_claim,
        "payload_sha256": operation["payload_sha256"],
        "payload_size_bytes": len(decoded_payload),
        "payload_relative_path": operation["payload_relative_path"],
        "disposition": classified.disposition,
        "rejection_reasons": classified.rejection_reasons,
    }
    if any(receipt.get(key) != value for key, value in expected_receipt_semantics.items()):
        raise QuarantineError(
            f"quarantine_operation_receipt_semantic_mismatch:{operation_id}"
        )
    receipt_core = {
        key: value
        for key, value in receipt.items()
        if key not in {"receipt_id", "proposal_ids"}
    }
    expected_receipt_id = "qrcpt_" + _sha256_canonical([operation_id, receipt_core])
    if receipt.get("receipt_id") != expected_receipt_id:
        raise QuarantineError(f"quarantine_receipt_id_mismatch:{operation_id}")
    expected_proposal_ids: list[str] = []
    if len(operation["proposal_rows"]) != len(classified.proposals):
        raise QuarantineError(
            f"quarantine_operation_proposal_count_mismatch:{operation_id}"
        )
    for index, proposal in enumerate(operation["proposal_rows"]):
        _validate_proposal_row(proposal, proposal.get("proposal_ledger_index"))
        classified_proposal = classified.proposals[index]
        expected_proposal_id = "qprop_" + _sha256_canonical(
            [expected_receipt_id, index, classified_proposal]
        )
        if (
            proposal.get("proposal_id") != expected_proposal_id
            or proposal.get("operation_id") != operation_id
            or proposal.get("receipt_id") != expected_receipt_id
            or proposal.get("proposal_index_in_receipt") != index
            or proposal.get("source_json_pointer") != f"/proposals/{index}"
            or proposal.get("manifest_id") != manifest["manifest_id"]
            or proposal.get("live_binding_hash") != frozen.live_binding_hash
            or proposal.get("proposal_class") != classified_proposal["proposal_class"]
            or proposal.get("proposal_payload") != classified_proposal
        ):
            raise QuarantineError(
                f"quarantine_operation_proposal_semantic_mismatch:{operation_id}:{index}"
            )
        expected_proposal_ids.append(expected_proposal_id)
    if receipt.get("proposal_ids") != expected_proposal_ids:
        raise QuarantineError(f"quarantine_receipt_proposal_ids_mismatch:{operation_id}")
    if operation.get("disposition") == "accepted_quarantined_structured_output":
        if operation.get("rejection_reasons") != [] or not operation["proposal_rows"]:
            raise QuarantineError(f"quarantine_operation_accepted_rows_invalid:{operation_id}")
    elif operation.get("rejection_reasons") == [] or operation["proposal_rows"]:
        raise QuarantineError(f"quarantine_operation_rejected_rows_invalid:{operation_id}")
    if _canonical_json(operation) != operation_bytes:
        raise QuarantineError(f"quarantine_operation_noncanonical:{operation_id}")


def _validate_finalization_chain(
    operations: dict[str, dict[str, Any]],
    operation_bytes: dict[str, bytes],
    finalizations: dict[str, dict[str, Any]],
    finalization_bytes: dict[str, bytes],
) -> list[str]:
    by_finalization_id: dict[str, str] = {}
    successors: dict[str | None, list[str]] = {}
    for operation_id, finalization in finalizations.items():
        if not isinstance(finalization, dict) or frozenset(finalization) != FINALIZATION_FIELDS:
            raise QuarantineError(f"quarantine_finalization_field_set_mismatch:{operation_id}")
        expected = _expected_finalization_from_operation(
            operations[operation_id], operation_bytes[operation_id]
        )
        if finalization != expected or _canonical_json(finalization) != finalization_bytes[operation_id]:
            raise QuarantineError(f"quarantine_finalization_mismatch:{operation_id}")
        finalization_id = finalization["finalization_id"]
        if finalization_id in by_finalization_id:
            raise QuarantineError("quarantine_duplicate_finalization_id")
        by_finalization_id[finalization_id] = operation_id
        prior = finalization["prior_finalization_id"]
        successors.setdefault(prior, []).append(finalization_id)
    for prior, children in successors.items():
        if len(children) != 1:
            raise QuarantineError(f"quarantine_ambiguous_finalization_successor:{prior}")
    ordered_operations: list[str] = []
    current: str | None = None
    visited: set[str] = set()
    while current in successors:
        next_id = successors[current][0]
        if next_id in visited:
            raise QuarantineError("quarantine_finalization_cycle")
        visited.add(next_id)
        operation_id = by_finalization_id[next_id]
        finalization = finalizations[operation_id]
        if current is None:
            if finalization.get("prior_finalization_sha256") is not None:
                raise QuarantineError("quarantine_genesis_prior_hash_not_null")
        else:
            prior_operation_id = by_finalization_id[current]
            expected_prior_hash = _sha256_bytes(finalization_bytes[prior_operation_id])
            if finalization.get("prior_finalization_sha256") != expected_prior_hash:
                raise QuarantineError("quarantine_prior_finalization_hash_mismatch")
        ordered_operations.append(operation_id)
        current = next_id
    if len(visited) != len(finalizations):
        raise QuarantineError("quarantine_disconnected_finalization_chain")
    return ordered_operations


def _read_store(capability: _QuarantineCapability, frozen: FrozenRun) -> StoreView:
    allowed_root = set(ROOT_FILE_NAMES) | set(SUBDIRECTORY_NAMES)
    root_entries = capability.list_directory("root")
    if set(root_entries) != allowed_root:
        raise QuarantineError("quarantine_root_entry_set_mismatch")
    for dirname in SUBDIRECTORY_NAMES:
        capability._verify_directory_fd(capability._directory_fd(dirname), dirname)

    expected_manifest, expected_manifest_bytes = _manifest_for_frozen_run(frozen)
    manifest_bytes = capability.read_file("root", "quarantine_manifest.json")
    manifest = _decode_canonical_json(manifest_bytes, "quarantine_manifest.json")
    _validate_manifest(manifest, manifest_bytes, expected_manifest, expected_manifest_bytes)
    manifest_sha256 = _sha256_bytes(manifest_bytes)

    receipt_bytes = capability.read_file("root", "worker_output_receipts.jsonl")
    proposal_bytes = capability.read_file("root", "frontier_node_proposals.jsonl")
    receipt_rows = _decode_canonical_jsonl(receipt_bytes, "worker_output_receipts.jsonl")
    proposal_rows = _decode_canonical_jsonl(proposal_bytes, "frontier_node_proposals.jsonl")
    for index, row in enumerate(receipt_rows, start=1):
        _validate_receipt_row(row, index)
        prior_hash = None if index == 1 else _sha256_canonical(receipt_rows[index - 2])
        if row.get("prior_receipt_row_sha256") != prior_hash:
            raise QuarantineError(f"quarantine_receipt_chain_mismatch:{index}")
    for index, row in enumerate(proposal_rows, start=1):
        _validate_proposal_row(row, index)
        prior_hash = None if index == 1 else _sha256_canonical(proposal_rows[index - 2])
        if row.get("prior_proposal_row_sha256") != prior_hash:
            raise QuarantineError(f"quarantine_proposal_chain_mismatch:{index}")

    operations: dict[str, dict[str, Any]] = {}
    operation_bytes: dict[str, bytes] = {}
    for name in capability.list_directory("operations"):
        if not name.startswith("qop_") or not name.endswith(".json"):
            raise QuarantineError(f"quarantine_unexpected_operation_entry:{name}")
        operation_id = name[:-5]
        payload = capability.read_file("operations", name)
        operation = _decode_canonical_json(payload, f"operations/{name}")
        _validate_operation(
            operation,
            payload,
            operation_id,
            manifest,
            manifest_sha256,
            frozen,
        )
        if operation.get("verified_authority_outputs_sha256") != frozen.authority_outputs_sha256:
            raise QuarantineError(f"quarantine_operation_authority_outputs_mismatch:{operation_id}")
        operations[operation_id] = operation
        operation_bytes[operation_id] = payload

    finalizations: dict[str, dict[str, Any]] = {}
    finalization_bytes: dict[str, bytes] = {}
    for name in capability.list_directory("finalizations"):
        if not name.startswith("qop_") or not name.endswith(".json"):
            raise QuarantineError(f"quarantine_unexpected_finalization_entry:{name}")
        operation_id = name[:-5]
        if operation_id not in operations:
            raise QuarantineError(f"quarantine_orphan_finalization:{operation_id}")
        payload = capability.read_file("finalizations", name)
        finalization = _decode_canonical_json(payload, f"finalizations/{name}")
        finalizations[operation_id] = finalization
        finalization_bytes[operation_id] = payload

    finalized_operation_ids = _validate_finalization_chain(
        operations,
        operation_bytes,
        finalizations,
        finalization_bytes,
    )
    incomplete_ids = sorted(set(operations) - set(finalizations))
    if len(incomplete_ids) > 1:
        raise QuarantineError("quarantine_multiple_incomplete_operations")
    incomplete_operation_id = incomplete_ids[0] if incomplete_ids else None
    if incomplete_operation_id is not None:
        operation = operations[incomplete_operation_id]
        expected_prior_id = (
            None
            if not finalized_operation_ids
            else finalizations[finalized_operation_ids[-1]]["finalization_id"]
        )
        expected_prior_hash = (
            None
            if not finalized_operation_ids
            else _sha256_bytes(finalization_bytes[finalized_operation_ids[-1]])
        )
        if (
            operation.get("prior_finalization_id") != expected_prior_id
            or operation.get("prior_finalization_sha256") != expected_prior_hash
        ):
            raise QuarantineError("quarantine_incomplete_operation_not_at_head")

    receipt_cursor = 0
    proposal_cursor = 0
    previous_receipt_bytes = b""
    previous_proposal_bytes = b""
    for operation_id in finalized_operation_ids:
        operation = operations[operation_id]
        receipt_row = operation["receipt_row"]
        proposal_block = operation["proposal_rows"]
        _validate_ledger_record_shape(
            operation["pre_receipt_ledger"],
            _ledger_state(previous_receipt_bytes, receipt_rows[:receipt_cursor]),
            f"pre_receipt:{operation_id}",
        )
        _validate_ledger_record_shape(
            operation["pre_proposal_ledger"],
            _ledger_state(previous_proposal_bytes, proposal_rows[:proposal_cursor]),
            f"pre_proposal:{operation_id}",
        )
        if receipt_cursor >= len(receipt_rows) or receipt_rows[receipt_cursor] != receipt_row:
            raise QuarantineError(f"quarantine_operation_receipt_correlation_mismatch:{operation_id}")
        if proposal_rows[proposal_cursor : proposal_cursor + len(proposal_block)] != proposal_block:
            raise QuarantineError(f"quarantine_operation_proposal_correlation_mismatch:{operation_id}")
        receipt_cursor += 1
        proposal_cursor += len(proposal_block)
        previous_receipt_bytes += _canonical_jsonl_row(receipt_row)
        previous_proposal_bytes += b"".join(_canonical_jsonl_row(row) for row in proposal_block)
        _validate_ledger_record_shape(
            operation["post_receipt_ledger"],
            _ledger_state(previous_receipt_bytes, receipt_rows[:receipt_cursor]),
            f"post_receipt:{operation_id}",
        )
        _validate_ledger_record_shape(
            operation["post_proposal_ledger"],
            _ledger_state(previous_proposal_bytes, proposal_rows[:proposal_cursor]),
            f"post_proposal:{operation_id}",
        )
    if incomplete_operation_id is None:
        if receipt_cursor != len(receipt_rows) or proposal_cursor != len(proposal_rows):
            raise QuarantineError("quarantine_orphan_ledger_rows")
    else:
        incomplete = operations[incomplete_operation_id]
        _validate_ledger_record_shape(
            incomplete["pre_receipt_ledger"],
            _ledger_state(previous_receipt_bytes, receipt_rows[:receipt_cursor]),
            f"incomplete_pre_receipt:{incomplete_operation_id}",
        )
        _validate_ledger_record_shape(
            incomplete["pre_proposal_ledger"],
            _ledger_state(previous_proposal_bytes, proposal_rows[:proposal_cursor]),
            f"incomplete_pre_proposal:{incomplete_operation_id}",
        )
        expected_receipt_bytes = previous_receipt_bytes + _canonical_jsonl_row(
            incomplete["receipt_row"]
        )
        expected_proposal_bytes = previous_proposal_bytes + b"".join(
            _canonical_jsonl_row(row) for row in incomplete["proposal_rows"]
        )
        _validate_ledger_record_shape(
            incomplete["post_receipt_ledger"],
            _ledger_state(
                expected_receipt_bytes,
                receipt_rows[:receipt_cursor] + [incomplete["receipt_row"]],
            ),
            f"incomplete_post_receipt:{incomplete_operation_id}",
        )
        _validate_ledger_record_shape(
            incomplete["post_proposal_ledger"],
            _ledger_state(
                expected_proposal_bytes,
                proposal_rows[:proposal_cursor] + incomplete["proposal_rows"],
            ),
            f"incomplete_post_proposal:{incomplete_operation_id}",
        )
        expected_receipt_index = receipt_cursor + 1
        expected_receipt_prior = (
            None
            if receipt_cursor == 0
            else _sha256_canonical(receipt_rows[receipt_cursor - 1])
        )
        if (
            incomplete["receipt_row"].get("receipt_index") != expected_receipt_index
            or incomplete["receipt_row"].get("prior_receipt_row_sha256")
            != expected_receipt_prior
        ):
            raise QuarantineError("quarantine_incomplete_receipt_chain_mismatch")
        expected_proposal_prior = (
            None
            if proposal_cursor == 0
            else _sha256_canonical(proposal_rows[proposal_cursor - 1])
        )
        for offset, row in enumerate(incomplete["proposal_rows"]):
            if (
                row.get("proposal_ledger_index") != proposal_cursor + offset + 1
                or row.get("prior_proposal_row_sha256") != expected_proposal_prior
            ):
                raise QuarantineError("quarantine_incomplete_proposal_chain_mismatch")
            expected_proposal_prior = _sha256_canonical(row)
        if receipt_bytes not in {previous_receipt_bytes, expected_receipt_bytes}:
            raise QuarantineError("quarantine_incomplete_receipt_ledger_not_exact_prefix")
        allowed_proposal_prefixes = {previous_proposal_bytes}
        prefix = previous_proposal_bytes
        for row in incomplete["proposal_rows"]:
            prefix += _canonical_jsonl_row(row)
            allowed_proposal_prefixes.add(prefix)
        if proposal_bytes not in allowed_proposal_prefixes:
            raise QuarantineError("quarantine_incomplete_proposal_ledger_not_exact_prefix")

    finalized_payload_names = {
        f"{operations[operation_id]['payload_sha256']}.payload"
        for operation_id in finalized_operation_ids
    }
    allowed_payload_names = set(finalized_payload_names)
    if incomplete_operation_id is not None:
        allowed_payload_names.add(
            f"{operations[incomplete_operation_id]['payload_sha256']}.payload"
        )
    actual_payload_names = set(capability.list_directory("payloads"))
    if not finalized_payload_names <= actual_payload_names or not actual_payload_names <= allowed_payload_names:
        raise QuarantineError("quarantine_payload_entry_set_mismatch")
    for name in actual_payload_names:
        operation = next(
            value
            for value in operations.values()
            if name == f"{value['payload_sha256']}.payload"
        )
        payload = capability.read_file("payloads", name)
        if (
            len(payload) != operation["payload_size_bytes"]
            or _sha256_bytes(payload) != operation["payload_sha256"]
        ):
            raise QuarantineError("quarantine_payload_binding_mismatch")

    logical_size = 0
    for directory, names in (
        ("root", ["quarantine_manifest.json", "worker_output_receipts.jsonl", "frontier_node_proposals.jsonl"]),
        ("operations", capability.list_directory("operations")),
        ("finalizations", capability.list_directory("finalizations")),
        ("payloads", capability.list_directory("payloads")),
    ):
        for name in names:
            logical_size += capability.stat(directory, name).st_size

    return StoreView(
        manifest=manifest,
        manifest_bytes=manifest_bytes,
        manifest_sha256=manifest_sha256,
        receipt_rows=receipt_rows,
        receipt_bytes=receipt_bytes,
        proposal_rows=proposal_rows,
        proposal_bytes=proposal_bytes,
        operations=operations,
        operation_bytes=operation_bytes,
        finalizations=finalizations,
        finalization_bytes=finalization_bytes,
        finalized_operation_ids=finalized_operation_ids,
        incomplete_operation_id=incomplete_operation_id,
        logical_size_bytes=logical_size,
    )


def _valid_identifier(value: Any) -> bool:
    return isinstance(value, str) and re.fullmatch(IDENTIFIER_PATTERN, value) is not None


def _nonempty_string(value: Any, *, maximum_bytes: int = MAXIMUM_STRING_UTF8_BYTES) -> bool:
    return (
        isinstance(value, str)
        and bool(value.strip())
        and len(value.encode("utf-8")) <= maximum_bytes
    )


def _nonempty_string_list(value: Any) -> bool:
    return (
        isinstance(value, list)
        and 1 <= len(value) <= MAXIMUM_REFERENCE_COUNT
        and all(_nonempty_string(item) for item in value)
    )


def _json_pointer_resolves(document: Any, pointer: Any) -> bool:
    if not isinstance(pointer, str):
        return False
    if not pointer.startswith("/") or len(pointer.encode("utf-8")) > MAXIMUM_REFERENCE_UTF8_BYTES:
        return False
    current = document
    for raw_token in pointer[1:].split("/"):
        index = 0
        decoded: list[str] = []
        while index < len(raw_token):
            if raw_token[index] != "~":
                decoded.append(raw_token[index])
                index += 1
                continue
            if index + 1 >= len(raw_token) or raw_token[index + 1] not in {"0", "1"}:
                return False
            decoded.append("~" if raw_token[index + 1] == "0" else "/")
            index += 2
        token = "".join(decoded)
        if isinstance(current, dict):
            if token not in current:
                return False
            current = current[token]
        elif isinstance(current, list):
            if not token.isdecimal() or (len(token) > 1 and token.startswith("0")):
                return False
            item_index = int(token)
            if item_index >= len(current):
                return False
            current = current[item_index]
        else:
            return False
    return True


def _has_reserved_authority_field(value: Any) -> bool:
    if isinstance(value, dict):
        return any(
            key in RESERVED_AUTHORITY_FIELDS or _has_reserved_authority_field(child)
            for key, child in value.items()
        )
    if isinstance(value, list):
        return any(_has_reserved_authority_field(child) for child in value)
    return False


def _validate_typed_proposal(
    proposal: Any,
    envelope: dict[str, Any],
) -> list[str]:
    errors: list[str] = []
    if not isinstance(proposal, dict):
        return ["proposal_value_invalid"]
    proposal_class = proposal.get("proposal_class")
    if not isinstance(proposal_class, str) or proposal_class not in PROPOSAL_CLASSES:
        errors.append("proposal_class_unknown")
        expected_fields: frozenset[str] = frozenset()
    else:
        expected_fields = (
            frozenset({"proposal_class", "title", "evidence_refs"})
            | PROPOSAL_EXTRA_FIELDS[proposal_class]
        )
    if frozenset(proposal) != expected_fields:
        errors.append("proposal_field_set_mismatch")
    if _has_reserved_authority_field(proposal):
        errors.append("proposal_reserved_field")
    if not _nonempty_string(proposal.get("title"), maximum_bytes=MAXIMUM_TITLE_UTF8_BYTES):
        errors.append("proposal_value_invalid")
    references = proposal.get("evidence_refs")
    if not (
        isinstance(references, list)
        and 1 <= len(references) <= MAXIMUM_REFERENCE_COUNT
        and all(_json_pointer_resolves(envelope, reference) for reference in references)
    ):
        errors.append("evidence_ref_invalid")
    if proposal_class == "safe_task":
        if not (
            _nonempty_string(proposal.get("task"))
            and _nonempty_string_list(proposal.get("expected_artifacts"))
            and _nonempty_string_list(proposal.get("required_checks"))
        ):
            errors.append("proposal_value_invalid")
    elif proposal_class == "evidence_gap":
        if not (
            _nonempty_string(proposal.get("gap"))
            and _nonempty_string_list(proposal.get("missing_evidence"))
            and _nonempty_string(proposal.get("smallest_diagnostic"))
        ):
            errors.append("proposal_value_invalid")
    elif proposal_class == "protected_action_request":
        if not (
            _valid_identifier(proposal.get("action_id"))
            and _nonempty_string(proposal.get("justification"))
            and _nonempty_string(proposal.get("required_authority"))
        ):
            errors.append("proposal_value_invalid")
    elif proposal_class == "review_pending":
        if not all(
            _nonempty_string(proposal.get(key))
            for key in ("review_target", "review_question", "required_review_class")
        ):
            errors.append("proposal_value_invalid")
    elif proposal_class == "blocker_candidate":
        if not (
            _nonempty_string(proposal.get("blocker"))
            and _nonempty_string_list(proposal.get("observed_evidence"))
            and _nonempty_string(proposal.get("unblocker"))
        ):
            errors.append("proposal_value_invalid")
    elif proposal_class == "candidate_branch":
        if not (
            _nonempty_string(proposal.get("branch"))
            and _nonempty_string_list(proposal.get("supporting_evidence"))
            and _nonempty_string(proposal.get("falsifier"))
        ):
            errors.append("proposal_value_invalid")
    return _dedupe_codes(errors)


def _classify_envelope(safe_input: SafeInput, frozen: FrozenRun) -> ClassifiedEnvelope:
    if safe_input.parse_code == "input_not_json":
        return ClassifiedEnvelope(
            disposition="blocked_untyped_worker_output",
            rejection_reasons=["input_not_json"],
            worker_output_id=None,
            producer_claim=None,
            proposals=[],
        )
    if not isinstance(safe_input.parsed, dict):
        return ClassifiedEnvelope(
            disposition="blocked_untyped_worker_output",
            rejection_reasons=["input_json_root_not_object"],
            worker_output_id=None,
            producer_claim=None,
            proposals=[],
        )

    envelope = safe_input.parsed
    errors: list[str] = []
    if frozenset(envelope) != ENVELOPE_FIELDS:
        errors.append("envelope_field_set_mismatch")
    if envelope.get("schema_version") != WORKER_OUTPUT_ENVELOPE_SCHEMA_VERSION:
        errors.append("envelope_schema_version_mismatch")
    worker_output_id = envelope.get("worker_output_id")
    if not _valid_identifier(worker_output_id):
        errors.append("worker_output_id_invalid")
        worker_output_id = None
    producer_claim = envelope.get("producer_claim")
    if not (
        isinstance(producer_claim, dict)
        and frozenset(producer_claim) == {"producer_id", "invocation_id"}
        and _valid_identifier(producer_claim.get("producer_id"))
        and _valid_identifier(producer_claim.get("invocation_id"))
    ):
        errors.append("producer_claim_invalid")
        producer_claim = None
    run_binding = envelope.get("run_binding")
    if not isinstance(run_binding, dict) or frozenset(run_binding) != RUN_BINDING_FIELDS:
        errors.append("run_binding_field_set_mismatch")
    elif run_binding != frozen.run_binding:
        errors.append("run_binding_mismatch")
    if envelope.get("payload_class") != "structured_proposals":
        errors.append("payload_class_mismatch")
    if envelope.get("nonclaims") != list(ENVELOPE_NONCLAIMS):
        errors.append("nonclaims_mismatch")
    proposals = envelope.get("proposals")
    valid_proposal_list = (
        isinstance(proposals, list) and 1 <= len(proposals) <= MAXIMUM_PROPOSALS
    )
    if not valid_proposal_list:
        errors.append("proposals_invalid")
        proposals = []
    for proposal in proposals:
        errors.extend(_validate_typed_proposal(proposal, envelope))
    errors = _dedupe_codes(errors)
    if errors:
        return ClassifiedEnvelope(
            disposition="blocked_invalid_structured_envelope",
            rejection_reasons=errors,
            worker_output_id=worker_output_id,
            producer_claim=None,
            proposals=[],
        )
    return ClassifiedEnvelope(
        disposition="accepted_quarantined_structured_output",
        rejection_reasons=[],
        worker_output_id=worker_output_id,
        producer_claim=producer_claim,
        proposals=list(proposals),
    )


def _operation_for_payload(
    store: StoreView,
    frozen: FrozenRun,
    safe_input: SafeInput,
    classified: ClassifiedEnvelope,
) -> tuple[dict[str, Any], bytes, dict[str, Any]]:
    payload_sha256 = _sha256_bytes(safe_input.payload)
    operation_id = "qop_" + _sha256_canonical(
        [store.manifest_sha256, frozen.live_binding_hash, payload_sha256]
    )
    prior_operation_id = (
        store.finalized_operation_ids[-1] if store.finalized_operation_ids else None
    )
    prior_finalization = (
        store.finalizations[prior_operation_id] if prior_operation_id is not None else None
    )
    prior_finalization_bytes = (
        store.finalization_bytes[prior_operation_id] if prior_operation_id is not None else None
    )
    prior_receipt_hash = (
        None if not store.receipt_rows else _sha256_canonical(store.receipt_rows[-1])
    )
    prior_proposal_hash = (
        None if not store.proposal_rows else _sha256_canonical(store.proposal_rows[-1])
    )
    receipt_core = {
        "schema_version": WORKER_OUTPUT_RECEIPT_SCHEMA_VERSION,
        "receipt_index": len(store.receipt_rows) + 1,
        "operation_id": operation_id,
        "manifest_id": store.manifest["manifest_id"],
        "manifest_sha256": store.manifest_sha256,
        "prior_receipt_row_sha256": prior_receipt_hash,
        "live_binding_hash": frozen.live_binding_hash,
        "worker_output_id": classified.worker_output_id,
        "producer_claim": classified.producer_claim,
        "payload_sha256": payload_sha256,
        "payload_size_bytes": len(safe_input.payload),
        "payload_relative_path": f"payloads/{payload_sha256}.payload",
        "disposition": classified.disposition,
        "rejection_reasons": classified.rejection_reasons,
        "nonclaims": list(CONTROLLER_NONCLAIMS),
    }
    receipt_id = "qrcpt_" + _sha256_canonical([operation_id, receipt_core])
    proposal_rows: list[dict[str, Any]] = []
    for index, proposal in enumerate(classified.proposals):
        proposal_id = "qprop_" + _sha256_canonical([receipt_id, index, proposal])
        row = {
            "schema_version": FRONTIER_NODE_PROPOSAL_SCHEMA_VERSION,
            "proposal_id": proposal_id,
            "proposal_ledger_index": len(store.proposal_rows) + index + 1,
            "proposal_index_in_receipt": index,
            "operation_id": operation_id,
            "receipt_id": receipt_id,
            "prior_proposal_row_sha256": prior_proposal_hash,
            "manifest_id": store.manifest["manifest_id"],
            "live_binding_hash": frozen.live_binding_hash,
            "source_json_pointer": f"/proposals/{index}",
            "proposal_class": proposal["proposal_class"],
            "proposal_payload": proposal,
            "proposal_payload_sha256": _sha256_canonical(proposal),
            "nonclaims": list(CONTROLLER_NONCLAIMS),
        }
        proposal_rows.append(row)
        prior_proposal_hash = _sha256_canonical(row)
    receipt_row = {
        **receipt_core,
        "receipt_id": receipt_id,
        "proposal_ids": [row["proposal_id"] for row in proposal_rows],
    }
    receipt_append = _canonical_jsonl_row(receipt_row)
    proposal_append = b"".join(_canonical_jsonl_row(row) for row in proposal_rows)
    post_receipt_bytes = store.receipt_bytes + receipt_append
    post_proposal_bytes = store.proposal_bytes + proposal_append
    operation = {
        "schema_version": QUARANTINE_OPERATION_SCHEMA_VERSION,
        "operation_id": operation_id,
        "manifest_id": store.manifest["manifest_id"],
        "manifest_sha256": store.manifest_sha256,
        "prior_finalization_id": (
            None if prior_finalization is None else prior_finalization["finalization_id"]
        ),
        "prior_finalization_sha256": (
            None
            if prior_finalization_bytes is None
            else _sha256_bytes(prior_finalization_bytes)
        ),
        "live_binding_hash": frozen.live_binding_hash,
        "worker_output_id": classified.worker_output_id,
        "payload_sha256": payload_sha256,
        "payload_size_bytes": len(safe_input.payload),
        "payload_base64": base64.b64encode(safe_input.payload).decode("ascii"),
        "payload_relative_path": f"payloads/{payload_sha256}.payload",
        "disposition": classified.disposition,
        "rejection_reasons": classified.rejection_reasons,
        "receipt_row": receipt_row,
        "proposal_rows": proposal_rows,
        "pre_receipt_ledger": _ledger_state(
            store.receipt_bytes, store.receipt_rows
        ).as_dict(),
        "post_receipt_ledger": _ledger_state(
            post_receipt_bytes, store.receipt_rows + [receipt_row]
        ).as_dict(),
        "pre_proposal_ledger": _ledger_state(
            store.proposal_bytes, store.proposal_rows
        ).as_dict(),
        "post_proposal_ledger": _ledger_state(
            post_proposal_bytes, store.proposal_rows + proposal_rows
        ).as_dict(),
        "verified_run_comparator_hash": frozen.run_tree_manifest_sha256,
        "verified_authority_outputs_sha256": frozen.authority_outputs_sha256,
        "recovery_policy": "append_exact_stored_rows_then_finalize_else_block",
        "nonclaims": list(CONTROLLER_NONCLAIMS),
    }
    operation_bytes = _canonical_json(operation)
    finalization = _expected_finalization_from_operation(operation, operation_bytes)
    return operation, operation_bytes, finalization


def _result_payload(
    run_dir: Path,
    *,
    disposition: str,
    accepted: bool,
    rejection_reasons: list[str] | None = None,
    receipt_id: str | None = None,
    proposal_ids: list[str] | None = None,
    operation_id: str | None = None,
    manifest_id: str | None = None,
    idempotent_retry: bool = False,
    recovered: bool = False,
    errors: list[str] | None = None,
    attempted_targets: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "schema_version": QUARANTINE_INGEST_RESULT_SCHEMA_VERSION,
        "operation": "ingest_audit_replicate_worker_output",
        "run_dir": str(run_dir),
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "disposition": disposition,
        "rejection_reasons": list(rejection_reasons or []),
        "receipt_id": receipt_id,
        "proposal_ids": list(proposal_ids or []),
        "operation_id": operation_id,
        "manifest_id": manifest_id,
        "quarantine_root": str(_quarantine_root_for_run(run_dir)),
        "idempotent_retry": idempotent_retry,
        "recovered": recovered,
        "attempted_quarantine_targets": list(attempted_targets or []),
        "errors": list(errors or []),
        "nonclaims": list(CONTROLLER_NONCLAIMS),
    }


def _operation_result(
    run_dir: Path,
    operation: dict[str, Any],
    *,
    capability: _QuarantineCapability,
    idempotent_retry: bool = False,
    recovered: bool = False,
) -> dict[str, Any]:
    receipt = operation["receipt_row"]
    disposition = operation["disposition"]
    return _result_payload(
        run_dir,
        disposition=disposition,
        accepted=disposition == "accepted_quarantined_structured_output",
        rejection_reasons=operation["rejection_reasons"],
        receipt_id=receipt["receipt_id"],
        proposal_ids=receipt["proposal_ids"],
        operation_id=operation["operation_id"],
        manifest_id=operation["manifest_id"],
        idempotent_retry=idempotent_retry,
        recovered=recovered,
        attempted_targets=capability.attempted_targets,
    )


def _fault_if_requested(fault_after: str | None, step: str) -> None:
    if fault_after == step:
        raise OSError(f"synthetic_quarantine_interruption:{step}")


def _recover_incomplete_operation(
    capability: _QuarantineCapability,
    frozen: FrozenRun,
    store: StoreView,
    *,
    fault_after: str | None = None,
) -> dict[str, Any]:
    operation_id = store.incomplete_operation_id
    if operation_id is None:
        raise QuarantineError("quarantine_recovery_requested_without_operation")
    operation = store.operations[operation_id]
    operation_bytes = store.operation_bytes[operation_id]
    payload = base64.b64decode(operation["payload_base64"], validate=True)
    payload_name = f"{operation['payload_sha256']}.payload"
    capability.write_once("payloads", payload_name, payload, idempotent=True)
    _fault_if_requested(fault_after, "payload_fsync")

    pre_receipt_size = operation["pre_receipt_ledger"]["size_bytes"]
    post_receipt_bytes = (
        store.receipt_bytes[:pre_receipt_size]
        + _canonical_jsonl_row(operation["receipt_row"])
    )
    if store.receipt_bytes != post_receipt_bytes:
        if store.receipt_bytes != post_receipt_bytes[: len(store.receipt_bytes)]:
            raise QuarantineError("quarantine_recovery_receipt_prefix_mismatch")
        capability.append_exact(
            "worker_output_receipts.jsonl",
            store.receipt_bytes,
            post_receipt_bytes[len(store.receipt_bytes) :],
        )
        store.receipt_bytes = post_receipt_bytes
    _fault_if_requested(fault_after, "receipt_fsync")

    pre_proposal_size = operation["pre_proposal_ledger"]["size_bytes"]
    proposal_prefix = store.proposal_bytes[:pre_proposal_size]
    expected_prefixes = [proposal_prefix]
    for row in operation["proposal_rows"]:
        expected_prefixes.append(expected_prefixes[-1] + _canonical_jsonl_row(row))
    try:
        completed_rows = expected_prefixes.index(store.proposal_bytes)
    except ValueError as exc:
        raise QuarantineError("quarantine_recovery_proposal_prefix_mismatch") from exc
    for index, row in enumerate(operation["proposal_rows"][completed_rows:], start=completed_rows):
        row_bytes = _canonical_jsonl_row(row)
        capability.append_exact(
            "frontier_node_proposals.jsonl",
            store.proposal_bytes,
            row_bytes,
        )
        store.proposal_bytes += row_bytes
        _fault_if_requested(fault_after, f"proposal_row_{index}_fsync")
    _fault_if_requested(fault_after, "proposal_fsync")

    post_frozen = _freeze_run(frozen.run_dir)
    if post_frozen != frozen:
        raise QuarantineError("quarantine_recovery_run_comparator_changed")
    _fault_if_requested(fault_after, "post_run_verification")
    finalization = _expected_finalization_from_operation(operation, operation_bytes)
    capability.write_once(
        "finalizations",
        f"{operation_id}.json",
        _canonical_json(finalization),
        idempotent=True,
    )
    _fault_if_requested(fault_after, "finalization_fsync")
    return _operation_result(
        frozen.run_dir,
        operation,
        capability=capability,
        recovered=True,
    )


def _projected_new_size(
    store: StoreView,
    capability: _QuarantineCapability,
    operation: dict[str, Any],
    operation_bytes: bytes,
    finalization: dict[str, Any],
) -> int:
    payload_name = f"{operation['payload_sha256']}.payload"
    payload_increment = 0 if capability.exists("payloads", payload_name) else operation["payload_size_bytes"]
    receipt_increment = (
        operation["post_receipt_ledger"]["size_bytes"]
        - operation["pre_receipt_ledger"]["size_bytes"]
    )
    proposal_increment = (
        operation["post_proposal_ledger"]["size_bytes"]
        - operation["pre_proposal_ledger"]["size_bytes"]
    )
    return (
        store.logical_size_bytes
        + len(operation_bytes)
        + payload_increment
        + receipt_increment
        + proposal_increment
        + len(_canonical_json(finalization))
    )


def _existing_worker_output_conflict(
    store: StoreView,
    worker_output_id: str | None,
    operation_id: str,
) -> bool:
    if worker_output_id is None:
        return False
    return any(
        operation.get("worker_output_id") == worker_output_id
        and existing_id != operation_id
        for existing_id, operation in store.operations.items()
    )


def _empty_store_view(manifest: dict[str, Any], manifest_bytes: bytes) -> StoreView:
    return StoreView(
        manifest=manifest,
        manifest_bytes=manifest_bytes,
        manifest_sha256=_sha256_bytes(manifest_bytes),
        receipt_rows=[],
        receipt_bytes=b"",
        proposal_rows=[],
        proposal_bytes=b"",
        operations={},
        operation_bytes={},
        finalizations={},
        finalization_bytes={},
        finalized_operation_ids=[],
        incomplete_operation_id=None,
        logical_size_bytes=len(manifest_bytes),
    )


def _first_operation_projected_size(
    manifest: dict[str, Any],
    manifest_bytes: bytes,
    frozen: FrozenRun,
    screened: SafeInput,
) -> int:
    store = _empty_store_view(manifest, manifest_bytes)
    classified = _classify_envelope(screened, frozen)
    operation, operation_bytes, finalization = _operation_for_payload(
        store,
        frozen,
        screened,
        classified,
    )
    return (
        len(manifest_bytes)
        + len(operation_bytes)
        + operation["payload_size_bytes"]
        + operation["post_receipt_ledger"]["size_bytes"]
        + operation["post_proposal_ledger"]["size_bytes"]
        + len(_canonical_json(finalization))
    )


def ingest_audit_replicate_worker_output(
    run_dir: Path,
    input_path: Path,
    *,
    _fault_after: str | None = None,
) -> dict[str, Any]:
    screened = _safe_input_screen(input_path)
    if isinstance(screened, dict):
        return screened
    try:
        with _locked_run_and_quarantine(run_dir):
            frozen = _freeze_run(run_dir)
            manifest, manifest_bytes = _manifest_for_frozen_run(frozen)
            root = _quarantine_root_for_run(frozen.run_dir)
            if root.is_symlink():
                raise QuarantineError("quarantine_root_must_not_be_symlink")
            if not root.exists() and _first_operation_projected_size(
                manifest,
                manifest_bytes,
                frozen,
                screened,
            ) > MAXIMUM_QUARANTINE_BYTES:
                return _result_payload(
                    frozen.run_dir,
                    disposition="quarantine_capacity_rejected_no_write",
                    accepted=False,
                    rejection_reasons=["quarantine_capacity_exceeded"],
                    manifest_id=manifest["manifest_id"],
                )
            if root.exists():
                manifest_path = root / "quarantine_manifest.json"
                if manifest_path.is_symlink():
                    raise QuarantineError("quarantine_manifest_must_not_be_symlink")
                if manifest_path.exists():
                    capability = _QuarantineCapability.open_existing(frozen.run_dir)
                else:
                    capability = _QuarantineCapability.bootstrap(
                        frozen,
                        manifest_bytes,
                        fault_after=_fault_after,
                    )
            else:
                capability = _QuarantineCapability.bootstrap(
                    frozen,
                    manifest_bytes,
                    fault_after=_fault_after,
                )
            with capability:
                store = _read_store(capability, frozen)
                if store.incomplete_operation_id is not None:
                    return _recover_incomplete_operation(
                        capability,
                        frozen,
                        store,
                        fault_after=_fault_after,
                    )

                classified = _classify_envelope(screened, frozen)
                operation, operation_bytes, finalization = _operation_for_payload(
                    store,
                    frozen,
                    screened,
                    classified,
                )
                operation_id = operation["operation_id"]
                if (
                    store.logical_size_bytes > MAXIMUM_QUARANTINE_BYTES
                    or len(store.finalized_operation_ids) > MAXIMUM_FINALIZED_OPERATIONS
                ):
                    raise QuarantineError("quarantine_existing_store_over_capacity")
                if _existing_worker_output_conflict(
                    store,
                    classified.worker_output_id,
                    operation_id,
                ):
                    return _result_payload(
                        frozen.run_dir,
                        disposition="conflicting_worker_output_id_rejected_no_write",
                        accepted=False,
                        rejection_reasons=["conflicting_worker_output_id"],
                        operation_id=operation_id,
                        manifest_id=manifest["manifest_id"],
                        attempted_targets=capability.attempted_targets,
                    )
                if operation_id in store.finalizations:
                    return _operation_result(
                        frozen.run_dir,
                        store.operations[operation_id],
                        capability=capability,
                        idempotent_retry=True,
                    )
                if len(store.finalized_operation_ids) >= MAXIMUM_FINALIZED_OPERATIONS:
                    return _result_payload(
                        frozen.run_dir,
                        disposition="quarantine_capacity_rejected_no_write",
                        accepted=False,
                        rejection_reasons=["quarantine_capacity_exceeded"],
                        operation_id=operation_id,
                        manifest_id=manifest["manifest_id"],
                        attempted_targets=capability.attempted_targets,
                    )
                if (
                    _projected_new_size(
                        store,
                        capability,
                        operation,
                        operation_bytes,
                        finalization,
                    )
                    > MAXIMUM_QUARANTINE_BYTES
                ):
                    return _result_payload(
                        frozen.run_dir,
                        disposition="quarantine_capacity_rejected_no_write",
                        accepted=False,
                        rejection_reasons=["quarantine_capacity_exceeded"],
                        operation_id=operation_id,
                        manifest_id=manifest["manifest_id"],
                        attempted_targets=capability.attempted_targets,
                    )

                capability.write_once(
                    "operations",
                    f"{operation_id}.json",
                    operation_bytes,
                )
                _fault_if_requested(_fault_after, "operation_fsync")
                capability.write_once(
                    "payloads",
                    f"{operation['payload_sha256']}.payload",
                    screened.payload,
                    idempotent=True,
                )
                _fault_if_requested(_fault_after, "payload_fsync")
                capability.append_exact(
                    "worker_output_receipts.jsonl",
                    store.receipt_bytes,
                    _canonical_jsonl_row(operation["receipt_row"]),
                )
                _fault_if_requested(_fault_after, "receipt_fsync")
                proposal_prefix = store.proposal_bytes
                for index, row in enumerate(operation["proposal_rows"]):
                    row_bytes = _canonical_jsonl_row(row)
                    capability.append_exact(
                        "frontier_node_proposals.jsonl",
                        proposal_prefix,
                        row_bytes,
                    )
                    proposal_prefix += row_bytes
                    _fault_if_requested(_fault_after, f"proposal_row_{index}_fsync")
                _fault_if_requested(_fault_after, "proposal_fsync")

                post_frozen = _freeze_run(frozen.run_dir)
                if post_frozen != frozen:
                    raise QuarantineError("quarantine_ingest_run_comparator_changed")
                _fault_if_requested(_fault_after, "post_run_verification")
                capability.write_once(
                    "finalizations",
                    f"{operation_id}.json",
                    _canonical_json(finalization),
                )
                _fault_if_requested(_fault_after, "finalization_fsync")
                verified = _read_store(capability, frozen)
                if operation_id not in verified.finalized_operation_ids:
                    raise QuarantineError("quarantine_finalization_not_projectable")
                return _operation_result(
                    frozen.run_dir,
                    operation,
                    capability=capability,
                )
    except QuarantineError as exc:
        if str(exc) == "quarantine_lock_timeout":
            return _result_payload(
                run_dir,
                disposition="quarantine_lock_timeout_no_write",
                accepted=False,
                rejection_reasons=["quarantine_lock_timeout"],
            )
        return _result_payload(
            run_dir,
            disposition="quarantine_recovery_required",
            accepted=False,
            errors=[str(exc)],
        )
    except OSError as exc:
        return _result_payload(
            run_dir,
            disposition="quarantine_recovery_required",
            accepted=False,
            errors=[str(exc)],
        )


def project_audit_replicate_quarantine(run_dir: Path) -> dict[str, Any]:
    try:
        with _locked_run_and_quarantine(run_dir):
            frozen = _freeze_run(run_dir)
            root = _quarantine_root_for_run(frozen.run_dir)
            if not root.exists() and not root.is_symlink():
                return {
                    "schema_version": QUARANTINE_PROJECTION_SCHEMA_VERSION,
                    "operation": "project_audit_replicate_quarantine",
                    "run_dir": str(frozen.run_dir),
                    "status": "absent",
                    "accepted": True,
                    "manifest_id": None,
                    "receipts": [],
                    "proposals": [],
                    "finalized_operation_ids": [],
                    "errors": [],
                    "nonclaims": list(CONTROLLER_NONCLAIMS),
                }
            if root.is_symlink():
                raise QuarantineError("quarantine_root_must_not_be_symlink")
            with _QuarantineCapability.open_existing(frozen.run_dir) as capability:
                store = _read_store(capability, frozen)
                if store.incomplete_operation_id is not None:
                    raise QuarantineError("quarantine_incomplete_operation_unprojected")
                return {
                    "schema_version": QUARANTINE_PROJECTION_SCHEMA_VERSION,
                    "operation": "project_audit_replicate_quarantine",
                    "run_dir": str(frozen.run_dir),
                    "status": "accepted",
                    "accepted": True,
                    "manifest_id": store.manifest["manifest_id"],
                    "receipts": store.receipt_rows,
                    "proposals": store.proposal_rows,
                    "finalized_operation_ids": store.finalized_operation_ids,
                    "logical_size_bytes": store.logical_size_bytes,
                    "coherent_local_history_rewrite_detection": "not_claimed_without_external_head",
                    "errors": [],
                    "nonclaims": list(CONTROLLER_NONCLAIMS),
                }
    except (QuarantineError, OSError, FileNotFoundError) as exc:
        return {
            "schema_version": QUARANTINE_PROJECTION_SCHEMA_VERSION,
            "operation": "project_audit_replicate_quarantine",
            "run_dir": str(run_dir),
            "status": "blocked",
            "accepted": False,
            "manifest_id": None,
            "receipts": [],
            "proposals": [],
            "finalized_operation_ids": [],
            "errors": [str(exc)],
            "nonclaims": list(CONTROLLER_NONCLAIMS),
        }
