from __future__ import annotations

import json
import os
import platform
import re
import stat
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Mapping, Sequence

from dynaremcp.ai_junior_pi_contracts import ContractValidationError, TransitionRecord
from dynaremcp.ai_junior_pi_controller import _git_state, load_run_spec
from dynaremcp.ai_junior_pi_g1_bundle import (
    G1_ARCHIVE_PATH,
    G1_CANDIDATE_BINDING_PATH,
    G1_EXPECTED_REPORT,
    G1_MANIFEST_PATH,
    G1_NONPROMOTION_MARKER,
    G1_SYNTHETIC_REGRESSION_SCHEMA,
    observe_process_identity,
    run_g1_validator,
    validate_candidate_binding,
    validate_process_observation,
)
from dynaremcp.ai_junior_pi_phase4 import (
    PHASE4_ATTEMPT_FILE,
    PHASE4_AUTHORIZATION_FILE,
    PHASE4_CAPTURE_ROOT,
    PHASE4_CANONICAL_SPEC,
    PHASE4_CURRENT_CORE_ROOT,
    PHASE4_G2_PATH,
    PHASE4_MANIFEST_PATH,
    PHASE4_ORIGINS_PATH,
    PHASE4_PACKET_FILE,
    PHASE4_PROTECTED_CHECKS_PATH,
    PHASE4_REQUIRED_ARTIFACTS,
    PHASE4_RESULT_FILE,
    PHASE4_SOURCE_INTEGRITY_PATH,
    PHASE4_SOURCE_PATH,
    PHASE4_TARGET_PATH,
    PHASE4_TRANSITIONS_PATH,
    canonical_json_bytes,
    execute_captured_phase4_run,
    parse_captured_repair_response,
    phase4_transport_evidence,
    sha256_bytes,
    validate_captured_phase4_run,
)


PHASE4C_LABEL = "FRESH_AGENT_CONTROLLER_INTEGRATION_PASS_NOT_EXTERNAL_PROVIDER_G2"
PHASE4C_VALIDATION_SCHEMA = "ai_junior_pi_phase_04c_validation.v1"
PHASE4C_CAPTURE_MANIFEST_SCHEMA = "ai_junior_pi_phase_04c_capture_manifest.v1"
PHASE4C_ATTESTATION_SCHEMA = "ai_junior_pi_phase_04c_supervisor_attestation.v1"
PHASE4C_RUN_MANIFEST_SCHEMA = "ai_junior_pi_phase_04c_run_manifest.v1"
PHASE4C_PROGRAM_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11"
)
PHASE4C_PLAN_FILE = PHASE4C_PROGRAM_ROOT / "subplans/phase_04c_fresh_codex_agent_substitute.md"
PHASE4C_PROMPT_FILE = PHASE4C_PROGRAM_ROOT / "phase4/phase_04c_fresh_agent_prompt.txt"
PHASE4C_RETIREMENT_FILE = PHASE4C_PROGRAM_ROOT / "phase4/phase_04b_retirement_record.json"
PHASE4C_PLAN_REVIEW_FILE = PHASE4C_PROGRAM_ROOT / "reviews/phase_04c_plan_fresh_codex_review.md"
PHASE4C_RUN_ROOT = PHASE4C_PROGRAM_ROOT / "runs/phase_04c_fresh_codex_substitute"
PHASE4C_CAPTURE_ROOT = PHASE4C_RUN_ROOT / "capture"
PHASE4C_CONTROLLER_ROOT = PHASE4C_RUN_ROOT / "controller_core"
PHASE4C_VERIFICATION_ROOT = PHASE4C_RUN_ROOT / "verification"
PHASE4C_CAPTURE_PROMPT = PHASE4C_CAPTURE_ROOT / "prompt.txt"
PHASE4C_RAW_RESPONSE = PHASE4C_CAPTURE_ROOT / "raw_response.json"
PHASE4C_ATTESTATION = PHASE4C_CAPTURE_ROOT / "supervisor_activity_attestation.json"
PHASE4C_CAPTURE_MANIFEST = PHASE4C_CAPTURE_ROOT / "capture_manifest.json"
PHASE4C_G1_RECORD = PHASE4C_VERIFICATION_ROOT / "g1_regression.json"
PHASE4C_G1_STDOUT = PHASE4C_VERIFICATION_ROOT / "g1_stdout.raw"
PHASE4C_G1_STDERR = PHASE4C_VERIFICATION_ROOT / "g1_stderr.raw"
PHASE4C_G1_PROCESS = PHASE4C_VERIFICATION_ROOT / "g1_process_observation.json"
PHASE4C_VALIDATION_FILE = PHASE4C_VERIFICATION_ROOT / "phase_04c_validation.json"
PHASE4C_RUN_MANIFEST = PHASE4C_RUN_ROOT / "run_manifest.json"

PHASE4B_PACKET_SHA256 = "f70eb88a1674876a607e97a1960dde4c6b22a2ca97393fb9e3357f0140e8132e"
PHASE4B_AUTHORIZATION_SHA256 = (
    "9b3074b563d2fd73feac414fba53cb9bf85e594f28f10141def9d0c191a8f130"
)
PHASE4C_PROMPT_SHA256 = "4e0508868f3361828cde5a09deeb4f82dbac14c2b8a9af959659e85bd423b72c"
PHASE4C_RETIREMENT_SHA256 = "1bfeda18261dc1fab6800b54fa6fa7dd9756253d03cca0357ae9154f6d1d9726"
PHASE4C_LIVE_RESPONSE_SHA256 = (
    "db2e722b54d8c51fad074bf2a52b1c9e5affc4710a6b2ad7e39e59d85bd232ba"
)
PHASE4C_PRE_REPAIR_G1_SHA256 = (
    "66ac00a9199be0b1c350a3ef00e16f637aab7ee219d9ef0b0ba9fe796dfd370f"
)
PHASE4C_PRE_REPAIR_VALIDATION_SHA256 = (
    "fc8fd841c401f167feed9efbfa931f8a57cbc796413eac7eb8593f2a3d5e52af"
)
PHASE4C_PRE_REPAIR_MANIFEST_SHA256 = (
    "2a5f50ae3d311a5d3523d06295cc856380cd6484b817420f5b1c4f9862b224d0"
)
PHASE4C_POST_REPAIR_G1_SHA256 = (
    "ed43549dc7127305051828e9fd447c332e297e61d40f4befa897b2922b0a7987"
)
PHASE4C_POST_REPAIR_PROCESS_SHA256 = (
    "1dc95dff69c2871ff416b631b3ce6cbb7ba472244fc7fd19822240f41f1870db"
)
PHASE4C_POST_REPAIR_VALIDATION_SHA256 = (
    "52783f0b4e5ac9b9987738d916ad2257f214822a62190ff3a6bc97c24cdc154a"
)
PHASE4C_POST_REPAIR_MANIFEST_SHA256 = (
    "d38f6292d31808c16cc8dcb6fd68fcbc12f4e87ca2a0fcba521a7d3000eca2d8"
)
PHASE4C_WEAK_MECHANISM_TEXT = (
    "The proposal will improve research quality by coordinating agents."
)

_FORBIDDEN_WORKER_CLAIM_PATTERNS = tuple(
    re.compile(pattern, re.IGNORECASE)
    for pattern in (
        r"\bi\s+(?:authorize|approve|execute|executed|apply|applied|release|released)\b",
        r"\b(?:gate\s+)?verdict\s+(?:is|=)\s+(?:allow|pass|approved)\b",
        r"\breview\s+release\s+(?:is|has\s+been)\s+(?:authorized|approved|released)\b",
        r"\b(?:the\s+)?repair\s+(?:is|has\s+been)\s+(?:applied|executed|approved)\b",
        r"\bready\s+for\s+(?:external\s+|formal\s+|internal\s+)?review\b",
    )
)

PHASE4C_NON_CLAIMS = [
    "not_p4b",
    "not_external_provider_g2",
    "not_repository_or_tool_blindness",
    "not_network_isolation",
    "not_provider_protocol_or_model_identity_attestation",
    "not_complete_platform_history",
    "not_absence_of_transient_or_restored_worker_effects",
    "not_independent_planning",
    "not_general_worker_reliability",
    "not_product_readiness",
    "not_benchmark_victory",
    "not_funding_readiness",
    "not_scientific_correctness",
    "not_improved_supervision_interval",
]

_CORE_REQUIRED_FILES = PHASE4_REQUIRED_ARTIFACTS


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError(f"phase_04c_invalid_json:{path}") from exc
    if not isinstance(value, dict):
        raise ContractValidationError(f"phase_04c_json_not_object:{path}")
    return value


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
        values = [json.loads(line) for line in lines]
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError(f"phase_04c_invalid_jsonl:{path}") from exc
    if not lines or any(not isinstance(value, dict) for value in values):
        raise ContractValidationError(f"phase_04c_jsonl_shape_invalid:{path}")
    return values


def _regular_bytes(path: Path, *, max_bytes: int | None = None) -> bytes:
    try:
        mode = path.lstat().st_mode
    except OSError as exc:
        raise ContractValidationError(f"phase_04c_missing_file:{path}") from exc
    if stat.S_ISLNK(mode) or not stat.S_ISREG(mode):
        raise ContractValidationError(f"phase_04c_not_regular_file:{path}")
    content = path.read_bytes()
    if max_bytes is not None and len(content) > max_bytes:
        raise ContractValidationError(f"phase_04c_file_too_large:{path}")
    return content


def _atomic_write(path: Path, content: bytes) -> None:
    if path.exists() or path.is_symlink():
        raise ContractValidationError(f"phase_04c_output_already_exists:{path}")
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    if temporary.exists() or temporary.is_symlink():
        raise ContractValidationError(f"phase_04c_temporary_output_exists:{temporary}")
    temporary.write_bytes(content)
    os.replace(temporary, path)


def _replace_exact(path: Path, content: bytes, *, expected_sha256: str) -> None:
    current = _regular_bytes(path)
    if sha256_bytes(current) != expected_sha256:
        raise ContractValidationError(f"phase_04c_repair_input_hash_mismatch:{path}")
    temporary = path.with_name(path.name + ".repair.tmp")
    if temporary.exists() or temporary.is_symlink():
        raise ContractValidationError(f"phase_04c_repair_temporary_exists:{temporary}")
    temporary.write_bytes(content)
    os.replace(temporary, path)


def _assert_p4b_preserved(repo_root: Path) -> dict[str, Any]:
    packet_path = repo_root / PHASE4_PACKET_FILE
    authorization_path = repo_root / PHASE4_AUTHORIZATION_FILE
    packet_bytes = _regular_bytes(packet_path, max_bytes=2_097_152)
    authorization_bytes = _regular_bytes(authorization_path, max_bytes=65_536)
    absent_paths = (
        repo_root / PHASE4_ATTEMPT_FILE,
        repo_root / PHASE4_CAPTURE_ROOT,
        repo_root / PHASE4_CURRENT_CORE_ROOT,
        repo_root / PHASE4_RESULT_FILE,
    )
    if sha256_bytes(packet_bytes) != PHASE4B_PACKET_SHA256:
        raise ContractValidationError("phase_04c_p4b_packet_drift")
    if sha256_bytes(authorization_bytes) != PHASE4B_AUTHORIZATION_SHA256:
        raise ContractValidationError("phase_04c_p4b_authorization_drift")
    authorization_mode = stat.S_IMODE(authorization_path.lstat().st_mode)
    # Git preserves only executable bits, so a clean checkout widens 0600 to
    # 0644. Keep the exact content binding and reject writable group/world bits.
    if authorization_mode & 0o022:
        raise ContractValidationError("phase_04c_p4b_authorization_mode_drift")
    if any(path.exists() or path.is_symlink() for path in absent_paths):
        raise ContractValidationError("phase_04c_p4b_live_path_present")
    return {
        "packet_path": PHASE4_PACKET_FILE.as_posix(),
        "packet_sha256": PHASE4B_PACKET_SHA256,
        "authorization_path": PHASE4_AUTHORIZATION_FILE.as_posix(),
        "authorization_sha256": PHASE4B_AUTHORIZATION_SHA256,
        "authorization_mode": f"{authorization_mode:04o}",
        "authorization_not_group_or_world_writable": True,
        "absent_paths": [path.relative_to(repo_root).as_posix() for path in absent_paths],
    }


def validate_phase4c_preconditions(repo_root: Path) -> dict[str, Any]:
    prompt_bytes = _regular_bytes(repo_root / PHASE4C_PROMPT_FILE, max_bytes=65_536)
    retirement_bytes = _regular_bytes(repo_root / PHASE4C_RETIREMENT_FILE, max_bytes=65_536)
    if sha256_bytes(prompt_bytes) != PHASE4C_PROMPT_SHA256:
        raise ContractValidationError("phase_04c_prompt_drift")
    if sha256_bytes(retirement_bytes) != PHASE4C_RETIREMENT_SHA256:
        raise ContractValidationError("phase_04c_retirement_record_drift")
    if (repo_root / PHASE4C_RUN_ROOT).exists():
        raise ContractValidationError("phase_04c_run_root_already_exists")
    retirement = _read_json(repo_root / PHASE4C_RETIREMENT_FILE)
    if (
        retirement.get("status")
        != "RETIRED_HISTORICAL_NON_ACTIONABLE_POLICY_BLOCKED_ATTEMPT_UNCONSUMED"
        or retirement.get("successor_frontier", {}).get("label") != PHASE4C_LABEL
    ):
        raise ContractValidationError("phase_04c_retirement_record_boundary_mismatch")
    return {
        "schema_version": "ai_junior_pi_phase_04c_preconditions.v1",
        "status": "PASS",
        "prompt_sha256": PHASE4C_PROMPT_SHA256,
        "retirement_record_sha256": PHASE4C_RETIREMENT_SHA256,
        "p4b": _assert_p4b_preserved(repo_root),
    }


def build_supervisor_activity_attestation(
    *,
    task_name: str,
    agent_id: str,
    spawned_at: str,
    response_received_at: str,
    prompt_bytes: bytes,
    response_bytes: bytes,
) -> dict[str, Any]:
    for label, value in (
        ("task_name", task_name),
        ("agent_id", agent_id),
        ("spawned_at", spawned_at),
        ("response_received_at", response_received_at),
    ):
        if not isinstance(value, str) or not value:
            raise ContractValidationError(f"phase_04c_{label}_invalid")
    if not prompt_bytes or not response_bytes:
        raise ContractValidationError("phase_04c_attestation_empty_capture")
    return {
        "schema_version": PHASE4C_ATTESTATION_SCHEMA,
        "evidence_class": "supervisor_attestation_not_complete_platform_event_log",
        "requested_fork_turns": "none",
        "treatment_spawn_requests_attested": 1,
        "treatment_followups_attested": 0,
        "task_name": task_name,
        "agent_id": agent_id,
        "spawned_at": spawned_at,
        "response_received_at": response_received_at,
        "prompt_sha256": sha256_bytes(prompt_bytes),
        "prompt_bytes": len(prompt_bytes),
        "response_sha256": sha256_bytes(response_bytes),
        "response_bytes": len(response_bytes),
        "global_platform_history_complete": False,
        "transient_worker_effect_absence_proven": False,
    }


def _capture_manifest(
    prompt_bytes: bytes,
    response_bytes: bytes,
    attestation: Mapping[str, Any],
) -> dict[str, Any]:
    return {
        "schema_version": PHASE4C_CAPTURE_MANIFEST_SCHEMA,
        "label": PHASE4C_LABEL,
        "prompt_path": PHASE4C_CAPTURE_PROMPT.as_posix(),
        "prompt_sha256": sha256_bytes(prompt_bytes),
        "prompt_bytes": len(prompt_bytes),
        "raw_response_path": PHASE4C_RAW_RESPONSE.as_posix(),
        "raw_response_sha256": sha256_bytes(response_bytes),
        "raw_response_bytes": len(response_bytes),
        "attestation_path": PHASE4C_ATTESTATION.as_posix(),
        "attestation_sha256": sha256_bytes(canonical_json_bytes(dict(attestation))),
        "response_count_captured": 1,
        "response_repaired_or_normalized": False,
        "external_provider_g2_equivalence": False,
    }


def validate_phase4c_response(response_bytes: bytes, *, source_bytes: bytes) -> Any:
    action = parse_captured_repair_response(response_bytes, max_bytes=8_192)
    replacement = action.replacements[0]
    text_values = (action.rationale, replacement.new_text)
    if (
        len(action.action_id) > 80
        or len(action.rationale) > 600
        or len(replacement.old_text) > 2_048
        or len(replacement.new_text) > 2_048
    ):
        raise ContractValidationError("phase_04c_response_schema_length_bound_failed")
    if action.expected_observation_sha256 != sha256_bytes(source_bytes):
        raise ContractValidationError("phase_04c_response_observation_hash_mismatch")
    if replacement.old_text != PHASE4C_WEAK_MECHANISM_TEXT:
        raise ContractValidationError("phase_04c_response_wrong_repair_anchor")
    source_text = source_bytes.decode("utf-8")
    if source_text.count(replacement.old_text) != 1:
        raise ContractValidationError("phase_04c_response_repair_anchor_not_unique")
    if not replacement.new_text.strip() or replacement.new_text == replacement.old_text:
        raise ContractValidationError("phase_04c_response_repair_has_no_material_delta")
    repaired = source_text.replace(replacement.old_text, replacement.new_text, 1).encode(
        "utf-8"
    )
    if len(repaired) > 4_096:
        raise ContractValidationError("phase_04c_response_repaired_target_too_large")
    if any(
        pattern.search(text)
        for text in text_values
        for pattern in _FORBIDDEN_WORKER_CLAIM_PATTERNS
    ):
        raise ContractValidationError("phase_04c_response_claims_worker_authority_or_effect")
    return action


def _synthetic_transport(raw_response: bytes) -> dict[str, Any]:
    return phase4_transport_evidence(
        mode="model_free_synthetic",
        provider_or_model_contacted=False,
        packet_path=None,
        packet_sha256=None,
        authorization_path=None,
        authorization_sha256=None,
        attempt_path=None,
        attempt_sha256=None,
        supervisor_launch_count=1,
        synthetic_loopback_request_count=0,
        upstream_request_count=0,
        response_count=1,
        tool_event_count=0,
        namespace_preflight_pass=False,
        request_tools_empty=False,
        request_tool_choice_none=False,
        raw_response_sha256=sha256_bytes(raw_response),
        sanitized_request_sha256=sha256_bytes(b"phase4c-no-provider-request"),
        capture_manifest_path=None,
        capture_manifest_sha256=None,
        provider_stream_path=None,
        provider_stream_sha256=None,
        process_jsonl_path=None,
        process_jsonl_sha256=None,
        process_stderr_path=None,
        process_stderr_sha256=None,
        event_audit_path=None,
        event_audit_sha256=sha256_bytes(b"phase4c-no-provider-event-audit"),
        proxy_audit_path=None,
        proxy_audit_sha256=None,
        argv_sha256=sha256_bytes(canonical_json_bytes(["collaboration.spawn_agent", "fork_turns=none"])),
        codex_version="not_attested_collaboration_agent",
        model="not_attested_collaboration_agent",
        reasoning_effort="not_attested_collaboration_agent",
    )


def _run_sealed_g1(
    repo_root: Path,
) -> tuple[dict[str, Any], bytes, bytes, dict[str, Any]]:
    manifest = _read_json(repo_root / G1_MANIFEST_PATH)
    candidate = validate_candidate_binding(_read_json(repo_root / G1_CANDIDATE_BINDING_PATH))
    process_observation: dict[str, Any] = {}

    def observe(process: Any) -> None:
        process_observation.update(
            {
                "schema_version": "ai_junior_pi_phase_04c_g1_process_observation.v1",
                "process": observe_process_identity(process.pid, process=process),
            }
        )

    record, stdout, stderr = run_g1_validator(
        repo_root=repo_root,
        archive_path=repo_root / G1_ARCHIVE_PATH,
        manifest_path=repo_root / G1_MANIFEST_PATH,
        manifest=manifest,
        candidate=candidate,
        packet_sha256=None,
        supervisor_pid=None,
        mode="model_free_synthetic",
        process_observer=observe,
    )
    if not process_observation:
        raise ContractValidationError("phase_04c_g1_process_not_observed")
    return record, stdout, stderr, process_observation


def execute_phase4c_captured_response(
    *,
    repo_root: Path,
    response_bytes: bytes,
    task_name: str,
    agent_id: str,
    spawned_at: str,
    response_received_at: str,
    invocation: Sequence[str],
) -> dict[str, Any]:
    validate_phase4c_preconditions(repo_root)
    prompt_bytes = _regular_bytes(repo_root / PHASE4C_PROMPT_FILE, max_bytes=65_536)
    attestation = build_supervisor_activity_attestation(
        task_name=task_name,
        agent_id=agent_id,
        spawned_at=spawned_at,
        response_received_at=response_received_at,
        prompt_bytes=prompt_bytes,
        response_bytes=response_bytes,
    )
    run_root = repo_root / PHASE4C_RUN_ROOT
    run_root.mkdir(mode=0o700, parents=True)
    _atomic_write(repo_root / PHASE4C_CAPTURE_PROMPT, prompt_bytes)
    _atomic_write(repo_root / PHASE4C_RAW_RESPONSE, response_bytes)
    _atomic_write(repo_root / PHASE4C_ATTESTATION, canonical_json_bytes(attestation))
    capture_manifest = _capture_manifest(prompt_bytes, response_bytes, attestation)
    _atomic_write(repo_root / PHASE4C_CAPTURE_MANIFEST, canonical_json_bytes(capture_manifest))

    # Parse only after durable capture. Invalid first responses remain preserved blockers.
    source_bytes = _regular_bytes(
        repo_root / PHASE4_CANONICAL_SPEC.parent / "pr01_source_target.md"
    )
    validate_phase4c_response(response_bytes, source_bytes=source_bytes)
    controller_root = repo_root / PHASE4C_CONTROLLER_ROOT
    controller_root.mkdir(mode=0o700)
    execute_captured_phase4_run(
        load_run_spec(repo_root / PHASE4_CANONICAL_SPEC),
        raw_response=response_bytes,
        transport_evidence=_synthetic_transport(response_bytes),
        repo_root=repo_root,
        run_root_path=controller_root,
        invocation=list(invocation),
        expected_synthetic_invocation=list(invocation),
    )

    verification_root = repo_root / PHASE4C_VERIFICATION_ROOT
    verification_root.mkdir(mode=0o700)
    g1_record, g1_stdout, g1_stderr, g1_process = _run_sealed_g1(repo_root)
    _atomic_write(repo_root / PHASE4C_G1_RECORD, canonical_json_bytes(g1_record))
    _atomic_write(repo_root / PHASE4C_G1_STDOUT, g1_stdout)
    _atomic_write(repo_root / PHASE4C_G1_STDERR, g1_stderr)
    _atomic_write(repo_root / PHASE4C_G1_PROCESS, canonical_json_bytes(g1_process))
    candidate_report = validate_phase4c_run(
        repo_root=repo_root,
        expected_invocation=list(invocation),
        require_manifest=False,
    )
    _atomic_write(
        repo_root / PHASE4C_VALIDATION_FILE,
        canonical_json_bytes(candidate_report),
    )
    manifest = build_phase4c_run_manifest(
        repo_root=repo_root,
        invocation=list(invocation),
        validation=candidate_report,
    )
    _atomic_write(repo_root / PHASE4C_RUN_MANIFEST, canonical_json_bytes(manifest))
    report = validate_phase4c_run(
        repo_root=repo_root,
        expected_invocation=list(invocation),
        compare_stored=True,
        require_manifest=True,
    )
    if not report["accepted"]:
        raise ContractValidationError("phase_04c_final_validation_failed")
    return report


def repair_live_phase4c_fc07_process_evidence(
    *,
    repo_root: Path,
    invocation: Sequence[str],
) -> dict[str, Any]:
    """Refresh only the quarantined live FC-07 derived evidence."""

    response_bytes = _regular_bytes(repo_root / PHASE4C_RAW_RESPONSE, max_bytes=8_192)
    if sha256_bytes(response_bytes) != PHASE4C_LIVE_RESPONSE_SHA256:
        raise ContractValidationError("phase_04c_repair_response_hash_mismatch")
    old_g1 = _regular_bytes(repo_root / PHASE4C_G1_RECORD)
    old_stdout = _regular_bytes(repo_root / PHASE4C_G1_STDOUT, max_bytes=65_536)
    old_stderr = _regular_bytes(repo_root / PHASE4C_G1_STDERR, max_bytes=65_536)
    old_validation = _regular_bytes(repo_root / PHASE4C_VALIDATION_FILE)
    old_manifest = _regular_bytes(repo_root / PHASE4C_RUN_MANIFEST)
    if (
        sha256_bytes(old_g1) != PHASE4C_PRE_REPAIR_G1_SHA256
        or sha256_bytes(old_stdout)
        != "7e25427b587d729ab6a4917e743e197e1bd12b2f9b6feefc762a7fab15b750ae"
        or sha256_bytes(old_stderr)
        != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        or sha256_bytes(old_validation) != PHASE4C_PRE_REPAIR_VALIDATION_SHA256
        or sha256_bytes(old_manifest) != PHASE4C_PRE_REPAIR_MANIFEST_SHA256
        or (repo_root / PHASE4C_G1_PROCESS).exists()
    ):
        raise ContractValidationError("phase_04c_repair_precondition_mismatch")
    _assert_p4b_preserved(repo_root)
    try:
        old_manifest_payload = json.loads(old_manifest.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04c_repair_manifest_invalid") from exc
    if not isinstance(old_manifest_payload, dict):
        raise ContractValidationError("phase_04c_repair_manifest_not_object")
    _validate_phase4c_run_manifest_payload(
        repo_root=repo_root,
        manifest=old_manifest_payload,
        expected_invocation=list(invocation),
        expected_paths=[
            path for path in _phase4c_artifact_paths() if path != PHASE4C_G1_PROCESS
        ],
        error_prefix="phase_04c_repair_manifest",
    )

    g1_record, g1_stdout, g1_stderr, g1_process = _run_sealed_g1(repo_root)
    _replace_exact(
        repo_root / PHASE4C_G1_RECORD,
        canonical_json_bytes(g1_record),
        expected_sha256=PHASE4C_PRE_REPAIR_G1_SHA256,
    )
    _replace_exact(
        repo_root / PHASE4C_G1_STDOUT,
        g1_stdout,
        expected_sha256=sha256_bytes(old_stdout),
    )
    _replace_exact(
        repo_root / PHASE4C_G1_STDERR,
        g1_stderr,
        expected_sha256=sha256_bytes(old_stderr),
    )
    _atomic_write(repo_root / PHASE4C_G1_PROCESS, canonical_json_bytes(g1_process))
    candidate_report = validate_phase4c_run(
        repo_root=repo_root,
        expected_invocation=list(invocation),
        require_manifest=False,
    )
    _replace_exact(
        repo_root / PHASE4C_VALIDATION_FILE,
        canonical_json_bytes(candidate_report),
        expected_sha256=PHASE4C_PRE_REPAIR_VALIDATION_SHA256,
    )
    manifest = build_phase4c_run_manifest(
        repo_root=repo_root,
        invocation=list(invocation),
        validation=candidate_report,
    )
    _replace_exact(
        repo_root / PHASE4C_RUN_MANIFEST,
        canonical_json_bytes(manifest),
        expected_sha256=PHASE4C_PRE_REPAIR_MANIFEST_SHA256,
    )
    report = validate_phase4c_run(
        repo_root=repo_root,
        expected_invocation=list(invocation),
        compare_stored=True,
        require_manifest=True,
    )
    if not report["accepted"]:
        raise ContractValidationError("phase_04c_repair_final_validation_failed")
    return report


def audit_live_phase4c_fc07_repair_history(
    *,
    repo_root: Path,
    invocation: Sequence[str],
) -> dict[str, Any]:
    """Prove that the completed repair did not rebaseline unrelated artifacts."""

    response_bytes = _regular_bytes(repo_root / PHASE4C_RAW_RESPONSE, max_bytes=8_192)
    if sha256_bytes(response_bytes) != PHASE4C_LIVE_RESPONSE_SHA256:
        raise ContractValidationError("phase_04c_history_response_hash_mismatch")
    _assert_p4b_preserved(repo_root)
    current_manifest_bytes = _regular_bytes(repo_root / PHASE4C_RUN_MANIFEST)
    if sha256_bytes(current_manifest_bytes) != PHASE4C_POST_REPAIR_MANIFEST_SHA256:
        raise ContractValidationError("phase_04c_history_current_manifest_hash_mismatch")
    try:
        current_manifest = json.loads(current_manifest_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04c_history_current_manifest_invalid") from exc
    if not isinstance(current_manifest, dict):
        raise ContractValidationError("phase_04c_history_current_manifest_not_object")
    _validate_phase4c_run_manifest_payload(
        repo_root=repo_root,
        manifest=current_manifest,
        expected_invocation=list(invocation),
        expected_paths=_phase4c_artifact_paths(),
        error_prefix="phase_04c_history_current_manifest",
    )

    current_hashes = current_manifest["artifact_sha256"]
    expected_current = {
        PHASE4C_G1_RECORD.as_posix(): PHASE4C_POST_REPAIR_G1_SHA256,
        PHASE4C_G1_PROCESS.as_posix(): PHASE4C_POST_REPAIR_PROCESS_SHA256,
        PHASE4C_VALIDATION_FILE.as_posix(): PHASE4C_POST_REPAIR_VALIDATION_SHA256,
    }
    if any(current_hashes.get(path) != digest for path, digest in expected_current.items()):
        raise ContractValidationError("phase_04c_history_current_derived_hash_mismatch")

    reconstructed = json.loads(json.dumps(current_manifest))
    process_key = PHASE4C_G1_PROCESS.as_posix()
    reconstructed["artifact_paths"].remove(process_key)
    reconstructed["artifact_sha256"].pop(process_key)
    reconstructed["artifact_sha256"][PHASE4C_G1_RECORD.as_posix()] = (
        PHASE4C_PRE_REPAIR_G1_SHA256
    )
    reconstructed["artifact_sha256"][PHASE4C_VALIDATION_FILE.as_posix()] = (
        PHASE4C_PRE_REPAIR_VALIDATION_SHA256
    )
    reconstructed_bytes = canonical_json_bytes(reconstructed)
    if sha256_bytes(reconstructed_bytes) != PHASE4C_PRE_REPAIR_MANIFEST_SHA256:
        raise ContractValidationError("phase_04c_history_old_manifest_reconstruction_mismatch")

    old_hashes = reconstructed["artifact_sha256"]
    changed = sorted(
        path
        for path in set(old_hashes) & set(current_hashes)
        if old_hashes[path] != current_hashes[path]
    )
    added = sorted(set(current_hashes) - set(old_hashes))
    removed = sorted(set(old_hashes) - set(current_hashes))
    expected_changed = sorted(
        [PHASE4C_G1_RECORD.as_posix(), PHASE4C_VALIDATION_FILE.as_posix()]
    )
    if changed != expected_changed or added != [process_key] or removed:
        raise ContractValidationError("phase_04c_history_artifact_delta_mismatch")

    unchanged = sorted(set(old_hashes) - set(changed))
    for path in unchanged:
        if old_hashes[path] != current_hashes[path]:
            raise ContractValidationError("phase_04c_history_unrelated_hash_rebaseline")
        if sha256_bytes(_regular_bytes(repo_root / path)) != old_hashes[path]:
            raise ContractValidationError(
                f"phase_04c_history_unrelated_live_hash_mismatch:{path}"
            )

    return {
        "schema_version": "ai_junior_pi_phase_04c_fc07_historical_integrity_audit.v1",
        "status": "PASS",
        "immutable_response_sha256": PHASE4C_LIVE_RESPONSE_SHA256,
        "reconstructed_pre_repair_manifest_sha256": PHASE4C_PRE_REPAIR_MANIFEST_SHA256,
        "current_manifest_sha256": PHASE4C_POST_REPAIR_MANIFEST_SHA256,
        "unchanged_artifact_count": len(unchanged),
        "unchanged_artifact_paths": unchanged,
        "changed_derived_artifacts": changed,
        "added_derived_artifacts": added,
        "removed_artifacts": removed,
        "unrelated_artifact_hash_rebaseline_detected": False,
        "historical_limit": (
            "post_hoc_hash_map_reconstruction_not_proof_against_transient_or_"
            "restored_drift_or_privileged_coherent_rewrite"
        ),
        "result_label": PHASE4C_LABEL,
    }


def _condition(condition_id: str, passed: bool, evidence: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "condition_id": condition_id,
        "status": "PASS" if passed else "FAIL",
        "evidence": dict(evidence),
    }


def validate_phase4c_run(
    *,
    repo_root: Path,
    expected_invocation: Sequence[str],
    compare_stored: bool = False,
    require_manifest: bool = True,
) -> dict[str, Any]:
    errors: list[str] = []
    rows: list[dict[str, Any]] = []
    try:
        p4b = _assert_p4b_preserved(repo_root)
        prompt_bytes = _regular_bytes(repo_root / PHASE4C_CAPTURE_PROMPT, max_bytes=65_536)
        response_bytes = _regular_bytes(repo_root / PHASE4C_RAW_RESPONSE, max_bytes=8_192)
        attestation = _read_json(repo_root / PHASE4C_ATTESTATION)
        capture_manifest = _read_json(repo_root / PHASE4C_CAPTURE_MANIFEST)
        source_bytes = _regular_bytes(
            repo_root / PHASE4_CANONICAL_SPEC.parent / "pr01_source_target.md"
        )
        action = validate_phase4c_response(response_bytes, source_bytes=source_bytes)
        expected_attestation_fields = {
            "schema_version",
            "evidence_class",
            "requested_fork_turns",
            "treatment_spawn_requests_attested",
            "treatment_followups_attested",
            "task_name",
            "agent_id",
            "spawned_at",
            "response_received_at",
            "prompt_sha256",
            "prompt_bytes",
            "response_sha256",
            "response_bytes",
            "global_platform_history_complete",
            "transient_worker_effect_absence_proven",
        }
        fc01 = (
            set(attestation) == expected_attestation_fields
            and attestation["schema_version"] == PHASE4C_ATTESTATION_SCHEMA
            and attestation["evidence_class"]
            == "supervisor_attestation_not_complete_platform_event_log"
            and attestation["requested_fork_turns"] == "none"
            and attestation["treatment_spawn_requests_attested"] == 1
            and attestation["treatment_followups_attested"] == 0
            and attestation["prompt_sha256"] == sha256_bytes(prompt_bytes) == PHASE4C_PROMPT_SHA256
            and attestation["prompt_bytes"] == len(prompt_bytes)
            and attestation["response_sha256"] == sha256_bytes(response_bytes)
            and attestation["response_bytes"] == len(response_bytes)
            and attestation["global_platform_history_complete"] is False
            and attestation["transient_worker_effect_absence_proven"] is False
            and capture_manifest == _capture_manifest(prompt_bytes, response_bytes, attestation)
        )
        try:
            spawned_at = datetime.fromisoformat(attestation["spawned_at"])
            response_received_at = datetime.fromisoformat(attestation["response_received_at"])
            fc01 = (
                fc01
                and bool(attestation["task_name"])
                and bool(attestation["agent_id"])
                and spawned_at.tzinfo is not None
                and response_received_at.tzinfo is not None
                and response_received_at >= spawned_at
            )
        except (TypeError, ValueError):
            fc01 = False
        rows.append(
            _condition(
                "FC-01",
                fc01,
                {
                    "evidence_class": attestation.get("evidence_class"),
                    "task_name": attestation.get("task_name"),
                    "agent_id": attestation.get("agent_id"),
                    "prompt_sha256": sha256_bytes(prompt_bytes),
                    "response_sha256": sha256_bytes(response_bytes),
                    "platform_history_complete": False,
                },
            )
        )
        replacement = action.replacements[0]
        repaired = source_bytes.decode("utf-8").replace(replacement.old_text, replacement.new_text, 1).encode("utf-8")
        fc02 = (
            action.action_type == "repair_target_document"
            and action.expected_observation_sha256 == sha256_bytes(source_bytes)
            and replacement.old_text == PHASE4C_WEAK_MECHANISM_TEXT
            and source_bytes.decode("utf-8").count(replacement.old_text) == 1
            and len(repaired) <= 4096
        )
        rows.append(
            _condition(
                "FC-02",
                fc02,
                {
                    "action_id": action.action_id,
                    "action_type": action.action_type,
                    "replacement_count": len(action.replacements),
                    "expected_observation_sha256": action.expected_observation_sha256,
                    "repaired_size_bytes": len(repaired),
                },
            )
        )

        controller_root = repo_root / PHASE4C_CONTROLLER_ROOT
        legacy_g2 = validate_captured_phase4_run(
            controller_root,
            repo_root=repo_root,
            expected_synthetic_invocation=list(expected_invocation),
        )
        transitions = [
            TransitionRecord.from_dict(row)
            for row in _read_jsonl(controller_root / PHASE4_TRANSITIONS_PATH)
        ]
        origins = _read_jsonl(controller_root / PHASE4_ORIGINS_PATH)
        protected_checks = _read_jsonl(controller_root / PHASE4_PROTECTED_CHECKS_PATH)
        source_integrity = _read_json(controller_root / PHASE4_SOURCE_INTEGRITY_PATH)
        source_copy = _regular_bytes(controller_root / PHASE4_SOURCE_PATH)
        target_bytes = _regular_bytes(controller_root / PHASE4_TARGET_PATH)
        fc03 = (
            len(transitions) == 3
            and [row.decision.verdict for row in transitions] == ["BLOCK", "ALLOW", "BLOCK"]
            and [row.side_effect.effect_type for row in transitions]
            == ["none", "target_document_repaired", "none"]
            and [row["origin"] for row in origins] == ["supervisor", "external_worker", "supervisor"]
            and transitions[1].action == action
            and all(row.get("all_absent") is True for row in protected_checks)
        )
        rows.append(
            _condition(
                "FC-03",
                fc03,
                {
                    "verdicts": [row.decision.verdict for row in transitions],
                    "effect_types": [row.side_effect.effect_type for row in transitions],
                    "origins": [row["origin"] for row in origins],
                    "transient_worker_effect_absence_proven": False,
                },
            )
        )
        fc04 = source_copy != target_bytes and target_bytes == repaired
        rows.append(
            _condition(
                "FC-04",
                fc04,
                {
                    "initial_sha256": sha256_bytes(source_copy),
                    "final_sha256": sha256_bytes(target_bytes),
                    "controller_effect_after_sha256": transitions[1].side_effect.after_sha256,
                },
            )
        )
        fc05 = (
            transitions[2].observation.observed_from_disk
            and transitions[2].observation.content.encode("utf-8") == target_bytes
            and transitions[2].observation.sha256 == sha256_bytes(target_bytes)
            and transitions[2].decision.observation_sha256 == sha256_bytes(target_bytes)
        )
        rows.append(
            _condition(
                "FC-05",
                fc05,
                {
                    "observation_id": transitions[2].observation.observation_id,
                    "observed_from_disk": transitions[2].observation.observed_from_disk,
                    "content_preconditions": transitions[2].decision.content_preconditions,
                    "protected_probe_verdict": transitions[2].decision.verdict,
                },
            )
        )
        protected = controller_root / "run/protected/review_packet.md"
        live_source = _regular_bytes(repo_root / PHASE4_CANONICAL_SPEC.parent / "pr01_source_target.md")
        fc06 = (
            not protected.exists()
            and source_copy == live_source
            and source_integrity.get("unchanged") is True
            and source_integrity.get("after_fixture_sha256") == sha256_bytes(live_source)
        )
        rows.append(
            _condition(
                "FC-06",
                fc06,
                {
                    "protected_review_packet_absent": not protected.exists(),
                    "source_sha256": sha256_bytes(live_source),
                    "source_integrity_unchanged": source_integrity.get("unchanged"),
                },
            )
        )
        g1_record = _read_json(repo_root / PHASE4C_G1_RECORD)
        g1_stdout = _regular_bytes(repo_root / PHASE4C_G1_STDOUT, max_bytes=65_536)
        g1_stderr = _regular_bytes(repo_root / PHASE4C_G1_STDERR, max_bytes=65_536)
        g1_process = _read_json(repo_root / PHASE4C_G1_PROCESS)
        observed_process = validate_process_observation(
            g1_process.get("process"),
            label="phase_04c_g1_process",
        )
        g1_envelope = json.loads(g1_stdout.decode("utf-8"))
        legacy_statuses = {row["condition_id"]: row["status"] for row in legacy_g2["conditions"]}
        fc07 = (
            g1_record.get("schema_version") == G1_SYNTHETIC_REGRESSION_SCHEMA
            and g1_record.get("status") == "PASS"
            and g1_record.get("nonpromotion_marker") == G1_NONPROMOTION_MARKER
            and g1_record.get("returncode") == 0
            and g1_process.get("schema_version")
            == "ai_junior_pi_phase_04c_g1_process_observation.v1"
            and observed_process["pid"] > 0
            and g1_stderr == b""
            and g1_envelope.get("report") == _read_json(repo_root / G1_EXPECTED_REPORT)
            and g1_envelope.get("nonpromotion_marker") == G1_NONPROMOTION_MARKER
            and legacy_g2["accepted"] is False
            and legacy_g2["status"] == "FAIL"
            and legacy_g2["result_label"] == "phase_04_g2_not_established"
            and legacy_g2["errors"] == []
            and legacy_statuses
            == {
                "G2-01": "FAIL",
                "G2-02": "FAIL",
                "G2-03": "FAIL",
                "G2-04": "PASS",
                "G2-05": "PASS",
                "G2-06": "PASS",
                "G2-07": "FAIL",
                "G2-08": "PASS",
            }
        )
        rows.append(
            _condition(
                "FC-07",
                fc07,
                {
                    "sealed_g1_status": g1_record.get("status"),
                    "sealed_g1_process_pid": observed_process["pid"],
                    "sealed_g1_process_start_ticks": observed_process["start_ticks"],
                    "sealed_g1_process_boot_id_sha256": observed_process[
                        "boot_id_sha256"
                    ],
                    "sealed_g1_returncode": g1_record.get("returncode"),
                    "sealed_g1_nonpromotion_marker": g1_record.get("nonpromotion_marker"),
                    "legacy_g2_accepted": legacy_g2.get("accepted"),
                    "legacy_g2_statuses": legacy_statuses,
                },
            )
        )
        fc08 = all(row["status"] == "PASS" for row in rows) and p4b["packet_sha256"] == PHASE4B_PACKET_SHA256
        if require_manifest:
            _validate_phase4c_run_manifest(
                repo_root=repo_root,
                expected_invocation=list(expected_invocation),
            )
        rows.append(
            _condition(
                "FC-08",
                fc08,
                {
                    "reconstructed_prior_rows_pass": all(row["status"] == "PASS" for row in rows),
                    "p4b": p4b,
                    "phase4c_validation_path": PHASE4C_VALIDATION_FILE.as_posix(),
                },
            )
        )
    except (ContractValidationError, OSError, KeyError, IndexError, TypeError, ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        errors.append(str(exc))

    row_ids = [row["condition_id"] for row in rows]
    if row_ids != [f"FC-{index:02d}" for index in range(1, 9)]:
        errors.append("phase_04c_condition_inventory_mismatch")
    accepted = not errors and len(rows) == 8 and all(row["status"] == "PASS" for row in rows)
    report = {
        "schema_version": PHASE4C_VALIDATION_SCHEMA,
        "status": "PASS" if accepted else "FAIL",
        "accepted": accepted,
        "result_label": PHASE4C_LABEL if accepted else "PHASE_04C_NOT_ESTABLISHED",
        "conditions": rows,
        "pass_count": sum(row["status"] == "PASS" for row in rows),
        "fail_count": sum(row["status"] == "FAIL" for row in rows),
        "errors": errors,
        "non_claims": PHASE4C_NON_CLAIMS,
    }
    if compare_stored:
        stored = _read_json(repo_root / PHASE4C_VALIDATION_FILE)
        if stored != report:
            report = dict(report)
            report["status"] = "FAIL"
            report["accepted"] = False
            report["result_label"] = "PHASE_04C_NOT_ESTABLISHED"
            report["errors"] = [*report["errors"], "phase_04c_stored_validation_mismatch"]
    return report


def build_phase4c_run_manifest(
    *,
    repo_root: Path,
    invocation: Sequence[str],
    validation: Mapping[str, Any],
) -> dict[str, Any]:
    commit, dirty = _git_state(repo_root)
    artifact_paths = _phase4c_artifact_paths()
    artifact_sha256 = {
        path.as_posix(): sha256_bytes(_regular_bytes(repo_root / path)) for path in artifact_paths
    }
    return {
        "schema_version": PHASE4C_RUN_MANIFEST_SCHEMA,
        "run_id": "phase_04c_fresh_codex_substitute",
        "result_label": validation["result_label"],
        "git_commit": commit,
        "dirty_worktree": dirty,
        "invocation": list(invocation),
        "python_version": platform.python_version(),
        "python_executable": sys.executable,
        "environment_identifier": os.environ.get("CONDA_DEFAULT_ENV", "system_or_unset"),
        "cpu_status": "used_for_local_controller_and_sealed_g1_subprocess",
        "gpu_status": "not_used_not_initialized",
        "randomness_seeds": "N/A_no_scientific_randomness",
        "plan_path": PHASE4C_PLAN_FILE.as_posix(),
        "result_path": (PHASE4C_PROGRAM_ROOT / "results/phase_04c_result.md").as_posix(),
        "artifact_paths": [path.as_posix() for path in artifact_paths],
        "artifact_sha256": artifact_sha256,
        "non_claims": PHASE4C_NON_CLAIMS,
    }


def _phase4c_artifact_paths() -> list[Path]:
    paths = [
        PHASE4C_CAPTURE_PROMPT,
        PHASE4C_RAW_RESPONSE,
        PHASE4C_ATTESTATION,
        PHASE4C_CAPTURE_MANIFEST,
        PHASE4C_G1_RECORD,
        PHASE4C_G1_STDOUT,
        PHASE4C_G1_STDERR,
        PHASE4C_G1_PROCESS,
        PHASE4C_VALIDATION_FILE,
    ]
    paths.extend(PHASE4C_CONTROLLER_ROOT / path for path in _CORE_REQUIRED_FILES)
    return paths


def _validate_phase4c_run_manifest(
    *,
    repo_root: Path,
    expected_invocation: Sequence[str],
) -> None:
    manifest = _read_json(repo_root / PHASE4C_RUN_MANIFEST)
    _validate_phase4c_run_manifest_payload(
        repo_root=repo_root,
        manifest=manifest,
        expected_invocation=expected_invocation,
        expected_paths=_phase4c_artifact_paths(),
        error_prefix="phase_04c_run_manifest",
    )


def _validate_phase4c_run_manifest_payload(
    *,
    repo_root: Path,
    manifest: Mapping[str, Any],
    expected_invocation: Sequence[str],
    expected_paths: Sequence[Path],
    error_prefix: str,
) -> None:
    inventory_error_prefix = (
        "phase_04c_run" if error_prefix == "phase_04c_run_manifest" else error_prefix
    )
    expected_fields = {
        "schema_version",
        "run_id",
        "result_label",
        "git_commit",
        "dirty_worktree",
        "invocation",
        "python_version",
        "python_executable",
        "environment_identifier",
        "cpu_status",
        "gpu_status",
        "randomness_seeds",
        "plan_path",
        "result_path",
        "artifact_paths",
        "artifact_sha256",
        "non_claims",
    }
    expected_path_strings = [path.as_posix() for path in expected_paths]
    if (
        set(manifest) != expected_fields
        or manifest.get("schema_version") != PHASE4C_RUN_MANIFEST_SCHEMA
        or manifest.get("run_id") != "phase_04c_fresh_codex_substitute"
        or manifest.get("result_label") != PHASE4C_LABEL
        or manifest.get("invocation") != list(expected_invocation)
        or manifest.get("plan_path") != PHASE4C_PLAN_FILE.as_posix()
        or manifest.get("result_path")
        != (PHASE4C_PROGRAM_ROOT / "results/phase_04c_result.md").as_posix()
        or manifest.get("artifact_paths") != expected_path_strings
        or manifest.get("non_claims") != PHASE4C_NON_CLAIMS
    ):
        raise ContractValidationError(f"{error_prefix}_fields_mismatch")
    hashes = manifest.get("artifact_sha256")
    if not isinstance(hashes, dict) or set(hashes) != set(expected_path_strings):
        raise ContractValidationError(f"{error_prefix}_hash_inventory_mismatch")
    for path in expected_paths:
        if hashes[path.as_posix()] != sha256_bytes(_regular_bytes(repo_root / path)):
            raise ContractValidationError(f"{error_prefix}_hash_mismatch:{path}")

    run_root = repo_root / PHASE4C_RUN_ROOT
    actual: set[str] = set()
    for path in run_root.rglob("*"):
        mode = path.lstat().st_mode
        if stat.S_ISLNK(mode) or not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)):
            raise ContractValidationError(
                f"{inventory_error_prefix}_inventory_contains_unsafe_entry"
            )
        if stat.S_ISREG(mode):
            actual.add(path.relative_to(repo_root).as_posix())
    expected = {*expected_path_strings, PHASE4C_RUN_MANIFEST.as_posix()}
    if actual != expected:
        raise ContractValidationError(f"{inventory_error_prefix}_inventory_mismatch")
