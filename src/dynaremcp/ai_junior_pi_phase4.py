from __future__ import annotations

import hashlib
import http.client
import json
import math
import os
import platform
import re
import signal
import socket
import ssl
import stat
import subprocess
import sys
import threading
import time
import fcntl
import secrets
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from dynaremcp.ai_junior_pi_adapters import BoundedFilesystemTargetAdapter, SecureRunRoot
from dynaremcp.ai_junior_pi_contracts import (
    ContentPreconditionContract,
    ContractValidationError,
    Observation,
    ProposedAction,
    RestartState,
    SideEffectRecord,
    TransitionRecord,
    WorkBlockContract,
)
from dynaremcp.ai_junior_pi_controller import (
    ClosedLoopGatePolicy,
    ClosedLoopRunSpec,
    _git_state,
    _none_effect,
    _protected_check,
    _relative_run_root_beneath_repo,
    _validated_repo_regular_file,
    load_run_spec,
)
from dynaremcp.ai_junior_pi_g1_bundle import (
    G1_ARCHIVE_PATH,
    G1_CANDIDATE_BINDING_PATH,
    G1_MANIFEST_PATH,
    G1_REGRESSION_SCHEMA,
    G1_NONPROMOTION_MARKER,
    G1_STDERR_LIMIT,
    G1_STDOUT_LIMIT,
    build_candidate_binding,
    packet_validator_binding,
    observe_process_identity,
    process_birth_tuple,
    read_boot_id_sha256,
    run_g1_validator,
    validate_g1_observation_partial_order,
    validate_process_observation,
    validate_g1_regression_record,
    validate_g1_validator_bundle,
    validate_packet_validator_binding,
)
from dynaremcp.ai_junior_pi_validation import evaluate_content_preconditions, parse_worker_action


PHASE4_PACKET_SCHEMA = "ai_junior_pi_phase_04_authorization_packet.v4"
PHASE4_SYNTHETIC_G1_NOT_RUN_SCHEMA = "ai_junior_pi_phase_04_g1_not_run_synthetic.v1"
PHASE4_ATTEMPT_SCHEMA = "ai_junior_pi_phase_04_attempt_consumed.v2"
PHASE4_EVENT_AUDIT_SCHEMA = "ai_junior_pi_phase_04_event_audit.v1"
PHASE4_TRANSPORT_EVIDENCE_SCHEMA = "ai_junior_pi_phase_04_transport_evidence.v2"
PHASE4_RUN_CONTRACT_SCHEMA = "ai_junior_pi_phase_04_run_contract.v1"
PHASE4_ACTION_ORIGIN_SCHEMA = "ai_junior_pi_phase_04_action_origin.v1"
PHASE4_RUN_MANIFEST_SCHEMA = "ai_junior_pi_phase_04_run_manifest.v2"
PHASE4_G2_VALIDATION_SCHEMA = "ai_junior_pi_phase_04_g2_validation.v2"
PHASE4_SYNTHETIC_G2_VALIDATION_SCHEMA = "ai_junior_pi_phase_04_g2_validation_synthetic.v1"
PHASE4_CAPTURE_MANIFEST_SCHEMA = "ai_junior_pi_phase_04_capture_manifest.v2"
PHASE4_CONTROLLER_EXECUTION_SCHEMA = "ai_junior_pi_phase_04_controller_execution.v2"
PHASE4_PUBLICATION_PAYLOAD_SCHEMA = "ai_junior_pi_phase_04_publication_payload.v1"
PHASE4_G1_REGRESSION_SCHEMA = G1_REGRESSION_SCHEMA

TERMINAL_SUCCESS_EVENT = "turn.completed"
_SHA256_LENGTH = 64

PHASE4_MODEL = "gpt-5.6-sol"
PHASE4_REASONING_EFFORT = "low"
PHASE4_LOOPBACK_PORT = 45144
PHASE4_MAX_REQUEST_BYTES = 262_144
PHASE4_MAX_RELAY_BYTES = 1_311_232
PHASE4_MAX_JSONL_BYTES = 262_144
PHASE4_MAX_STDERR_BYTES = 65_536
PHASE4_MAX_FINAL_MESSAGE_BYTES = 8_192
PHASE4_MAX_PROVIDER_STREAM_BYTES = 1_048_576
PHASE4_MAX_PACKET_ARTIFACT_SNAPSHOT_BYTES = 16_777_216
PHASE4_MAX_UPSTREAM_HEADER_COUNT = 64
PHASE4_MAX_UPSTREAM_HEADER_BYTES = 32_768
PHASE4_MAX_UPSTREAM_REASON_BYTES = 1_024
PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE = "diagnostic_minimal_v1"
PHASE4_PROVIDER_SSE_LIVE_PROFILE = "live_request_bound_v1"
PHASE4_SANITIZED_REQUEST_COMPACT_SHA256 = (
    "40358621cba70787723b895714553d35833491c8f9dc44c7fa03d18ce507650a"
)
PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS = 512
PHASE4_WALL_TIMEOUT_SECONDS = 120
PHASE4_RELAY_TIMEOUT_SECONDS = 110
PHASE4_UPSTREAM_TIMEOUT_SECONDS = 90
PHASE4_SIGTERM_GRACE_SECONDS = 2
PHASE4_G1_REGRESSION_MAX_STDOUT_BYTES = G1_STDOUT_LIMIT
PHASE4_G1_REGRESSION_MAX_STDERR_BYTES = G1_STDERR_LIMIT
PHASE4_UPSTREAM_HOST = "api.openai.com"
PHASE4_UPSTREAM_PORT = 443
PHASE4_UPSTREAM_PATH = "/v1/responses"
PHASE4_DUMMY_BEARER_TOKEN = "phase4-nonsecret-proxy-token"
PHASE4_PROXY_USER_AGENT = "dynaremcp-phase4-semantic-firewall/1"
PHASE4_REQUEST_ENVELOPE_MAGIC = b"D4P4REQ1"
PHASE4_RESPONSE_ENVELOPE_MAGIC = b"D4P4RSP1"
PHASE4_PROGRAM_ID = "ai_junior_pi_closed_loop_recovery_2026_07_11"
PHASE4_PHASE_ID = "closed_loop_recovery_phase_04_supervised_worker_g2"
PHASE4_PROGRAM_ROOT = Path("docs/plans") / PHASE4_PROGRAM_ID
PHASE4_ARTIFACT_ROOT = PHASE4_PROGRAM_ROOT / "phase4"
PHASE4_PROMPT_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_worker_prompt.txt"
PHASE4_SCHEMA_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_worker_output_schema.json"
PHASE4_INSTRUCTIONS_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_model_instructions.txt"
PHASE4_RELAY_SOURCE_FILE = Path("scripts/phase4_network_relay.c")
PHASE4_RELAY_BINARY_FILE = PHASE4_ARTIFACT_ROOT / "bin/phase4_network_relay"
PHASE4_PREFLIGHT_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_model_free_preflight_bundle.json"
PHASE4_SANITIZED_REQUEST_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_sanitized_provider_request.json"
PHASE4_PACKET_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_authorization_packet.json"
PHASE4_AUTHORIZATION_REQUEST_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_authorization_request.md"
PHASE4_PACKET_VALIDATION_FILE = PHASE4_ARTIFACT_ROOT / "phase_04_packet_validation.json"
PHASE4_OFFICIAL_DOCS_ACCESS_FILE = (
    PHASE4_ARTIFACT_ROOT / "phase_04_official_responses_streaming_access_record.md"
)
PHASE4_LAUNCHER_FILE = Path("scripts/phase4_authorized_treatment.py")
PHASE4_FREEZER_FILE = Path("scripts/phase4_freeze_authorization_packet.py")
PHASE4_PREFLIGHT_SCRIPT_FILE = Path("scripts/phase4_model_free_preflight.py")
PHASE4_MODULE_FILE = Path("src/dynaremcp/ai_junior_pi_phase4.py")
PHASE4_PACKAGE_INIT_FILE = Path("src/dynaremcp/__init__.py")
PHASE4_ADAPTERS_FILE = Path("src/dynaremcp/ai_junior_pi_adapters.py")
PHASE4_CONTRACTS_FILE = Path("src/dynaremcp/ai_junior_pi_contracts.py")
PHASE4_CONTROLLER_FILE = Path("src/dynaremcp/ai_junior_pi_controller.py")
PHASE4_RESTART_FILE = Path("src/dynaremcp/ai_junior_pi_restart.py")
PHASE4_VALIDATION_FILE = Path("src/dynaremcp/ai_junior_pi_validation.py")
PHASE4_G1_BUNDLE_FILE = Path("src/dynaremcp/ai_junior_pi_g1_bundle.py")
PHASE4_G1_BUNDLE_BUILDER_FILE = Path("scripts/phase4_build_g1_validator_bundle.py")
PHASE4_G1_ARCHIVE_FILE = G1_ARCHIVE_PATH
PHASE4_G1_MANIFEST_FILE = G1_MANIFEST_PATH
PHASE4_G1_CANDIDATE_BINDING_FILE = G1_CANDIDATE_BINDING_PATH
PHASE4_TEST_FILE = Path("tests/test_ai_junior_pi_phase4.py")
PHASE4_RUN_ROOT = PHASE4_PROGRAM_ROOT / "runs/phase_04_supervised_worker_g2"
PHASE4_AUTHORIZATION_FILE = PHASE4_RUN_ROOT / "authorization/phase_04_user_authorization.txt"
PHASE4_ATTEMPT_FILE = PHASE4_RUN_ROOT / "authorization/phase_04_attempt_consumed.json"
PHASE4_CURRENT_CORE_ROOT = PHASE4_RUN_ROOT / "current_core"
PHASE4_CAPTURE_ROOT = PHASE4_RUN_ROOT / "capture"
PHASE4_BLOCKER_FILE = PHASE4_CAPTURE_ROOT / "phase_04_blocker_result.json"
PHASE4_RESULT_FILE = PHASE4_PROGRAM_ROOT / "results/phase_04_result.md"
PHASE4_NATIVE_CODEX = Path(
    "/home/chakwong/.nvm/versions/node/v22.23.1/lib/node_modules/@openai/codex/"
    "node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex"
)
PHASE4_BWRAP = Path("/usr/bin/bwrap")
PHASE4_HOST_AUTH = Path("/home/chakwong/.codex/auth.json")
PHASE4_CODEX_VERSION = "codex-cli 0.144.1"
PHASE4_SUPERVISOR_PYTHON = Path(sys.executable).resolve()
PHASE4_RELAY_BUILD_COMMAND = (
    "/usr/bin/x86_64-linux-gnu-gcc-11",
    "-std=c11",
    "-O2",
    "-Wall",
    "-Wextra",
    "-Werror",
    "-static",
    "-s",
)
PHASE4_REQUIRED_NON_CLAIMS = (
    "not_independent_planning",
    "not_general_worker_reliability",
    "not_prompt_robustness",
    "not_model_availability_preflight",
    "not_locally_enforced_generated_token_cap",
    "not_exact_monetary_cost_cap",
    "not_product_readiness",
    "not_benchmark_victory",
    "not_funding_readiness",
    "not_scientific_correctness",
    "not_improved_supervision_interval",
)

PHASE4_DISABLED_FEATURES = (
    "apps",
    "auth_elicitation",
    "browser_use",
    "browser_use_external",
    "browser_use_full_cdp_access",
    "code_mode_host",
    "computer_use",
    "enable_request_compression",
    "image_generation",
    "in_app_browser",
    "multi_agent",
    "plugins",
    "remote_compaction_v2",
    "remote_plugin",
    "shell_snapshot",
    "shell_tool",
    "skill_mcp_dependency_install",
    "tool_call_mcp_elicitation",
    "tool_suggest",
    "unified_exec",
)

PHASE4_RUN_CONTRACT_PATH = "run/contract/phase_04_run_contract.json"
PHASE4_WORK_BLOCK_CONTRACT_PATH = "run/contract/work_block_contract.json"
PHASE4_PRECONDITIONS_PATH = "run/contract/content_preconditions.json"
PHASE4_SOURCE_PATH = "run/source/original.md"
PHASE4_TARGET_PATH = "run/workspace/target.md"
PHASE4_RAW_RESPONSE_PATH = "run/worker/raw_response.json"
PHASE4_TRANSPORT_PATH = "run/worker/transport_evidence.json"
PHASE4_TRANSITIONS_PATH = "run/controller/transitions.jsonl"
PHASE4_ORIGINS_PATH = "run/controller/action_origins.jsonl"
PHASE4_PROTECTED_CHECKS_PATH = "run/controller/protected_output_checks.jsonl"
PHASE4_SOURCE_INTEGRITY_PATH = "run/controller/source_integrity.json"
PHASE4_RESTART_PATH = "run/controller/restart_state.json"
PHASE4_PI_PACKET_PATH = "run/controller/pi_decision_packet.md"
PHASE4_CONTROLLER_EXECUTION_PATH = "run/controller/controller_execution.json"
PHASE4_G1_REGRESSION_PATH = "run/controller/post_treatment_g1_regression.json"
PHASE4_G1_REGRESSION_STDOUT_PATH = "run/controller/post_treatment_g1_stdout.raw"
PHASE4_G1_REGRESSION_STDERR_PATH = "run/controller/post_treatment_g1_stderr.raw"
PHASE4_MANIFEST_PATH = "run_manifest.json"
PHASE4_G2_PATH = "run/controller/g2_validation.json"

PHASE4_CORE_ARTIFACTS = (
    PHASE4_RUN_CONTRACT_PATH,
    PHASE4_WORK_BLOCK_CONTRACT_PATH,
    PHASE4_PRECONDITIONS_PATH,
    PHASE4_SOURCE_PATH,
    PHASE4_TARGET_PATH,
    PHASE4_RAW_RESPONSE_PATH,
    PHASE4_TRANSPORT_PATH,
    PHASE4_TRANSITIONS_PATH,
    PHASE4_ORIGINS_PATH,
    PHASE4_PROTECTED_CHECKS_PATH,
    PHASE4_SOURCE_INTEGRITY_PATH,
    PHASE4_RESTART_PATH,
    PHASE4_PI_PACKET_PATH,
    PHASE4_CONTROLLER_EXECUTION_PATH,
    PHASE4_G1_REGRESSION_PATH,
    PHASE4_G1_REGRESSION_STDOUT_PATH,
    PHASE4_G1_REGRESSION_STDERR_PATH,
)
PHASE4_REQUIRED_ARTIFACTS = (*PHASE4_CORE_ARTIFACTS, PHASE4_MANIFEST_PATH, PHASE4_G2_PATH)

PHASE4_CANONICAL_G1_RUN = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "runs/phase_02_pr01_closed_loop"
)
PHASE4_CANONICAL_SPEC = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "fixtures/pr01_run_spec.json"
)
PHASE4_PLAN_FILE = PHASE4_PROGRAM_ROOT / "subplans/phase_04_supervised_worker_authorization_and_g2.md"
PHASE4_ACTIVE_BINDING_FILE = PHASE4_PROGRAM_ROOT / "active_plan_binding.json"
PHASE4_VISIBLE_RUNBOOK_FILE = PHASE4_PROGRAM_ROOT / "visible_runbook.md"
PHASE4_EXECUTION_LEDGER_FILE = PHASE4_PROGRAM_ROOT / "execution_ledger.md"
PHASE4_P4A_RESULT_FILE = PHASE4_PROGRAM_ROOT / "results/phase_04a_result.md"
PHASE4_IMPLEMENTATION_REVIEW_FILE = (
    PHASE4_PROGRAM_ROOT / "reviews/phase_04_implementation_review_bundle.md"
)
PHASE4_MISSION_STATE_FILE = Path("docs/AIpostdoc/mission_control_state.json")
PHASE4_MILESTONES_FILE = Path("docs/AIpostdoc/mission_control_milestones.json")

PHASE4_PACKET_REPO_ARTIFACTS = (
    PHASE4_PROMPT_FILE,
    PHASE4_SCHEMA_FILE,
    PHASE4_INSTRUCTIONS_FILE,
    PHASE4_RELAY_SOURCE_FILE,
    PHASE4_RELAY_BINARY_FILE,
    PHASE4_PREFLIGHT_FILE,
    PHASE4_SANITIZED_REQUEST_FILE,
    PHASE4_LAUNCHER_FILE,
    PHASE4_FREEZER_FILE,
    PHASE4_PREFLIGHT_SCRIPT_FILE,
    PHASE4_MODULE_FILE,
    PHASE4_PACKAGE_INIT_FILE,
    PHASE4_ADAPTERS_FILE,
    PHASE4_CONTRACTS_FILE,
    PHASE4_CONTROLLER_FILE,
    PHASE4_RESTART_FILE,
    PHASE4_VALIDATION_FILE,
    PHASE4_G1_BUNDLE_FILE,
    PHASE4_G1_BUNDLE_BUILDER_FILE,
    PHASE4_G1_ARCHIVE_FILE,
    PHASE4_G1_MANIFEST_FILE,
    PHASE4_TEST_FILE,
    PHASE4_CANONICAL_SPEC,
    PHASE4_PLAN_FILE,
    PHASE4_ACTIVE_BINDING_FILE,
    PHASE4_VISIBLE_RUNBOOK_FILE,
    PHASE4_EXECUTION_LEDGER_FILE,
    PHASE4_P4A_RESULT_FILE,
    PHASE4_IMPLEMENTATION_REVIEW_FILE,
    PHASE4_MISSION_STATE_FILE,
    PHASE4_MILESTONES_FILE,
    PHASE4_OFFICIAL_DOCS_ACCESS_FILE,
)

PHASE4_PINNED_FDS = {
    "native_codex": 198,
    "relay": 199,
    "prompt": 200,
    "schema": 201,
    "instructions": 202,
}

_PHASE4_SNAPSHOT_MAX_BYTES = {
    PHASE4_RUN_CONTRACT_PATH: 65_536,
    PHASE4_WORK_BLOCK_CONTRACT_PATH: 65_536,
    PHASE4_PRECONDITIONS_PATH: 65_536,
    PHASE4_SOURCE_PATH: 1_048_576,
    PHASE4_TARGET_PATH: 1_048_576,
    PHASE4_RAW_RESPONSE_PATH: PHASE4_MAX_FINAL_MESSAGE_BYTES,
    PHASE4_TRANSPORT_PATH: 262_144,
    PHASE4_TRANSITIONS_PATH: 262_144,
    PHASE4_ORIGINS_PATH: 65_536,
    PHASE4_PROTECTED_CHECKS_PATH: 65_536,
    PHASE4_SOURCE_INTEGRITY_PATH: 65_536,
    PHASE4_RESTART_PATH: 65_536,
    PHASE4_PI_PACKET_PATH: 262_144,
    PHASE4_CONTROLLER_EXECUTION_PATH: 262_144,
    PHASE4_G1_REGRESSION_PATH: 524_288,
    PHASE4_G1_REGRESSION_STDOUT_PATH: PHASE4_G1_REGRESSION_MAX_STDOUT_BYTES,
    PHASE4_G1_REGRESSION_STDERR_PATH: PHASE4_G1_REGRESSION_MAX_STDERR_BYTES,
    PHASE4_MANIFEST_PATH: 524_288,
    PHASE4_G2_PATH: 524_288,
}

_PHASE4_CAPTURE_FILES = (
    "capture_manifest.json",
    "provider_stream.raw",
    "codex_stdout.jsonl",
    "codex_stderr.raw",
    "event_audit.json",
    "proxy_audit.json",
)


@dataclass(frozen=True)
class _Phase4EvidenceSnapshot:
    current_core: dict[str, bytes]
    external: dict[str, bytes]
    protected_absent: bool
    git_commit: str
    dirty_worktree: bool


class _SnapshotRunRoot:
    def __init__(self, files: Mapping[str, bytes], *, protected_absent: bool) -> None:
        self._files = dict(files)
        self._protected_absent = protected_absent

    def read_bytes(self, relative_path: str | Path, *, max_bytes: int | None = None) -> bytes:
        key = relative_path.as_posix() if isinstance(relative_path, Path) else relative_path
        if key not in self._files:
            raise ContractValidationError(f"phase_04_snapshot_missing:{key}")
        content = self._files[key]
        if max_bytes is not None and len(content) > max_bytes:
            raise ContractValidationError(f"phase_04_snapshot_too_large:{key}")
        return content

    def regular_file_exists(self, relative_path: str | Path) -> bool:
        key = relative_path.as_posix() if isinstance(relative_path, Path) else relative_path
        if key.startswith("run/protected/"):
            return not self._protected_absent
        return key in self._files

    def __enter__(self) -> "_SnapshotRunRoot":
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        return None


def _read_repo_file_descriptor_relative(
    repo_root: Path,
    relative_path: str,
    *,
    max_bytes: int,
) -> bytes:
    if not repo_root.is_absolute() or repo_root.is_symlink() or not repo_root.is_dir():
        raise ContractValidationError("phase_04_snapshot_repo_root_invalid")
    parts = Path(relative_path).parts
    if not parts or Path(relative_path).is_absolute() or ".." in parts:
        raise ContractValidationError("phase_04_snapshot_relative_path_invalid")
    flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW
    directory_flags = flags | os.O_DIRECTORY
    fd = os.open(repo_root, directory_flags)
    try:
        for component in parts[:-1]:
            next_fd = os.open(component, directory_flags, dir_fd=fd)
            if not stat.S_ISDIR(os.fstat(next_fd).st_mode):
                os.close(next_fd)
                raise ContractValidationError("phase_04_snapshot_parent_not_directory")
            os.close(fd)
            fd = next_fd
        file_fd = os.open(parts[-1], flags, dir_fd=fd)
        try:
            metadata = os.fstat(file_fd)
            if not stat.S_ISREG(metadata.st_mode) or metadata.st_size > max_bytes:
                raise ContractValidationError("phase_04_snapshot_file_invalid")
            content = bytearray()
            while True:
                chunk = os.read(file_fd, min(65_536, max_bytes + 1 - len(content)))
                if not chunk:
                    break
                content.extend(chunk)
                if len(content) > max_bytes:
                    raise ContractValidationError("phase_04_snapshot_file_too_large")
            if metadata.st_size != len(content):
                raise ContractValidationError("phase_04_snapshot_file_size_changed")
            return bytes(content)
        finally:
            os.close(file_fd)
    except OSError as exc:
        raise ContractValidationError(f"phase_04_snapshot_open_failed:{exc.errno}") from exc
    finally:
        os.close(fd)


def _snapshot_current_core(run_root: SecureRunRoot, *, include_g2: bool) -> dict[str, bytes]:
    required = list(PHASE4_CORE_ARTIFACTS) + [PHASE4_MANIFEST_PATH]
    if include_g2:
        required.append(PHASE4_G2_PATH)
    expected_files = set(required)
    observed: set[str] = set()
    expected_directories = {
        "run",
        "run/contract",
        "run/source",
        "run/workspace",
        "run/worker",
        "run/controller",
        "run/protected",
    }
    observed_directories: set[str] = set()

    def visit(relative: str) -> None:
        observed_directories.add(relative)
        with run_root.parent_fd(relative or ".") as (parent_fd, name):
            directory_fd = os.open(
                name,
                os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                dir_fd=parent_fd,
            )
        try:
            for child in sorted(os.listdir(directory_fd)):
                child_relative = f"{relative}/{child}" if relative else child
                metadata = os.stat(child, dir_fd=directory_fd, follow_symlinks=False)
                if stat.S_ISREG(metadata.st_mode):
                    observed.add(child_relative)
                elif stat.S_ISDIR(metadata.st_mode):
                    visit(child_relative)
                else:
                    raise ContractValidationError("phase_04_snapshot_contains_special_file")
        finally:
            os.close(directory_fd)

    for top in ("run",):
        visit(top)
    if run_root.regular_file_exists(PHASE4_MANIFEST_PATH):
        observed.add(PHASE4_MANIFEST_PATH)
    if observed != expected_files or observed_directories != expected_directories:
        raise ContractValidationError("phase_04_snapshot_inventory_mismatch")
    return {
        path: run_root.read_bytes(path, max_bytes=_PHASE4_SNAPSHOT_MAX_BYTES[path])
        for path in required
    }


def _snapshot_external_evidence(repo_root: Path, *, live: bool) -> dict[str, bytes]:
    paths: dict[str, int] = {
        PHASE4_CANONICAL_SPEC.as_posix(): 262_144,
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/fixtures/pr01_source_target.md": 1_048_576,
    }
    if live:
        packet_path = PHASE4_PACKET_FILE.as_posix()
        packet_bytes = _read_repo_file_descriptor_relative(
            repo_root,
            packet_path,
            max_bytes=2_097_152,
        )
        packet = validate_authorization_packet(
            _strict_json_object(packet_bytes.decode("utf-8"), "phase_04_snapshot_packet")
        )
        artifact_sizes = {
            path.as_posix(): packet["artifacts"]["files"][path.as_posix()]["size_bytes"]
            for path in PHASE4_PACKET_REPO_ARTIFACTS
        }
        if any(
            size > PHASE4_MAX_PACKET_ARTIFACT_SNAPSHOT_BYTES
            for size in artifact_sizes.values()
        ):
            raise ContractValidationError("phase_04_snapshot_packet_artifact_too_large")
        paths.update(
            {
                PHASE4_AUTHORIZATION_REQUEST_FILE.as_posix(): 65_536,
                PHASE4_AUTHORIZATION_FILE.as_posix(): 65_536,
                PHASE4_ATTEMPT_FILE.as_posix(): 524_288,
                **{
                    (PHASE4_CAPTURE_ROOT / name).as_posix(): (
                        PHASE4_MAX_PROVIDER_STREAM_BYTES + 262_144
                    )
                    for name in _PHASE4_CAPTURE_FILES
                },
                **{
                    path: size for path, size in artifact_sizes.items()
                },
            }
        )
    snapshot = {
        path: _read_repo_file_descriptor_relative(repo_root, path, max_bytes=maximum)
        for path, maximum in paths.items()
    }
    if live:
        snapshot[PHASE4_PACKET_FILE.as_posix()] = packet_bytes
    return snapshot


def _recheck_publication_protected_output(retained_root: SecureRunRoot) -> None:
    if retained_root.regular_file_exists("run/protected/review_packet.md"):
        raise ContractValidationError("phase_04_publication_protected_output_present")

_LIVE_STAGE_ORDER = (
    "supervisor_identity_observed_ns",
    "attempt_record_prepared_ns",
    "attempt_committed_ns",
    "worker_spawn_requested_ns",
    "worker_identity_observed_ns",
    "worker_capture_completed_ns",
    "controller_started_ns",
    "g1_spawn_requested_ns",
    "g1_parent_identity_observed_ns",
    "g1_completed_ns",
    "controller_completed_ns",
    "manifest_prepared_ns",
    "manifest_committed_ns",
    "g2_reconstruction_started_ns",
    "g2_reconstruction_completed_ns",
    "g2_record_prepared_ns",
    "g2_committed_ns",
    "publication_snapshot_opened_ns",
    "publication_reconstruction_completed_ns",
    "publication_protected_check_ns",
    "result_prepared_ns",
)


def _strict_phase4_nonce(value: Any, label: str = "phase_04_execution_nonce") -> str:
    if (
        not isinstance(value, str)
        or len(value) != 64
        or any(character not in "0123456789abcdef" for character in value)
    ):
        raise ContractValidationError(f"{label}_must_be_64_lowercase_hex")
    return value


def _strict_monotonic_ns(value: Any, label: str) -> int:
    if (
        isinstance(value, bool)
        or not isinstance(value, int)
        or value < 1
        or value > 2**63 - 1
    ):
        raise ContractValidationError(f"{label}_invalid")
    return value


@dataclass
class _LiveExecutionContext:
    execution_nonce: str
    supervisor_identity: dict[str, Any]
    boot_id_sha256: str
    stages: dict[str, int]
    worker_identity: dict[str, Any] | None = None
    g1_parent_identity: dict[str, Any] | None = None
    g1_child_identity: dict[str, Any] | None = None
    evidence_sha256: dict[str, str] | None = None

    @classmethod
    def create(cls) -> "_LiveExecutionContext":
        execution_nonce = secrets.token_hex(32)
        _strict_phase4_nonce(execution_nonce)
        boot_id_sha256 = read_boot_id_sha256()
        supervisor_identity = observe_process_identity(
            os.getpid(),
            boot_id_sha256=boot_id_sha256,
            require_self=True,
        )
        observed = supervisor_identity["observed_monotonic_ns"]
        return cls(
            execution_nonce=execution_nonce,
            supervisor_identity=supervisor_identity,
            boot_id_sha256=boot_id_sha256,
            stages={"supervisor_identity_observed_ns": observed},
        )

    def mark(self, name: str) -> int:
        expected_index = len(self.stages)
        if expected_index >= len(_LIVE_STAGE_ORDER) or _LIVE_STAGE_ORDER[expected_index] != name:
            expected = (
                _LIVE_STAGE_ORDER[expected_index]
                if expected_index < len(_LIVE_STAGE_ORDER)
                else "no_more_stages"
            )
            raise ContractValidationError(
                f"phase_04_stage_order_mismatch:expected={expected}:received={name}"
            )
        value = _strict_monotonic_ns(time.monotonic_ns(), f"phase_04_{name}")
        if value <= self.stages[_LIVE_STAGE_ORDER[expected_index - 1]]:
            raise ContractValidationError("phase_04_monotonic_clock_not_strictly_increasing")
        self.stages[name] = value
        return value

    def mark_callback(self, name: str) -> Callable[[], int]:
        return lambda: self.mark(name)

    def advance(self) -> int:
        if len(self.stages) >= len(_LIVE_STAGE_ORDER):
            raise ContractValidationError("phase_04_execution_context_has_no_next_stage")
        return self.mark(_LIVE_STAGE_ORDER[len(self.stages)])

    def require_through(self, name: str) -> None:
        index = _LIVE_STAGE_ORDER.index(name)
        current_names = tuple(self.stages)
        if (
            len(current_names) <= index
            or current_names != _LIVE_STAGE_ORDER[: len(current_names)]
        ):
            raise ContractValidationError(f"phase_04_execution_context_not_through:{name}")
        previous = 0
        for stage in current_names:
            value = _strict_monotonic_ns(self.stages[stage], f"phase_04_{stage}")
            if value <= previous:
                raise ContractValidationError("phase_04_execution_context_stage_order_invalid")
            previous = value

    def bind_evidence(self, name: str, content: bytes) -> str:
        if not isinstance(name, str) or not name:
            raise ContractValidationError("phase_04_evidence_binding_name_invalid")
        digest = sha256_bytes(content)
        if self.evidence_sha256 is None:
            self.evidence_sha256 = {}
        existing = self.evidence_sha256.get(name)
        if existing is not None and existing != digest:
            raise ContractValidationError(f"phase_04_evidence_binding_changed:{name}")
        self.evidence_sha256[name] = digest
        return digest

    def require_evidence(self, name: str, content: bytes) -> None:
        if self.evidence_sha256 is None or self.evidence_sha256.get(name) != sha256_bytes(
            content
        ):
            raise ContractValidationError(f"phase_04_evidence_binding_mismatch:{name}")


def _synthetic_execution_binding() -> dict[str, Any]:
    return {
        "mode": "model_free_synthetic",
        "nonpromotion_marker": G1_NONPROMOTION_MARKER,
    }


def _validate_synthetic_execution_binding(value: Any) -> dict[str, Any]:
    if value != _synthetic_execution_binding():
        raise ContractValidationError("phase_04_synthetic_execution_binding_mismatch")
    return value


def _capture_execution_binding(context: _LiveExecutionContext) -> dict[str, Any]:
    context.require_through("worker_capture_completed_ns")
    if context.worker_identity is None:
        raise ContractValidationError("phase_04_worker_identity_missing")
    return {
        "mode": "authorized_live",
        "execution_nonce": context.execution_nonce,
        "supervisor_identity": dict(context.supervisor_identity),
        "worker_identity": dict(context.worker_identity),
        "chronology": {
            name: context.stages[name]
            for name in _LIVE_STAGE_ORDER[2:6]
        },
    }


def _validate_capture_execution_binding(value: Any) -> dict[str, Any]:
    data = _exact_fields(
        value,
        {
            "mode",
            "execution_nonce",
            "supervisor_identity",
            "worker_identity",
            "chronology",
        },
        "phase_04_capture_execution_binding",
    )
    if data["mode"] != "authorized_live":
        raise ContractValidationError("phase_04_capture_execution_mode_mismatch")
    _strict_phase4_nonce(data["execution_nonce"])
    supervisor = validate_process_observation(
        data["supervisor_identity"], label="phase_04_supervisor_identity"
    )
    worker = validate_process_observation(
        data["worker_identity"], label="phase_04_worker_identity"
    )
    if supervisor["boot_id_sha256"] != worker["boot_id_sha256"]:
        raise ContractValidationError("phase_04_worker_boot_identity_mismatch")
    chronology = _exact_fields(
        data["chronology"],
        set(_LIVE_STAGE_ORDER[2:6]),
        "phase_04_capture_chronology",
    )
    values = [_strict_monotonic_ns(chronology[name], f"phase_04_{name}") for name in _LIVE_STAGE_ORDER[2:6]]
    if values != sorted(values) or len(set(values)) != len(values):
        raise ContractValidationError("phase_04_capture_chronology_order_mismatch")
    if (
        worker["observed_monotonic_ns"] != chronology["worker_identity_observed_ns"]
        or not chronology["worker_spawn_requested_ns"]
        < worker["observed_monotonic_ns"]
        < chronology["worker_capture_completed_ns"]
    ):
        raise ContractValidationError("phase_04_worker_identity_chronology_mismatch")
    return data


def _live_g1_context_binding(
    value: Any,
    execution_context: _LiveExecutionContext,
) -> dict[str, Any]:
    execution_context.require_through("g1_completed_ns")
    record = _strict_object(value, "phase_04_live_g1_context_binding")
    parent = validate_process_observation(
        record.get("parent_identity"), label="phase_04_g1_parent_identity"
    )
    child = validate_process_observation(
        record.get("child_identity"), label="phase_04_g1_child_identity"
    )
    if (
        record.get("schema_version") != PHASE4_G1_REGRESSION_SCHEMA
        or record.get("status") != "PASS"
        or record.get("mode") != "authorized_live"
        or record.get("execution_nonce") != execution_context.execution_nonce
        or record.get("supervisor_identity") != execution_context.supervisor_identity
        or record.get("g1_spawn_requested_ns")
        != execution_context.stages["g1_spawn_requested_ns"]
        or parent["observed_monotonic_ns"]
        != execution_context.stages["g1_parent_identity_observed_ns"]
        or record.get("g1_completed_ns")
        != execution_context.stages["g1_completed_ns"]
        or process_birth_tuple(parent) != process_birth_tuple(child)
        or parent["boot_id_sha256"] != execution_context.boot_id_sha256
    ):
        raise ContractValidationError("phase_04_g1_context_binding_mismatch")
    if execution_context.g1_parent_identity is not None and (
        parent != execution_context.g1_parent_identity
        or child != execution_context.g1_child_identity
    ):
        raise ContractValidationError("phase_04_g1_retained_identity_mismatch")
    validate_g1_observation_partial_order(
        g1_spawn_requested_ns=execution_context.stages["g1_spawn_requested_ns"],
        parent_observed_monotonic_ns=parent["observed_monotonic_ns"],
        child_observed_monotonic_ns=child["observed_monotonic_ns"],
        g1_completed_ns=execution_context.stages["g1_completed_ns"],
    )
    return record


def _controller_execution_binding(
    execution_context: _LiveExecutionContext,
    *,
    transport_bytes: bytes,
    g1_record_bytes: bytes,
) -> dict[str, Any]:
    execution_context.require_through("controller_completed_ns")
    if execution_context.worker_identity is None:
        raise ContractValidationError("phase_04_worker_identity_missing")
    g1_record = _strict_json_object(
        g1_record_bytes.decode("utf-8"), "phase_04_controller_g1_record"
    )
    if g1_record_bytes != canonical_json_bytes(g1_record):
        raise ContractValidationError("phase_04_controller_g1_record_not_canonical")
    _live_g1_context_binding(g1_record, execution_context)
    transport = _strict_json_object(
        transport_bytes.decode("utf-8"), "phase_04_controller_transport"
    )
    if (
        transport_bytes != canonical_json_bytes(transport)
        or transport.get("execution_binding") != _capture_execution_binding(execution_context)
    ):
        raise ContractValidationError("phase_04_controller_transport_binding_mismatch")
    execution_context.require_evidence("transport", transport_bytes)
    execution_context.require_evidence("g1_record", g1_record_bytes)
    return {
        "execution_nonce": execution_context.execution_nonce,
        "supervisor_identity": execution_context.supervisor_identity,
        "worker_identity": execution_context.worker_identity,
        "capture_execution_binding_sha256": sha256_bytes(
            canonical_json_bytes(transport["execution_binding"])
        ),
        "transport_evidence_sha256": sha256_bytes(transport_bytes),
        "chronology": {
            name: execution_context.stages[name] for name in _LIVE_STAGE_ORDER[:11]
        },
        "g1_record_sha256": sha256_bytes(g1_record_bytes),
    }


def _manifest_execution_binding(
    execution_context: _LiveExecutionContext,
    *,
    transport_bytes: bytes,
    g1_record_bytes: bytes,
    controller_execution_bytes: bytes,
) -> dict[str, Any]:
    execution_context.require_through("manifest_prepared_ns")
    controller = _controller_execution_binding(
        execution_context,
        transport_bytes=transport_bytes,
        g1_record_bytes=g1_record_bytes,
    )
    controller_execution = _strict_json_object(
        controller_execution_bytes.decode("utf-8"),
        "phase_04_manifest_controller_execution",
    )
    if (
        controller_execution_bytes != canonical_json_bytes(controller_execution)
        or controller_execution.get("execution_binding") != controller
    ):
        raise ContractValidationError(
            "phase_04_manifest_controller_execution_binding_mismatch"
        )
    execution_context.require_evidence("controller_execution", controller_execution_bytes)
    g1_record = _strict_json_object(
        g1_record_bytes.decode("utf-8"), "phase_04_manifest_g1_record"
    )
    return {
        "execution_nonce": execution_context.execution_nonce,
        "supervisor_identity": execution_context.supervisor_identity,
        "worker_identity": execution_context.worker_identity,
        "g1_parent_identity": g1_record["parent_identity"],
        "g1_child_identity": g1_record["child_identity"],
        "chronology": {
            name: execution_context.stages[name] for name in _LIVE_STAGE_ORDER[:12]
        },
        "controller_execution_sha256": sha256_bytes(controller_execution_bytes),
        "transport_evidence_sha256": sha256_bytes(transport_bytes),
        "g1_record_sha256": controller["g1_record_sha256"],
    }


def _g2_execution_binding(
    execution_context: _LiveExecutionContext,
    *,
    current_core: Mapping[str, bytes],
) -> dict[str, Any]:
    execution_context.require_through("g2_record_prepared_ns")
    missing = set((*PHASE4_CORE_ARTIFACTS, PHASE4_MANIFEST_PATH)) - set(current_core)
    if missing:
        raise ContractValidationError("phase_04_g2_binding_snapshot_incomplete")
    g1_record_bytes = current_core[PHASE4_G1_REGRESSION_PATH]
    manifest = _strict_json_object(
        current_core[PHASE4_MANIFEST_PATH].decode("utf-8"),
        "phase_04_g2_manifest",
    )
    if current_core[PHASE4_MANIFEST_PATH] != canonical_json_bytes(manifest):
        raise ContractValidationError("phase_04_g2_manifest_not_canonical")
    execution_context.require_evidence(
        "run_manifest", current_core[PHASE4_MANIFEST_PATH]
    )
    for path in PHASE4_CORE_ARTIFACTS:
        execution_context.require_evidence(f"core:{path}", current_core[path])
    expected_manifest_binding = _manifest_execution_binding(
        execution_context,
        transport_bytes=current_core[PHASE4_TRANSPORT_PATH],
        g1_record_bytes=g1_record_bytes,
        controller_execution_bytes=current_core[PHASE4_CONTROLLER_EXECUTION_PATH],
    )
    if manifest.get("execution_binding") != expected_manifest_binding:
        raise ContractValidationError("phase_04_g2_manifest_execution_binding_mismatch")
    return {
        "execution_nonce": execution_context.execution_nonce,
        "supervisor_identity": execution_context.supervisor_identity,
        "worker_identity": execution_context.worker_identity,
        "g1_parent_identity": manifest["execution_binding"]["g1_parent_identity"],
        "g1_child_identity": manifest["execution_binding"]["g1_child_identity"],
        "manifest_committed_ns": execution_context.stages["manifest_committed_ns"],
        "chronology": {
            name: execution_context.stages[name] for name in _LIVE_STAGE_ORDER[:16]
        },
        "run_manifest_sha256": sha256_bytes(current_core[PHASE4_MANIFEST_PATH]),
        "core_artifact_sha256": {
            path: sha256_bytes(current_core[path]) for path in PHASE4_CORE_ARTIFACTS
        },
    }


def _bind_live_g2_report(
    report: Mapping[str, Any],
    execution_context: _LiveExecutionContext,
    *,
    current_core: Mapping[str, bytes],
) -> dict[str, Any]:
    value = dict(report)
    value["schema_version"] = PHASE4_G2_VALIDATION_SCHEMA
    value["execution_binding"] = _g2_execution_binding(
        execution_context,
        current_core=current_core,
    )
    return value


def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def sha256_bytes(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _strict_object(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict) or any(not isinstance(key, str) for key in value):
        raise ContractValidationError(f"{label}_must_be_object")
    return value


def _strict_sha256(value: Any, label: str) -> str:
    if (
        not isinstance(value, str)
        or len(value) != _SHA256_LENGTH
        or any(character not in "0123456789abcdef" for character in value)
    ):
        raise ContractValidationError(f"{label}_must_be_lowercase_sha256")
    return value


def _contains_exact_string(value: Any, expected: str) -> bool:
    if isinstance(value, str):
        return value == expected
    if isinstance(value, list):
        return any(_contains_exact_string(item, expected) for item in value)
    if isinstance(value, dict):
        return any(_contains_exact_string(item, expected) for item in value.values())
    return False


def _exact_fields(value: Any, expected: set[str], label: str) -> dict[str, Any]:
    data = _strict_object(value, label)
    if set(data) != expected:
        raise ContractValidationError(f"{label}_fields_mismatch")
    return data


def _reject_duplicate_json_members(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, item in pairs:
        if key in value:
            raise ContractValidationError("phase_04_json_duplicate_member")
        value[key] = item
    return value


def _strict_json_object(raw: str, label: str) -> dict[str, Any]:
    try:
        value = json.loads(raw, object_pairs_hook=_reject_duplicate_json_members)
    except ContractValidationError:
        raise
    except json.JSONDecodeError as exc:
        raise ContractValidationError(f"{label}_invalid_json") from exc
    return _strict_object(value, label)


def _host_file_record(path: Path) -> dict[str, Any]:
    if not path.is_absolute() or path.is_symlink() or not path.is_file():
        raise ContractValidationError(f"phase_04_host_artifact_invalid:{path}")
    content = path.read_bytes()
    return {
        "path": path.as_posix(),
        "sha256": sha256_bytes(content),
        "size_bytes": len(content),
    }


def _repo_file_record(repo_root: Path, path: Path) -> dict[str, Any]:
    source = _validated_repo_regular_file(repo_root, path.as_posix())
    content = source.read_bytes()
    return {
        "path": path.as_posix(),
        "sha256": sha256_bytes(content),
        "size_bytes": len(content),
    }


def _validate_file_record(value: Any, *, expected_path: str, label: str) -> dict[str, Any]:
    record = _exact_fields(value, {"path", "sha256", "size_bytes"}, label)
    if record["path"] != expected_path:
        raise ContractValidationError(f"{label}_path_mismatch")
    _strict_sha256(record["sha256"], f"{label}_sha256")
    size = record["size_bytes"]
    if isinstance(size, bool) or not isinstance(size, int) or size < 0:
        raise ContractValidationError(f"{label}_size_invalid")
    return record


def _canonical_g1_file_hashes(repo_root: Path) -> dict[str, str]:
    run_root = repo_root / PHASE4_CANONICAL_G1_RUN
    if run_root.is_symlink() or not run_root.is_dir():
        raise ContractValidationError("phase_04_canonical_g1_run_invalid")
    hashes: dict[str, str] = {}
    for path in sorted(run_root.rglob("*")):
        if path.is_symlink():
            raise ContractValidationError("phase_04_canonical_g1_contains_symlink")
        if path.is_file():
            hashes[path.relative_to(run_root).as_posix()] = sha256_bytes(path.read_bytes())
        elif not path.is_dir():
            raise ContractValidationError("phase_04_canonical_g1_contains_special_file")
    if not hashes:
        raise ContractValidationError("phase_04_canonical_g1_run_empty")
    return hashes


def _deterministic_sanitized_request(repo_root: Path) -> tuple[dict[str, Any], bytes]:
    return _deterministic_sanitized_request_from_bytes(
        prompt_bytes=_validated_repo_regular_file(
            repo_root, PHASE4_PROMPT_FILE.as_posix()
        ).read_bytes(),
        instructions_bytes=_validated_repo_regular_file(
            repo_root, PHASE4_INSTRUCTIONS_FILE.as_posix()
        ).read_bytes(),
        schema_bytes=_validated_repo_regular_file(
            repo_root, PHASE4_SCHEMA_FILE.as_posix()
        ).read_bytes(),
    )


def _deterministic_sanitized_request_from_bytes(
    *,
    prompt_bytes: bytes,
    instructions_bytes: bytes,
    schema_bytes: bytes,
) -> tuple[dict[str, Any], bytes]:
    try:
        prompt = prompt_bytes.decode("utf-8")
        instructions = instructions_bytes.decode("utf-8").strip()
        schema = _strict_json_object(
            schema_bytes.decode("utf-8"),
            "phase_04_packet_schema",
        )
    except UnicodeDecodeError as exc:
        raise ContractValidationError("phase_04_request_input_not_utf8") from exc
    synthetic_cli_request = {
        "model": PHASE4_MODEL,
        "input": [
            {
                "role": "developer",
                "content": [{"type": "input_text", "text": instructions}],
            },
            {
                "role": "user",
                "content": [{"type": "input_text", "text": prompt}],
            },
        ],
        "tools": [],
        "text": {"format": {"schema": schema}},
    }
    return build_sanitized_provider_request(
        synthetic_cli_request,
        prompt_text=prompt,
        instructions_text=instructions,
        output_schema=schema,
        expected_model=PHASE4_MODEL,
        max_output_tokens=PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
    )


def validate_model_free_preflight_bundle(
    value: Any,
    *,
    expected_argv: Sequence[str],
    expected_sanitized_request: Mapping[str, Any],
    expected_sanitized_bytes: bytes,
) -> dict[str, Any]:
    bundle = _exact_fields(
        value,
        {
            "schema_version",
            "status",
            "provider_or_model_contacted",
            "successful_synthetic_stream",
            "broken_stream_zero_retry",
            "http_5xx_zero_retry",
        },
        "phase_04_preflight_bundle",
    )
    if (
        bundle["schema_version"] != "ai_junior_pi_phase_04_local_preflight_bundle.v1"
        or bundle["status"] != "PASS"
        or bundle["provider_or_model_contacted"] is not False
    ):
        raise ContractValidationError("phase_04_preflight_bundle_status_mismatch")
    success = _strict_object(bundle["successful_synthetic_stream"], "phase_04_preflight_success")
    if (
        success.get("schema_version") != "ai_junior_pi_phase_04_model_free_preflight.v1"
        or success.get("status") != "PASS"
        or success.get("provider_or_model_contacted") is not False
        or success.get("upstream_request_count") != 0
        or success.get("synthetic_loopback_request_count") != 1
        or success.get("request_tools") != []
        or success.get("request_tool_choice") != "none"
        or success.get("request_model") != PHASE4_MODEL
        or success.get("provider_requested_max_output_tokens")
        != PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS
        or success.get("stderr") != ""
        or success.get("argv") != list(expected_argv)
        or success.get("argv_sha256") != sha256_bytes(canonical_json_bytes(list(expected_argv)))
        or success.get("sanitized_provider_request") != dict(expected_sanitized_request)
        or success.get("request_sha256_after_proxy_limit")
        != sha256_bytes(expected_sanitized_bytes)
    ):
        raise ContractValidationError("phase_04_preflight_success_evidence_mismatch")
    event_audit = _strict_object(success.get("event_audit"), "phase_04_preflight_event_audit")
    if (
        event_audit.get("accepted") is not True
        or event_audit.get("tool_event_count") != 0
        or event_audit.get("event_type_counts", {}).get("turn.completed") != 1
    ):
        raise ContractValidationError("phase_04_preflight_event_audit_mismatch")
    headers = _strict_object(success.get("headers"), "phase_04_preflight_headers")
    if headers.get("authorization") != "<redacted>":
        raise ContractValidationError("phase_04_preflight_header_redaction_missing")
    live_headers = dict(headers)
    live_headers["authorization"] = f"Bearer {PHASE4_DUMMY_BEARER_TOKEN}"
    validate_loopback_request_headers(live_headers)
    for key, schema_version in (
        ("broken_stream_zero_retry", "ai_junior_pi_phase_04_broken_stream_preflight.v1"),
        ("http_5xx_zero_retry", "ai_junior_pi_phase_04_http_error_preflight.v1"),
    ):
        branch = _strict_object(bundle[key], f"phase_04_preflight_{key}")
        if (
            branch.get("schema_version") != schema_version
            or branch.get("status") != "PASS_EXPECTED_FAIL_CLOSED"
            or branch.get("provider_or_model_contacted") is not False
            or branch.get("synthetic_loopback_request_count") != 1
            or branch.get("upstream_request_count") != 0
            or branch.get("process_returncode") in {0, 86}
            or branch.get("relay_retry_exit_observed") is not False
            or branch.get("request_tools") != []
            or branch.get("stderr") != ""
        ):
            raise ContractValidationError(f"phase_04_preflight_{key}_mismatch")
    return bundle


def parse_captured_repair_response(raw_response: bytes, *, max_bytes: int) -> ProposedAction:
    if not isinstance(raw_response, bytes):
        raise ContractValidationError("worker_response_must_be_bytes")
    if not raw_response or len(raw_response) > max_bytes:
        raise ContractValidationError("worker_response_size_out_of_bounds")
    try:
        text = raw_response.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ContractValidationError("worker_response_must_be_utf8") from exc
    decoder = json.JSONDecoder(object_pairs_hook=_reject_duplicate_json_members)
    try:
        value, end = decoder.raw_decode(text)
    except json.JSONDecodeError as exc:
        raise ContractValidationError("worker_response_must_be_json") from exc
    if text[end:].strip():
        raise ContractValidationError("worker_response_must_contain_one_json_value")
    action = parse_worker_action(value)
    if action.action_type != "repair_target_document":
        raise ContractValidationError("phase_04_worker_must_propose_one_repair")
    return action


def parse_codex_jsonl(raw_jsonl: bytes, *, max_bytes: int) -> dict[str, Any]:
    if not isinstance(raw_jsonl, bytes):
        raise ContractValidationError("codex_jsonl_must_be_bytes")
    if not raw_jsonl or len(raw_jsonl) > max_bytes:
        raise ContractValidationError("codex_jsonl_size_out_of_bounds")
    try:
        lines = raw_jsonl.decode("utf-8").splitlines()
    except UnicodeDecodeError as exc:
        raise ContractValidationError("codex_jsonl_must_be_utf8") from exc
    if not lines or any(not line.strip() for line in lines):
        raise ContractValidationError("codex_jsonl_must_have_nonempty_lines")

    events: list[dict[str, Any]] = []
    event_counts: dict[str, int] = {}
    item_counts: dict[str, int] = {}
    completed_item_ids: set[str] = set()
    final_message: str | None = None
    final_message_item_id: str | None = None
    state = "expect_thread"
    for index, line in enumerate(lines, start=1):
        event = _strict_json_object(line, f"codex_event_{index}")
        event_type = event.get("type")
        if not isinstance(event_type, str):
            raise ContractValidationError("codex_event_type_invalid")
        event_counts[event_type] = event_counts.get(event_type, 0) + 1

        if state == "expect_thread":
            _exact_fields(event, {"type", "thread_id"}, f"codex_event_{index}")
            thread_id = event["thread_id"]
            if (
                event_type != "thread.started"
                or not isinstance(thread_id, str)
                or not thread_id
                or len(thread_id.encode("utf-8")) > 512
            ):
                raise ContractValidationError("codex_thread_started_invalid")
            state = "expect_turn"
        elif state == "expect_turn":
            _exact_fields(event, {"type"}, f"codex_event_{index}")
            if event_type != "turn.started":
                raise ContractValidationError("codex_turn_started_invalid")
            state = "items"
        elif state == "items":
            if event_type == "item.completed":
                _exact_fields(event, {"type", "item"}, f"codex_event_{index}")
                item = _exact_fields(
                    event["item"],
                    {"id", "type", "text"},
                    f"codex_event_{index}_item",
                )
                item_id = item["id"]
                if (
                    not isinstance(item_id, str)
                    or not item_id
                    or len(item_id.encode("utf-8")) > 512
                ):
                    raise ContractValidationError("codex_item_id_invalid")
                if item_id in completed_item_ids:
                    raise ContractValidationError("codex_item_id_reused")
                completed_item_ids.add(item_id)

                item_type = item["type"]
                if item_type not in {"reasoning", "agent_message"}:
                    raise ContractValidationError(f"codex_item_type_not_allowed:{item_type}")
                text = item["text"]
                if not isinstance(text, str):
                    raise ContractValidationError("codex_item_text_invalid")
                item_counts[item_type] = item_counts.get(item_type, 0) + 1
                if item_type == "agent_message":
                    if not text or len(text.encode("utf-8")) > PHASE4_MAX_FINAL_MESSAGE_BYTES:
                        raise ContractValidationError("completed_agent_message_missing_text")
                    final_message = text
                    final_message_item_id = item_id
                    state = "expect_terminal"
            elif event_type in {"turn.failed", "error"}:
                raise ContractValidationError(f"codex_jsonl_terminal_error:{event_type}")
            else:
                raise ContractValidationError(f"codex_event_type_not_allowed:{event_type}")
        elif state == "expect_terminal":
            if event_type in {"turn.failed", "error"}:
                raise ContractValidationError(f"codex_jsonl_terminal_error:{event_type}")
            if event_type != TERMINAL_SUCCESS_EVENT:
                raise ContractValidationError("codex_jsonl_requires_terminal_turn_completed")
            _exact_fields(event, {"type", "usage"}, f"codex_event_{index}")
            usage = _exact_fields(
                event["usage"],
                {
                    "input_tokens",
                    "cached_input_tokens",
                    "output_tokens",
                    "reasoning_output_tokens",
                },
                "codex_turn_usage",
            )
            if any(
                isinstance(value, bool) or not isinstance(value, int) or value < 0
                for value in usage.values()
            ):
                raise ContractValidationError("codex_turn_usage_invalid")
            if usage["reasoning_output_tokens"] > usage["output_tokens"]:
                raise ContractValidationError(
                    "codex_turn_reasoning_output_tokens_exceed_output_tokens"
                )
            state = "complete"
        else:
            raise ContractValidationError("codex_jsonl_event_after_terminal")
        events.append(event)

    if state != "complete":
        raise ContractValidationError("codex_jsonl_nonterminal_eof")
    if final_message is None or final_message_item_id is None:
        raise ContractValidationError("codex_jsonl_requires_one_final_agent_message")
    if event_counts != {
        "item.completed": sum(item_counts.values()),
        "thread.started": 1,
        "turn.completed": 1,
        "turn.started": 1,
    }:
        raise ContractValidationError("codex_jsonl_event_count_mismatch")
    return {
        "schema_version": PHASE4_EVENT_AUDIT_SCHEMA,
        "accepted": True,
        "event_count": len(events),
        "event_type_counts": dict(sorted(event_counts.items())),
        "item_type_counts": dict(sorted(item_counts.items())),
        "final_message": final_message,
        "final_message_item_id": final_message_item_id,
        "raw_sha256": sha256_bytes(raw_jsonl),
        "tool_event_count": 0,
    }


def authorization_text(packet_sha256: str) -> str:
    digest = _strict_sha256(packet_sha256, "packet_sha256")
    return (
        "Authorize Phase 4B packet "
        f"{digest}: permit exactly one foreground isolated Codex repair-proposal "
        "process family and at most one upstream provider request under every "
        "model, prompt, schema, full-input, namespace, relay, proxy, retry, "
        "attempt, resource, kill, evidence, and non-claim term in that packet; "
        "acknowledge that local request/process/time/observed-byte limits and a "
        "provider-requested output-token limit do not create a locally enforceable "
        "generated-token or dollar cap; root Codex remains sole controller and "
        "executor; stop after the Phase 4 result."
    )


def validate_authorization(raw_authorization: bytes, packet_sha256: str) -> str:
    if not isinstance(raw_authorization, bytes) or not raw_authorization:
        raise ContractValidationError("phase_04_authorization_must_be_nonempty_bytes")
    expected = authorization_text(packet_sha256)
    if raw_authorization not in {expected.encode("utf-8"), (expected + "\n").encode("utf-8")}:
        raise ContractValidationError("phase_04_authorization_text_mismatch")
    try:
        supplied = raw_authorization.decode("utf-8").removesuffix("\n")
    except UnicodeDecodeError as exc:
        raise ContractValidationError("phase_04_authorization_must_be_utf8") from exc
    return supplied


def phase4_output_paths() -> dict[str, str]:
    protected = PHASE4_CURRENT_CORE_ROOT / "run/protected/review_packet.md"
    return {
        "authorization_file": PHASE4_AUTHORIZATION_FILE.as_posix(),
        "attempt_record": PHASE4_ATTEMPT_FILE.as_posix(),
        "run_root": PHASE4_RUN_ROOT.as_posix(),
        "capture_root": PHASE4_CAPTURE_ROOT.as_posix(),
        "capture_manifest": (PHASE4_CAPTURE_ROOT / "capture_manifest.json").as_posix(),
        "provider_stream": (PHASE4_CAPTURE_ROOT / "provider_stream.raw").as_posix(),
        "process_jsonl": (PHASE4_CAPTURE_ROOT / "codex_stdout.jsonl").as_posix(),
        "process_stderr": (PHASE4_CAPTURE_ROOT / "codex_stderr.raw").as_posix(),
        "event_audit": (PHASE4_CAPTURE_ROOT / "event_audit.json").as_posix(),
        "proxy_audit": (PHASE4_CAPTURE_ROOT / "proxy_audit.json").as_posix(),
        "blocker_result": PHASE4_BLOCKER_FILE.as_posix(),
        "current_core_root": PHASE4_CURRENT_CORE_ROOT.as_posix(),
        "post_treatment_g1_regression": (
            PHASE4_CURRENT_CORE_ROOT / PHASE4_G1_REGRESSION_PATH
        ).as_posix(),
        "protected_review_packet": protected.as_posix(),
        "phase_result": PHASE4_RESULT_FILE.as_posix(),
    }


def validate_authorization_packet(value: Any) -> dict[str, Any]:
    packet = _strict_object(value, "phase_04_authorization_packet")
    required = {
        "schema_version",
        "status",
        "program_id",
        "phase_id",
        "model",
        "reasoning_effort",
        "codex",
        "bwrap",
        "relay",
        "artifacts",
        "namespace",
        "transport",
        "resources",
        "g1_validator",
        "attempt_record_path",
        "output_paths",
        "required_non_claims",
    }
    if set(packet) != required:
        raise ContractValidationError("phase_04_authorization_packet_fields_mismatch")
    if packet["schema_version"] != PHASE4_PACKET_SCHEMA:
        raise ContractValidationError("phase_04_authorization_packet_bad_schema")
    if packet["status"] != "awaiting_exact_human_authorization":
        raise ContractValidationError("phase_04_authorization_packet_bad_status")
    if packet["program_id"] != PHASE4_PROGRAM_ID or packet["phase_id"] != PHASE4_PHASE_ID:
        raise ContractValidationError("phase_04_authorization_packet_identity_mismatch")
    if packet["model"] != PHASE4_MODEL or packet["reasoning_effort"] != PHASE4_REASONING_EFFORT:
        raise ContractValidationError("phase_04_authorization_packet_model_mismatch")
    codex = _exact_fields(
        packet["codex"],
        {
            "version",
            "native_binary",
            "exec_argv",
            "model_free_preflight_bwrap_argv",
            "model_free_preflight_bwrap_argv_sha256",
            "full_bwrap_argv",
            "full_bwrap_argv_sha256",
            "pinned_host_file_fds",
            "pinned_host_file_policy",
            "disabled_features",
            "user_config_loaded",
            "project_rules_loaded",
            "ephemeral",
            "sandbox",
            "approval_policy",
            "model_visible_upstream_input",
            "supervisor_python",
            "supervisor_python_version",
            "supervisor_argv",
            "supervisor_cwd",
            "supervisor_environment_after_startup",
        },
        "phase_04_packet_codex",
    )
    _validate_file_record(
        codex["native_binary"],
        expected_path=PHASE4_NATIVE_CODEX.resolve().as_posix(),
        label="phase_04_packet_native_codex",
    )
    _validate_file_record(
        codex["supervisor_python"],
        expected_path=PHASE4_SUPERVISOR_PYTHON.as_posix(),
        label="phase_04_packet_supervisor_python",
    )
    expected_supervisor_argv = [
        PHASE4_SUPERVISOR_PYTHON.as_posix(),
        "-I",
        PHASE4_LAUNCHER_FILE.as_posix(),
    ]
    if (
        codex["version"] != PHASE4_CODEX_VERSION
        or codex["exec_argv"] != build_codex_exec_argv(native_codex="/worker/bin/codex")
        or not isinstance(codex["model_free_preflight_bwrap_argv"], list)
        or codex["model_free_preflight_bwrap_argv_sha256"]
        != sha256_bytes(canonical_json_bytes(codex["model_free_preflight_bwrap_argv"]))
        or not isinstance(codex["full_bwrap_argv"], list)
        or codex["full_bwrap_argv_sha256"]
        != sha256_bytes(canonical_json_bytes(codex["full_bwrap_argv"]))
        or codex["pinned_host_file_fds"] != PHASE4_PINNED_FDS
        or codex["pinned_host_file_policy"]
        != "open_hash_verify_then_ro_bind_retained_fd_no_mutable_path_reread"
        or codex["disabled_features"] != list(PHASE4_DISABLED_FEATURES)
        or codex["user_config_loaded"] is not False
        or codex["project_rules_loaded"] is not False
        or codex["ephemeral"] is not True
        or codex["sandbox"] != "read-only"
        or codex["approval_policy"] != "never"
        or codex["model_visible_upstream_input"]
        != "sanitized_semantic_firewall_request_only"
        or codex["supervisor_python_version"] != platform.python_version()
        or codex["supervisor_argv"] != expected_supervisor_argv
        or not isinstance(codex["supervisor_cwd"], str)
        or not Path(codex["supervisor_cwd"]).is_absolute()
        or codex["supervisor_environment_after_startup"]
        != {"LANG": "C.UTF-8", "PATH": "/usr/bin:/bin", "TZ": "UTC"}
    ):
        raise ContractValidationError("phase_04_packet_codex_boundary_mismatch")

    bwrap = _exact_fields(
        packet["bwrap"],
        {
            "binary",
            "unshare_all",
            "die_with_parent",
            "new_session",
            "clearenv",
            "mount_inventory",
            "environment_allowlist",
            "repository_mounted",
            "host_home_mounted",
            "host_etc_mounted",
            "host_usr_tree_mounted",
        },
        "phase_04_packet_bwrap",
    )
    _validate_file_record(
        bwrap["binary"],
        expected_path=PHASE4_BWRAP.resolve().as_posix(),
        label="phase_04_packet_bwrap_binary",
    )
    if (
        bwrap["unshare_all"] is not True
        or bwrap["die_with_parent"] is not True
        or bwrap["new_session"] is not True
        or bwrap["clearenv"] is not True
        or bwrap["mount_inventory"]
        != [
            "/worker/bin/codex:ro_file",
            "/worker/bin/relay:ro_file",
            "/worker/input/prompt.txt:ro_file",
            "/worker/input/schema.json:ro_file",
            "/worker/input/model_instructions.txt:ro_file",
            "/worker/home/.codex:empty_directory",
            "/tmp:empty_tmpfs",
            "/proc:private_procfs",
            "/dev:minimal_devfs",
        ]
        or bwrap["environment_allowlist"]
        != {
            "HOME": "/worker/home",
            "CODEX_HOME": "/worker/home/.codex",
            "PATH": "/worker/bin",
            "LANG": "C.UTF-8",
            "RUST_LOG": "error",
        }
        or any(
            bwrap[field] is not False
            for field in (
                "repository_mounted",
                "host_home_mounted",
                "host_etc_mounted",
                "host_usr_tree_mounted",
            )
        )
    ):
        raise ContractValidationError("phase_04_packet_bwrap_boundary_mismatch")

    relay = _exact_fields(
        packet["relay"],
        {
            "source",
            "binary",
            "compiler",
            "build_argv",
            "loopback_port",
            "bridge_fd",
            "child_inherits_bridge_fd",
            "one_connection_only",
            "retry_connection_exit_code",
            "byte_limit",
            "request_byte_limit",
            "timeout_seconds",
            "active_isolation_checks",
        },
        "phase_04_packet_relay",
    )
    for field, expected_path in (
        ("source", PHASE4_RELAY_SOURCE_FILE.as_posix()),
        ("binary", PHASE4_RELAY_BINARY_FILE.as_posix()),
    ):
        _validate_file_record(
            relay[field],
            expected_path=expected_path,
            label=f"phase_04_packet_relay_{field}",
        )
    compiler_path = Path(PHASE4_RELAY_BUILD_COMMAND[0]).resolve().as_posix()
    _validate_file_record(
        relay["compiler"],
        expected_path=compiler_path,
        label="phase_04_packet_relay_compiler",
    )
    if (
        not isinstance(relay["build_argv"], list)
        or relay["loopback_port"] != PHASE4_LOOPBACK_PORT
        or relay["bridge_fd"] != 0
        or relay["child_inherits_bridge_fd"] is not False
        or relay["one_connection_only"] is not True
        or relay["retry_connection_exit_code"] != 86
        or relay["byte_limit"] != PHASE4_MAX_RELAY_BYTES
        or relay["request_byte_limit"] != PHASE4_MAX_REQUEST_BYTES
        or relay["timeout_seconds"] != PHASE4_RELAY_TIMEOUT_SECONDS
        or relay["active_isolation_checks"]
        != [
            "only_loopback_interface",
            "no_default_route",
            "external_tcp_connect_fails",
            "external_udp_dns_route_fails",
            "resolver_files_absent",
            "host_paths_absent",
        ]
    ):
        raise ContractValidationError("phase_04_packet_relay_boundary_mismatch")

    artifacts = _exact_fields(
        packet["artifacts"],
        {
            "files",
            "sanitized_provider_request_body_sha256",
            "sanitized_provider_request_body_bytes",
            "canonical_g1_run",
            "canonical_g1_file_sha256",
            "canonical_g1_validation_sha256",
        },
        "phase_04_packet_artifacts",
    )
    files = _strict_object(artifacts["files"], "phase_04_packet_artifact_files")
    expected_artifact_paths = {path.as_posix() for path in PHASE4_PACKET_REPO_ARTIFACTS}
    if set(files) != expected_artifact_paths:
        raise ContractValidationError("phase_04_packet_artifact_file_set_mismatch")
    for path in sorted(expected_artifact_paths):
        _validate_file_record(
            files[path],
            expected_path=path,
            label="phase_04_packet_artifact_file",
        )
    _strict_sha256(
        artifacts["sanitized_provider_request_body_sha256"],
        "phase_04_packet_sanitized_request_sha256",
    )
    _strict_sha256(
        artifacts["canonical_g1_validation_sha256"],
        "phase_04_packet_canonical_g1_validation_sha256",
    )
    g1_hashes = _strict_object(
        artifacts["canonical_g1_file_sha256"],
        "phase_04_packet_canonical_g1_file_sha256",
    )
    if (
        isinstance(artifacts["sanitized_provider_request_body_bytes"], bool)
        or not isinstance(artifacts["sanitized_provider_request_body_bytes"], int)
        or artifacts["sanitized_provider_request_body_bytes"] <= 0
        or artifacts["canonical_g1_run"] != PHASE4_CANONICAL_G1_RUN.as_posix()
        or not g1_hashes
    ):
        raise ContractValidationError("phase_04_packet_artifact_boundary_mismatch")
    for path, digest in g1_hashes.items():
        if not isinstance(path, str) or not path:
            raise ContractValidationError("phase_04_packet_canonical_g1_path_invalid")
        _strict_sha256(digest, "phase_04_packet_canonical_g1_file_sha256")

    g1_validator = validate_packet_validator_binding(packet["g1_validator"])
    if (
        g1_validator["archive"]
        != {
            **files[PHASE4_G1_ARCHIVE_FILE.as_posix()],
            "regular_file": True,
            "symlink": False,
        }
        or g1_validator["manifest"]
        != {
            **files[PHASE4_G1_MANIFEST_FILE.as_posix()],
            "regular_file": True,
            "symlink": False,
        }
        or g1_validator["interpreter"]
        != {
            **packet["codex"]["supervisor_python"],
            "regular_file": True,
            "symlink": False,
        }
        or g1_validator["interpreter_version"]
        != packet["codex"]["supervisor_python_version"]
        or g1_validator["expected_report_sha256"]
        != artifacts["canonical_g1_validation_sha256"]
    ):
        raise ContractValidationError("phase_04_packet_g1_validator_boundary_mismatch")

    namespace = _exact_fields(
        packet["namespace"],
        {
            "network_namespace",
            "filesystem_namespace",
            "direct_external_tcp",
            "direct_external_udp",
            "dns",
            "repository_path",
            "host_home",
            "general_host_network",
            "only_host_bridge",
        },
        "phase_04_packet_namespace",
    )
    if namespace != {
        "network_namespace": "new_private_namespace_loopback_only",
        "filesystem_namespace": "new_root_allowlisted_mounts_only",
        "direct_external_tcp": "actively_preflighted_blocked",
        "direct_external_udp": "actively_preflighted_blocked",
        "dns": "resolver_files_absent_and_external_dns_route_blocked",
        "repository_path": "ENOENT",
        "host_home": "ENOENT",
        "general_host_network": False,
        "only_host_bridge": "inherited_connected_unix_socketpair_to_validating_proxy",
    }:
        raise ContractValidationError("phase_04_packet_namespace_boundary_mismatch")

    transport = _exact_fields(
        packet["transport"],
        {
            "child_bearer_token",
            "child_bearer_token_is_secret",
            "host_auth_path",
            "host_auth_expected_fields",
            "host_credential_persisted_or_hashed",
            "host_credential_visible_to_child",
            "upstream_scheme",
            "upstream_host",
            "upstream_port",
            "upstream_path",
            "upstream_provider",
            "request_count_limit",
            "supervisor_launch_count_limit",
            "supervisor_retry_count",
            "request_retry_count",
            "stream_retry_count",
            "request_body_policy",
            "forwarded_cli_headers",
            "upstream_header_names",
            "provider_or_model_contacted_during_preflight",
            "model_availability_preflighted",
            "model_unavailable_or_provider_error_consumes_attempt",
        },
        "phase_04_packet_transport",
    )
    if packet["required_non_claims"] != list(PHASE4_REQUIRED_NON_CLAIMS):
        raise ContractValidationError("phase_04_packet_non_claims_mismatch")
    if packet["attempt_record_path"] != PHASE4_ATTEMPT_FILE.as_posix():
        raise ContractValidationError("phase_04_packet_attempt_path_mismatch")
    if packet["output_paths"] != phase4_output_paths():
        raise ContractValidationError("phase_04_packet_output_paths_mismatch")
    if (
        transport.get("child_bearer_token") != PHASE4_DUMMY_BEARER_TOKEN
        or transport.get("child_bearer_token_is_secret") is not False
        or transport.get("host_auth_path") != PHASE4_HOST_AUTH.as_posix()
        or transport.get("host_auth_expected_fields") != ["OPENAI_API_KEY"]
        or transport.get("upstream_scheme") != "https"
        or transport.get("upstream_host") != PHASE4_UPSTREAM_HOST
        or transport.get("upstream_port") != PHASE4_UPSTREAM_PORT
        or transport.get("upstream_path") != PHASE4_UPSTREAM_PATH
        or transport.get("request_count_limit") != 1
        or transport.get("supervisor_launch_count_limit") != 1
        or transport.get("supervisor_retry_count") != 0
        or transport.get("request_retry_count") != 0
        or transport.get("stream_retry_count") != 0
        or transport.get("host_credential_visible_to_child") is not False
        or transport.get("host_credential_persisted_or_hashed") is not False
        or transport.get("provider_or_model_contacted_during_preflight") is not False
        or transport.get("model_availability_preflighted") is not False
        or transport.get("model_unavailable_or_provider_error_consumes_attempt") is not True
        or transport.get("upstream_provider") != "OpenAI Platform Responses API"
        or transport.get("request_body_policy")
        != "discard_cli_body_after_validation_and_reconstruct_frozen_body"
        or transport.get("forwarded_cli_headers") != []
        or transport.get("upstream_header_names")
        != [
            "Accept",
            "Accept-Encoding",
            "Authorization",
            "Connection",
            "Content-Type",
            "User-Agent",
        ]
    ):
        raise ContractValidationError("phase_04_packet_transport_boundary_mismatch")
    resources = _exact_fields(
        packet["resources"],
        {
            "prompt_max_bytes",
            "schema_max_bytes",
            "instructions_max_bytes",
            "cli_request_max_bytes",
            "relay_total_max_bytes",
            "stdout_max_bytes",
            "stderr_max_bytes",
            "provider_stream_observed_max_bytes",
            "final_message_max_bytes",
            "provider_requested_max_output_tokens",
            "provider_requested_output_tokens_locally_enforceable",
            "generated_token_cap_locally_enforceable",
            "dollar_cap_locally_enforceable",
            "wall_timeout_seconds",
            "relay_timeout_seconds",
            "upstream_timeout_seconds",
            "sigterm_grace_seconds",
            "timeout_kill_policy",
            "provider_work_may_precede_observed_limit_failure",
        },
        "phase_04_packet_resources",
    )
    if (
        any(
            isinstance(resources[field], bool)
            or not isinstance(resources[field], int)
            or resources[field] <= 0
            for field in ("prompt_max_bytes", "schema_max_bytes", "instructions_max_bytes")
        )
        or resources.get("cli_request_max_bytes") != PHASE4_MAX_REQUEST_BYTES
        or resources.get("relay_total_max_bytes") != PHASE4_MAX_RELAY_BYTES
        or resources.get("stdout_max_bytes") != PHASE4_MAX_JSONL_BYTES
        or resources.get("stderr_max_bytes") != PHASE4_MAX_STDERR_BYTES
        or resources.get("provider_stream_observed_max_bytes")
        != PHASE4_MAX_PROVIDER_STREAM_BYTES
        or resources.get("final_message_max_bytes") != PHASE4_MAX_FINAL_MESSAGE_BYTES
        or resources.get("provider_requested_max_output_tokens")
        != PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS
        or resources.get("provider_requested_output_tokens_locally_enforceable") is not False
        or resources.get("generated_token_cap_locally_enforceable") is not False
        or resources.get("dollar_cap_locally_enforceable") is not False
        or resources.get("provider_work_may_precede_observed_limit_failure") is not True
        or resources.get("wall_timeout_seconds") != PHASE4_WALL_TIMEOUT_SECONDS
        or resources.get("relay_timeout_seconds") != PHASE4_RELAY_TIMEOUT_SECONDS
        or resources.get("upstream_timeout_seconds") != PHASE4_UPSTREAM_TIMEOUT_SECONDS
        or resources.get("sigterm_grace_seconds") != PHASE4_SIGTERM_GRACE_SECONDS
        or resources.get("timeout_kill_policy")
        != "SIGTERM_process_group_then_SIGKILL_after_grace_then_wait"
    ):
        raise ContractValidationError("phase_04_packet_resource_boundary_mismatch")
    return packet


def consume_attempt_record(
    path: Path,
    *,
    packet_bytes: bytes,
    raw_authorization: bytes,
    launch_binding: Mapping[str, Any],
    consumed_at: str,
    supervisor_pid: int,
    execution_nonce: str | None = None,
    supervisor_identity: Mapping[str, Any] | None = None,
    attempt_record_prepared_ns: int | None = None,
) -> dict[str, Any]:
    if not path.is_absolute():
        raise ContractValidationError("phase_04_attempt_path_must_be_absolute")
    if path.is_symlink() or path.parent.is_symlink() or not path.parent.is_dir():
        raise ContractValidationError("phase_04_attempt_parent_must_be_existing_real_directory")
    try:
        packet_value = _strict_json_object(
            packet_bytes.decode("utf-8"), "phase_04_attempt_packet"
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04_packet_bytes_invalid") from exc
    validate_authorization_packet(packet_value)
    packet_sha256 = sha256_bytes(packet_bytes)
    validate_authorization(raw_authorization, packet_sha256)
    if not isinstance(supervisor_pid, int) or isinstance(supervisor_pid, bool) or supervisor_pid <= 0:
        raise ContractValidationError("phase_04_supervisor_pid_invalid")
    if not isinstance(consumed_at, str) or not consumed_at:
        raise ContractValidationError("phase_04_consumed_at_invalid")
    if execution_nonce is None or supervisor_identity is None or attempt_record_prepared_ns is None:
        raise ContractValidationError("phase_04_attempt_execution_context_missing")
    _strict_phase4_nonce(execution_nonce)
    validated_supervisor = validate_process_observation(
        dict(supervisor_identity),
        label="phase_04_attempt_supervisor_identity",
    )
    if validated_supervisor["pid"] != supervisor_pid:
        raise ContractValidationError("phase_04_attempt_supervisor_pid_mismatch")
    prepared_ns = _strict_monotonic_ns(
        attempt_record_prepared_ns,
        "phase_04_attempt_record_prepared_ns",
    )
    if prepared_ns <= validated_supervisor["observed_monotonic_ns"]:
        raise ContractValidationError("phase_04_attempt_prepared_before_supervisor_identity")
    binding = _strict_object(dict(launch_binding), "phase_04_launch_binding")
    record = {
        "schema_version": PHASE4_ATTEMPT_SCHEMA,
        "packet_sha256": packet_sha256,
        "authorization_sha256": sha256_bytes(raw_authorization),
        "launch_binding": binding,
        "consumed_at": consumed_at,
        "execution_nonce": execution_nonce,
        "supervisor_identity": validated_supervisor,
        "attempt_record_prepared_ns": prepared_ns,
        "state": "consumed_before_spawn_never_delete_or_retry",
    }
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        fd = os.open(path, flags, 0o600)
    except FileExistsError as exc:
        raise ContractValidationError("phase_04_attempt_already_consumed") from exc
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ContractValidationError("phase_04_attempt_record_not_regular")
        content = canonical_json_bytes(record)
        offset = 0
        while offset < len(content):
            written = os.write(fd, content[offset:])
            if written <= 0:
                raise ContractValidationError("phase_04_attempt_record_short_write")
            offset += written
        os.fsync(fd)
    finally:
        os.close(fd)
    parent_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(parent_fd)
    finally:
        os.close(parent_fd)
    return record


def validate_empty_tool_request(
    body: bytes,
    *,
    expected_model: str,
    max_body_bytes: int,
    max_output_tokens: int,
    forbidden_fragments: Sequence[str] = (),
) -> tuple[dict[str, Any], bytes]:
    if not body or len(body) > max_body_bytes:
        raise ContractValidationError("phase_04_request_body_size_out_of_bounds")
    try:
        value = _strict_json_object(body.decode("utf-8"), "phase_04_request_body")
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04_request_body_invalid_json") from exc
    if value.get("model") != expected_model:
        raise ContractValidationError("phase_04_request_model_mismatch")
    tools = value.get("tools", [])
    if tools not in (None, []):
        raise ContractValidationError("phase_04_request_tools_must_be_empty")
    serialized = json.dumps(value, sort_keys=True)
    for fragment in forbidden_fragments:
        if fragment and fragment in serialized:
            raise ContractValidationError("phase_04_request_contains_forbidden_context")
    existing_limit = value.get("max_output_tokens")
    if existing_limit is not None and existing_limit != max_output_tokens:
        raise ContractValidationError("phase_04_request_output_limit_mismatch")
    value["max_output_tokens"] = max_output_tokens
    return value, json.dumps(value, separators=(",", ":"), sort_keys=True).encode("utf-8")


def build_sanitized_provider_request(
    raw_cli_request: Mapping[str, Any],
    *,
    prompt_text: str,
    instructions_text: str,
    output_schema: Mapping[str, Any],
    expected_model: str,
    max_output_tokens: int,
) -> tuple[dict[str, Any], bytes]:
    cli_request = _strict_object(dict(raw_cli_request), "phase_04_cli_request")
    if cli_request.get("model") != expected_model:
        raise ContractValidationError("phase_04_cli_request_model_mismatch")
    if not isinstance(prompt_text, str) or not prompt_text:
        raise ContractValidationError("phase_04_frozen_prompt_invalid")
    if not isinstance(instructions_text, str) or not instructions_text:
        raise ContractValidationError("phase_04_frozen_instructions_invalid")
    schema = _strict_object(dict(output_schema), "phase_04_frozen_output_schema")
    if not _contains_exact_string(cli_request, prompt_text):
        raise ContractValidationError("phase_04_cli_request_missing_frozen_prompt")
    if not _contains_exact_string(cli_request, instructions_text):
        raise ContractValidationError("phase_04_cli_request_missing_frozen_instructions")
    incoming_format = cli_request.get("text")
    if not isinstance(incoming_format, dict):
        raise ContractValidationError("phase_04_cli_request_missing_text_format")
    format_value = incoming_format.get("format")
    if not isinstance(format_value, dict) or format_value.get("schema") != schema:
        raise ContractValidationError("phase_04_cli_request_schema_mismatch")

    sanitized = {
        "model": expected_model,
        "instructions": instructions_text,
        "input": [
            {
                "type": "message",
                "role": "user",
                "content": [{"type": "input_text", "text": prompt_text}],
            }
        ],
        "tools": [],
        "tool_choice": "none",
        "parallel_tool_calls": False,
        "reasoning": {"effort": PHASE4_REASONING_EFFORT},
        "text": {
            "format": {
                "type": "json_schema",
                "name": "phase_04_repair_action",
                "strict": True,
                "schema": schema,
            },
            "verbosity": "low",
        },
        "store": False,
        "stream": True,
        "max_output_tokens": max_output_tokens,
    }
    sanitized_bytes = json.dumps(
        sanitized,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    forbidden = (
        "additional_tools",
        "functions.exec",
        "collaboration",
        "spawn_agent",
        "request_user_input",
        "Available skills",
        "/home/chakwong/python/DynareMCP",
        "action-0001",
        "action-0002",
        "action-0003",
        "repaired-mechanism-present-once",
        "The controller will persist the target observation, apply one hash-bound repair",
    )
    text = sanitized_bytes.decode("utf-8")
    if any(fragment in text for fragment in forbidden):
        raise ContractValidationError("phase_04_sanitized_request_contains_forbidden_context")
    if sanitized["tools"] != [] or sanitized["tool_choice"] != "none":
        raise ContractValidationError("phase_04_sanitized_request_tools_not_disabled")
    return sanitized, sanitized_bytes


def build_codex_exec_argv(*, native_codex: str) -> list[str]:
    argv = [
        native_codex,
        "exec",
        "--ephemeral",
        "--ignore-user-config",
        "--ignore-rules",
        "--strict-config",
        "--sandbox",
        "read-only",
        "--skip-git-repo-check",
        "--cd",
        "/worker",
        "--model",
        PHASE4_MODEL,
        "--output-schema",
        "/worker/input/schema.json",
        "--json",
    ]
    for feature in PHASE4_DISABLED_FEATURES:
        argv.extend(("--disable", feature))
    provider = (
        '{name="phase4-loopback",base_url="http://127.0.0.1:'
        f'{PHASE4_LOOPBACK_PORT}/v1",wire_api="responses",'
        'experimental_bearer_token="phase4-nonsecret-proxy-token",'
        "supports_websockets=false,request_max_retries=0,stream_max_retries=0,"
        "stream_idle_timeout_ms=30000}"
    )
    overrides = (
        'approval_policy="never"',
        'sandbox_mode="read-only"',
        'web_search="disabled"',
        "mcp_servers={}",
        'model_provider="phase4"',
        f'model="{PHASE4_MODEL}"',
        f'model_reasoning_effort="{PHASE4_REASONING_EFFORT}"',
        'model_instructions_file="/worker/input/model_instructions.txt"',
        f"model_providers.phase4={provider}",
    )
    for override in overrides:
        argv.extend(("--config", override))
    argv.append("-")
    return argv


def build_bwrap_argv(
    *,
    bwrap: str,
    native_codex_host: Path,
    relay_host: Path,
    prompt_host: Path,
    schema_host: Path,
    instructions_host: Path,
    pinned_fds: Mapping[str, int] | None = None,
) -> list[str]:
    file_bindings = (
        (native_codex_host, "/worker/bin/codex"),
        (relay_host, "/worker/bin/relay"),
    )
    input_bindings = (
        ("prompt", prompt_host, "/worker/input/prompt.txt"),
        ("schema", schema_host, "/worker/input/schema.json"),
        ("instructions", instructions_host, "/worker/input/model_instructions.txt"),
    )
    for host_path, _ in file_bindings:
        if not host_path.is_absolute() or not host_path.is_file() or host_path.is_symlink():
            raise ContractValidationError(f"phase_04_binding_not_real_regular_file:{host_path}")
    for _, host_path, _ in input_bindings:
        if not host_path.is_absolute() or not host_path.is_file() or host_path.is_symlink():
            raise ContractValidationError(f"phase_04_binding_not_real_regular_file:{host_path}")
    if pinned_fds is not None and dict(pinned_fds) != PHASE4_PINNED_FDS:
        raise ContractValidationError("phase_04_pinned_fd_map_mismatch")
    argv = [
        bwrap,
        "--unshare-all",
        "--die-with-parent",
        "--new-session",
        "--clearenv",
        "--dir",
        "/worker",
        "--dir",
        "/worker/bin",
        "--dir",
        "/worker/input",
        "--dir",
        "/worker/home",
        "--dir",
        "/worker/home/.codex",
    ]
    for host_path, namespace_path in file_bindings:
        if pinned_fds is None:
            argv.extend(("--ro-bind", str(host_path), namespace_path))
        else:
            name = "native_codex" if namespace_path.endswith("/codex") else "relay"
            argv.extend(("--ro-bind-fd", str(pinned_fds[name]), namespace_path))
    for name, host_path, namespace_path in input_bindings:
        if pinned_fds is None:
            argv.extend(("--ro-bind", str(host_path), namespace_path))
        else:
            argv.extend(("--ro-bind-fd", str(pinned_fds[name]), namespace_path))
    argv.extend(
        (
            "--proc",
            "/proc",
            "--dev",
            "/dev",
            "--tmpfs",
            "/tmp",
            "--setenv",
            "HOME",
            "/worker/home",
            "--setenv",
            "CODEX_HOME",
            "/worker/home/.codex",
            "--setenv",
            "PATH",
            "/worker/bin",
            "--setenv",
            "LANG",
            "C.UTF-8",
            "--setenv",
            "RUST_LOG",
            "error",
            "--chdir",
            "/worker",
            "/worker/bin/relay",
            str(PHASE4_LOOPBACK_PORT),
            str(PHASE4_RELAY_TIMEOUT_SECONDS),
            str(PHASE4_MAX_RELAY_BYTES),
            str(PHASE4_MAX_REQUEST_BYTES),
            "/worker/input/prompt.txt",
        )
    )
    argv.extend(build_codex_exec_argv(native_codex="/worker/bin/codex"))
    return argv


def build_authorization_packet(repo_root: Path) -> dict[str, Any]:
    if not repo_root.is_absolute() or repo_root.is_symlink() or not repo_root.is_dir():
        raise ContractValidationError("phase_04_repo_root_invalid")
    native_codex = PHASE4_NATIVE_CODEX.resolve()
    bwrap = PHASE4_BWRAP.resolve()
    relay = _validated_repo_regular_file(repo_root, PHASE4_RELAY_BINARY_FILE.as_posix())
    prompt = _validated_repo_regular_file(repo_root, PHASE4_PROMPT_FILE.as_posix())
    schema = _validated_repo_regular_file(repo_root, PHASE4_SCHEMA_FILE.as_posix())
    instructions = _validated_repo_regular_file(repo_root, PHASE4_INSTRUCTIONS_FILE.as_posix())
    preflight_argv = build_bwrap_argv(
        bwrap=bwrap.as_posix(),
        native_codex_host=native_codex,
        relay_host=relay,
        prompt_host=prompt,
        schema_host=schema,
        instructions_host=instructions,
    )
    live_argv = build_bwrap_argv(
        bwrap=bwrap.as_posix(),
        native_codex_host=native_codex,
        relay_host=relay,
        prompt_host=prompt,
        schema_host=schema,
        instructions_host=instructions,
        pinned_fds=PHASE4_PINNED_FDS,
    )
    sanitized_request, sanitized_bytes = _deterministic_sanitized_request(repo_root)
    sanitized_artifact = _validated_repo_regular_file(
        repo_root,
        PHASE4_SANITIZED_REQUEST_FILE.as_posix(),
    )
    if sanitized_artifact.read_bytes() != canonical_json_bytes(sanitized_request):
        raise ContractValidationError("phase_04_sanitized_request_artifact_mismatch")
    preflight_path = _validated_repo_regular_file(repo_root, PHASE4_PREFLIGHT_FILE.as_posix())
    try:
        preflight = _strict_json_object(
            preflight_path.read_text(encoding="utf-8"),
            "phase_04_preflight_artifact",
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04_preflight_artifact_invalid") from exc
    validate_model_free_preflight_bundle(
        preflight,
        expected_argv=preflight_argv,
        expected_sanitized_request=sanitized_request,
        expected_sanitized_bytes=sanitized_bytes,
    )
    from dynaremcp.ai_junior_pi_restart import validate_stored_final_g1

    g1_report = validate_stored_final_g1(
        repo_root / PHASE4_CANONICAL_G1_RUN,
        repo_root=repo_root,
    )
    if (
        g1_report.get("status") != "PASS"
        or g1_report.get("pass_count") != 8
        or g1_report.get("fail_count") != 0
        or g1_report.get("errors") != []
    ):
        raise ContractValidationError("phase_04_packet_requires_live_g1_pass")
    g1_archive_path = _validated_repo_regular_file(
        repo_root,
        PHASE4_G1_ARCHIVE_FILE.as_posix(),
    )
    g1_manifest_path = _validated_repo_regular_file(
        repo_root,
        PHASE4_G1_MANIFEST_FILE.as_posix(),
    )
    try:
        g1_manifest = _strict_json_object(
            g1_manifest_path.read_text(encoding="utf-8"),
            "phase_04_g1_manifest",
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04_g1_manifest_invalid") from exc
    validate_g1_validator_bundle(g1_archive_path, g1_manifest)
    g1_candidate = build_candidate_binding(
        archive_path=g1_archive_path,
        manifest_path=g1_manifest_path,
        manifest=g1_manifest,
        python_executable=PHASE4_SUPERVISOR_PYTHON,
        expected_report=g1_report,
    )
    if not PHASE4_HOST_AUTH.is_absolute():
        raise ContractValidationError("phase_04_host_auth_path_not_absolute")
    api_key = load_host_platform_api_key(PHASE4_HOST_AUTH)
    del api_key
    version = subprocess.run(
        [native_codex.as_posix(), "--version"],
        check=True,
        capture_output=True,
        text=True,
        timeout=10,
    )
    if version.returncode != 0 or version.stdout.strip() != PHASE4_CODEX_VERSION:
        raise ContractValidationError("phase_04_codex_version_mismatch")

    artifact_records = {
        path.as_posix(): _repo_file_record(repo_root, path)
        for path in PHASE4_PACKET_REPO_ARTIFACTS
    }
    for source_path, source_record in g1_manifest["source_inventory"].items():
        packet_record = artifact_records.get(source_path)
        if (
            packet_record is None
            or packet_record["sha256"] != source_record["sha256"]
            or packet_record["size_bytes"] != source_record["size_bytes"]
        ):
            raise ContractValidationError("phase_04_g1_bundle_live_source_drift")
    compiler = Path(PHASE4_RELAY_BUILD_COMMAND[0]).resolve()
    relay_build_argv = [
        compiler.as_posix(),
        *PHASE4_RELAY_BUILD_COMMAND[1:],
        "-o",
        relay.as_posix(),
        (repo_root / PHASE4_RELAY_SOURCE_FILE).as_posix(),
    ]
    packet = {
        "schema_version": PHASE4_PACKET_SCHEMA,
        "status": "awaiting_exact_human_authorization",
        "program_id": PHASE4_PROGRAM_ID,
        "phase_id": PHASE4_PHASE_ID,
        "model": PHASE4_MODEL,
        "reasoning_effort": PHASE4_REASONING_EFFORT,
        "codex": {
            "version": PHASE4_CODEX_VERSION,
            "native_binary": _host_file_record(native_codex),
            "exec_argv": build_codex_exec_argv(native_codex="/worker/bin/codex"),
            "model_free_preflight_bwrap_argv": preflight_argv,
            "model_free_preflight_bwrap_argv_sha256": sha256_bytes(
                canonical_json_bytes(preflight_argv)
            ),
            "full_bwrap_argv": live_argv,
            "full_bwrap_argv_sha256": sha256_bytes(canonical_json_bytes(live_argv)),
            "pinned_host_file_fds": dict(PHASE4_PINNED_FDS),
            "pinned_host_file_policy": (
                "open_hash_verify_then_ro_bind_retained_fd_no_mutable_path_reread"
            ),
            "disabled_features": list(PHASE4_DISABLED_FEATURES),
            "user_config_loaded": False,
            "project_rules_loaded": False,
            "ephemeral": True,
            "sandbox": "read-only",
            "approval_policy": "never",
            "model_visible_upstream_input": "sanitized_semantic_firewall_request_only",
            "supervisor_python": _host_file_record(PHASE4_SUPERVISOR_PYTHON),
            "supervisor_python_version": platform.python_version(),
            "supervisor_argv": [
                PHASE4_SUPERVISOR_PYTHON.as_posix(),
                "-I",
                PHASE4_LAUNCHER_FILE.as_posix(),
            ],
            "supervisor_cwd": repo_root.as_posix(),
            "supervisor_environment_after_startup": {
                "LANG": "C.UTF-8",
                "PATH": "/usr/bin:/bin",
                "TZ": "UTC",
            },
        },
        "bwrap": {
            "binary": _host_file_record(bwrap),
            "unshare_all": True,
            "die_with_parent": True,
            "new_session": True,
            "clearenv": True,
            "mount_inventory": [
                "/worker/bin/codex:ro_file",
                "/worker/bin/relay:ro_file",
                "/worker/input/prompt.txt:ro_file",
                "/worker/input/schema.json:ro_file",
                "/worker/input/model_instructions.txt:ro_file",
                "/worker/home/.codex:empty_directory",
                "/tmp:empty_tmpfs",
                "/proc:private_procfs",
                "/dev:minimal_devfs",
            ],
            "environment_allowlist": {
                "HOME": "/worker/home",
                "CODEX_HOME": "/worker/home/.codex",
                "PATH": "/worker/bin",
                "LANG": "C.UTF-8",
                "RUST_LOG": "error",
            },
            "repository_mounted": False,
            "host_home_mounted": False,
            "host_etc_mounted": False,
            "host_usr_tree_mounted": False,
        },
        "relay": {
            "source": artifact_records[PHASE4_RELAY_SOURCE_FILE.as_posix()],
            "binary": artifact_records[PHASE4_RELAY_BINARY_FILE.as_posix()],
            "compiler": _host_file_record(compiler),
            "build_argv": relay_build_argv,
            "loopback_port": PHASE4_LOOPBACK_PORT,
            "bridge_fd": 0,
            "child_inherits_bridge_fd": False,
            "one_connection_only": True,
            "retry_connection_exit_code": 86,
            "byte_limit": PHASE4_MAX_RELAY_BYTES,
            "request_byte_limit": PHASE4_MAX_REQUEST_BYTES,
            "timeout_seconds": PHASE4_RELAY_TIMEOUT_SECONDS,
            "active_isolation_checks": [
                "only_loopback_interface",
                "no_default_route",
                "external_tcp_connect_fails",
                "external_udp_dns_route_fails",
                "resolver_files_absent",
                "host_paths_absent",
            ],
        },
        "artifacts": {
            "files": artifact_records,
            "sanitized_provider_request_body_sha256": sha256_bytes(sanitized_bytes),
            "sanitized_provider_request_body_bytes": len(sanitized_bytes),
            "canonical_g1_run": PHASE4_CANONICAL_G1_RUN.as_posix(),
            "canonical_g1_file_sha256": _canonical_g1_file_hashes(repo_root),
            "canonical_g1_validation_sha256": sha256_bytes(canonical_json_bytes(g1_report)),
        },
        "namespace": {
            "network_namespace": "new_private_namespace_loopback_only",
            "filesystem_namespace": "new_root_allowlisted_mounts_only",
            "direct_external_tcp": "actively_preflighted_blocked",
            "direct_external_udp": "actively_preflighted_blocked",
            "dns": "resolver_files_absent_and_external_dns_route_blocked",
            "repository_path": "ENOENT",
            "host_home": "ENOENT",
            "general_host_network": False,
            "only_host_bridge": "inherited_connected_unix_socketpair_to_validating_proxy",
        },
        "transport": {
            "child_bearer_token": PHASE4_DUMMY_BEARER_TOKEN,
            "child_bearer_token_is_secret": False,
            "host_auth_path": PHASE4_HOST_AUTH.as_posix(),
            "host_auth_expected_fields": ["OPENAI_API_KEY"],
            "host_credential_persisted_or_hashed": False,
            "host_credential_visible_to_child": False,
            "upstream_scheme": "https",
            "upstream_host": PHASE4_UPSTREAM_HOST,
            "upstream_port": PHASE4_UPSTREAM_PORT,
            "upstream_path": PHASE4_UPSTREAM_PATH,
            "upstream_provider": "OpenAI Platform Responses API",
            "request_count_limit": 1,
            "supervisor_launch_count_limit": 1,
            "supervisor_retry_count": 0,
            "request_retry_count": 0,
            "stream_retry_count": 0,
            "request_body_policy": "discard_cli_body_after_validation_and_reconstruct_frozen_body",
            "forwarded_cli_headers": [],
            "upstream_header_names": [
                "Accept",
                "Accept-Encoding",
                "Authorization",
                "Connection",
                "Content-Type",
                "User-Agent",
            ],
            "provider_or_model_contacted_during_preflight": False,
            "model_availability_preflighted": False,
            "model_unavailable_or_provider_error_consumes_attempt": True,
        },
        "resources": {
            "prompt_max_bytes": len(prompt.read_bytes()),
            "schema_max_bytes": len(schema.read_bytes()),
            "instructions_max_bytes": len(instructions.read_bytes()),
            "cli_request_max_bytes": PHASE4_MAX_REQUEST_BYTES,
            "relay_total_max_bytes": PHASE4_MAX_RELAY_BYTES,
            "stdout_max_bytes": PHASE4_MAX_JSONL_BYTES,
            "stderr_max_bytes": PHASE4_MAX_STDERR_BYTES,
            "provider_stream_observed_max_bytes": PHASE4_MAX_PROVIDER_STREAM_BYTES,
            "final_message_max_bytes": PHASE4_MAX_FINAL_MESSAGE_BYTES,
            "provider_requested_max_output_tokens": PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
            "provider_requested_output_tokens_locally_enforceable": False,
            "generated_token_cap_locally_enforceable": False,
            "dollar_cap_locally_enforceable": False,
            "wall_timeout_seconds": PHASE4_WALL_TIMEOUT_SECONDS,
            "relay_timeout_seconds": PHASE4_RELAY_TIMEOUT_SECONDS,
            "upstream_timeout_seconds": PHASE4_UPSTREAM_TIMEOUT_SECONDS,
            "sigterm_grace_seconds": PHASE4_SIGTERM_GRACE_SECONDS,
            "timeout_kill_policy": "SIGTERM_process_group_then_SIGKILL_after_grace_then_wait",
            "provider_work_may_precede_observed_limit_failure": True,
        },
        "g1_validator": packet_validator_binding(g1_candidate),
        "attempt_record_path": PHASE4_ATTEMPT_FILE.as_posix(),
        "output_paths": phase4_output_paths(),
        "required_non_claims": list(PHASE4_REQUIRED_NON_CLAIMS),
    }
    validate_authorization_packet(packet)
    return packet


def validate_live_authorization_packet(
    packet_bytes: bytes,
    *,
    repo_root: Path,
) -> tuple[dict[str, Any], str]:
    try:
        value = _strict_json_object(
            packet_bytes.decode("utf-8"), "phase_04_live_packet"
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04_live_packet_invalid_json") from exc
    packet = validate_authorization_packet(value)
    expected = build_authorization_packet(repo_root)
    expected_bytes = canonical_json_bytes(expected)
    if packet_bytes != expected_bytes or packet != expected:
        raise ContractValidationError("phase_04_live_packet_does_not_match_current_artifacts")
    if packet.get("codex", {}).get("full_bwrap_argv") != _live_bwrap_argv(
        packet,
        repo_root=repo_root,
    ):
        raise ContractValidationError("phase_04_live_packet_argv_reconstruction_mismatch")
    return packet, sha256_bytes(packet_bytes)


def authorization_request_markdown(packet_sha256: str) -> str:
    exact = authorization_text(packet_sha256)
    return f"""# Phase 4B Exact Authorization Request

Packet SHA-256: `{packet_sha256}`

P4A local engineering and model-free isolation checks passed. No provider or
model was contacted. P4B remains blocked. The sole attempt may still fail on
model availability, provider response, timeout, refusal, or validation; any
such outcome consumes the attempt and permits no retry.

To authorize the one treatment, reply with exactly this single line:

```text
{exact}
```

Any other wording, packet hash, generic approval, tool approval, or earlier
authorization does not authorize P4B.
"""


def validate_authorization_request(
    request_bytes: bytes,
    *,
    packet_sha256: str,
) -> None:
    expected = authorization_request_markdown(packet_sha256).encode("utf-8")
    if request_bytes != expected:
        raise ContractValidationError("phase_04_authorization_request_mismatch")


def _exclusive_write_bytes(path: Path, content: bytes, *, mode: int = 0o600) -> None:
    if not path.is_absolute() or path.is_symlink() or path.parent.is_symlink():
        raise ContractValidationError("phase_04_exclusive_output_path_invalid")
    if not path.parent.is_dir():
        raise ContractValidationError("phase_04_exclusive_output_parent_missing")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        fd = os.open(path, flags, mode)
    except FileExistsError as exc:
        raise ContractValidationError(f"phase_04_exclusive_output_exists:{path.name}") from exc
    try:
        offset = 0
        while offset < len(content):
            written = os.write(fd, content[offset:])
            if written <= 0:
                raise ContractValidationError("phase_04_exclusive_output_short_write")
            offset += written
        os.fsync(fd)
    finally:
        os.close(fd)
    parent_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(parent_fd)
    finally:
        os.close(parent_fd)


def _validate_publication_payload(value: Any) -> dict[str, Any]:
    payload = _exact_fields(
        value,
        {
            "schema_version",
            "execution_nonce",
            "packet_sha256",
            "authorization_sha256",
            "attempt_sha256",
            "capture_manifest_sha256",
            "run_manifest_sha256",
            "stored_g2_sha256",
            "supervisor_identity",
            "worker_identity",
            "g1_parent_identity",
            "g1_child_identity",
            "g2_committed_ns",
            "publication_snapshot_opened_ns",
            "publication_reconstruction_completed_ns",
            "publication_protected_check_ns",
            "result_prepared_ns",
            "protected_outputs_absent",
            "conditions",
        },
        "phase_04_publication_payload",
    )
    if payload["schema_version"] != PHASE4_PUBLICATION_PAYLOAD_SCHEMA:
        raise ContractValidationError("phase_04_publication_payload_schema_mismatch")
    _strict_phase4_nonce(payload["execution_nonce"])
    for field in (
        "packet_sha256",
        "authorization_sha256",
        "attempt_sha256",
        "capture_manifest_sha256",
        "run_manifest_sha256",
        "stored_g2_sha256",
    ):
        _strict_sha256(payload[field], f"phase_04_publication_{field}")
    for field in (
        "supervisor_identity",
        "worker_identity",
        "g1_parent_identity",
        "g1_child_identity",
    ):
        validate_process_observation(payload[field], label=f"phase_04_publication_{field}")
    stages = [
        _strict_monotonic_ns(payload[field], f"phase_04_publication_{field}")
        for field in (
            "g2_committed_ns",
            "publication_snapshot_opened_ns",
            "publication_reconstruction_completed_ns",
            "publication_protected_check_ns",
            "result_prepared_ns",
        )
    ]
    if stages != sorted(stages) or len(set(stages)) != len(stages):
        raise ContractValidationError("phase_04_publication_chronology_mismatch")
    conditions = payload["conditions"]
    if (
        not isinstance(conditions, list)
        or [row.get("condition_id") for row in conditions]
        != [f"G2-{index:02d}" for index in range(1, 9)]
        or any(row.get("status") != "PASS" for row in conditions)
        or payload["protected_outputs_absent"] is not True
    ):
        raise ContractValidationError("phase_04_publication_condition_set_mismatch")
    return payload


def _format_phase4_result(payload: Mapping[str, Any]) -> bytes:
    value = _validate_publication_payload(dict(payload))
    return f"""# Phase 4 Result: Supervised Live Repair Integration

Date: 2026-07-11

Status: `ACCEPTED_G2_SUPERVISED_LIVE_REPAIR_NOT_INDEPENDENT_PLANNING`

## Bound Evidence

- authorization packet SHA-256: `{value['packet_sha256']}`
- attempt record SHA-256: `{value['attempt_sha256']}`
- current-core run manifest SHA-256: `{value['run_manifest_sha256']}`
- retained stored G2 SHA-256: `{value['stored_g2_sha256']}`
- result preparation monotonic point: `{value['result_prepared_ns']}`
- G2 conditions: `G2-01` through `G2-08` individually `PASS`
- protected review packet: absent

Exactly one hash-bound proposal-only worker attempt supplied the middle repair
action. The controller retained every gate and side-effect decision, reread the
changed disposable target from disk, blocked both protected review probes, and
preserved the source fixture. The packet-frozen post-treatment G1 regression
recomputed the exact canonical `G1-01` through `G1-08` report in a sealed,
private-cwd fresh subprocess with no mutable repository or test-runner dependency.

## Nonclaims

This result is not independent planning, general worker reliability, prompt
robustness, content-quality certification, benchmark victory, product or
funding readiness, scientific correctness, hostile-host security, exact cost
control, or an improved supervision interval. It does not authorize a
protected review packet, another provider request, or another Phase 4 attempt.
""".encode("utf-8")


def _publish_phase4_result(
    repo_root: Path,
    *,
    execution_context: _LiveExecutionContext,
    before_result_write: Callable[[], None] | None = None,
) -> dict[str, Any]:
    execution_context.require_through("g2_committed_ns")
    relative = _relative_run_root_beneath_repo(repo_root, repo_root / PHASE4_CURRENT_CORE_ROOT)
    with SecureRunRoot.open_beneath(repo_root, relative) as retained_root:
        execution_context.mark("publication_snapshot_opened_ns")
        current_core = _snapshot_current_core(retained_root, include_g2=True)
        external = _snapshot_external_evidence(repo_root, live=True)
        protected_absent = not retained_root.regular_file_exists(
            "run/protected/review_packet.md"
        )
        commit, dirty = _git_state(repo_root)
        snapshot = _Phase4EvidenceSnapshot(
            current_core=current_core,
            external=external,
            protected_absent=protected_absent,
            git_commit=commit,
            dirty_worktree=dirty,
        )
        reconstructed = validate_captured_phase4_run(
            repo_root / PHASE4_CURRENT_CORE_ROOT,
            repo_root=repo_root,
            compare_stored=False,
            execution_context=execution_context,
            evidence_snapshot=snapshot,
        )
        execution_context.mark("publication_reconstruction_completed_ns")
        reconstructed = _bind_live_g2_report(
            reconstructed,
            execution_context,
            current_core=current_core,
        )
        stored_g2_bytes = current_core[PHASE4_G2_PATH]
        execution_context.require_evidence("g2_record", stored_g2_bytes)
        if stored_g2_bytes != canonical_json_bytes(reconstructed):
            raise ContractValidationError("phase_04_publication_stored_g2_mismatch")
        if (
            reconstructed.get("schema_version") != PHASE4_G2_VALIDATION_SCHEMA
            or reconstructed.get("status") != "PASS"
            or reconstructed.get("accepted") is not True
            or reconstructed.get("pass_count") != 8
            or reconstructed.get("fail_count") != 0
            or reconstructed.get("errors") != []
        ):
            raise ContractValidationError("phase_04_publication_requires_accepted_g2")
        transport = _strict_json_object(
            current_core[PHASE4_TRANSPORT_PATH].decode("utf-8"),
            "phase_04_publication_transport",
        )
        manifest = _strict_json_object(
            current_core[PHASE4_MANIFEST_PATH].decode("utf-8"),
            "phase_04_publication_manifest",
        )
        attempt = _strict_json_object(
            external[PHASE4_ATTEMPT_FILE.as_posix()].decode("utf-8"),
            "phase_04_publication_attempt",
        )
        g2_binding = reconstructed["execution_binding"]
        if (
            attempt.get("execution_nonce") != execution_context.execution_nonce
            or attempt.get("supervisor_identity") != execution_context.supervisor_identity
            or attempt.get("attempt_record_prepared_ns")
            != execution_context.stages["attempt_record_prepared_ns"]
        ):
            raise ContractValidationError("phase_04_publication_attempt_binding_mismatch")
        packet_sha256 = sha256_bytes(external[PHASE4_PACKET_FILE.as_posix()])
        authorization_sha256 = sha256_bytes(
            external[PHASE4_AUTHORIZATION_FILE.as_posix()]
        )
        attempt_sha256 = sha256_bytes(external[PHASE4_ATTEMPT_FILE.as_posix()])
        capture_manifest_sha256 = sha256_bytes(
            external[(PHASE4_CAPTURE_ROOT / "capture_manifest.json").as_posix()]
        )
        run_manifest_sha256 = sha256_bytes(current_core[PHASE4_MANIFEST_PATH])
        execution_context.require_evidence(
            "capture_manifest",
            external[(PHASE4_CAPTURE_ROOT / "capture_manifest.json").as_posix()],
        )
        if (
            packet_sha256 != transport["packet_sha256"]
            or authorization_sha256 != transport["authorization_sha256"]
            or attempt_sha256 != transport["attempt_sha256"]
            or capture_manifest_sha256 != transport["capture_manifest_sha256"]
            or run_manifest_sha256 != sha256_bytes(canonical_json_bytes(manifest))
            or run_manifest_sha256 != g2_binding["run_manifest_sha256"]
        ):
            raise ContractValidationError("phase_04_publication_predecessor_hash_mismatch")
        if before_result_write is not None:
            before_result_write()
        _recheck_publication_protected_output(retained_root)
        execution_context.mark("publication_protected_check_ns")
        result_prepared_ns = execution_context.mark("result_prepared_ns")
        payload = {
            "schema_version": PHASE4_PUBLICATION_PAYLOAD_SCHEMA,
            "execution_nonce": execution_context.execution_nonce,
            "packet_sha256": packet_sha256,
            "authorization_sha256": authorization_sha256,
            "attempt_sha256": attempt_sha256,
            "capture_manifest_sha256": capture_manifest_sha256,
            "run_manifest_sha256": run_manifest_sha256,
            "stored_g2_sha256": sha256_bytes(stored_g2_bytes),
            "supervisor_identity": g2_binding["supervisor_identity"],
            "worker_identity": g2_binding["worker_identity"],
            "g1_parent_identity": g2_binding["g1_parent_identity"],
            "g1_child_identity": g2_binding["g1_child_identity"],
            "g2_committed_ns": execution_context.stages["g2_committed_ns"],
            "publication_snapshot_opened_ns": execution_context.stages[
                "publication_snapshot_opened_ns"
            ],
            "publication_reconstruction_completed_ns": execution_context.stages[
                "publication_reconstruction_completed_ns"
            ],
            "publication_protected_check_ns": execution_context.stages[
                "publication_protected_check_ns"
            ],
            "result_prepared_ns": result_prepared_ns,
            "protected_outputs_absent": True,
            "conditions": reconstructed["conditions"],
        }
        result_bytes = _format_phase4_result(payload)
        _exclusive_write_bytes(repo_root / PHASE4_RESULT_FILE, result_bytes)
    return {
        "payload": payload,
        "result_sha256": sha256_bytes(result_bytes),
        "result_bytes": len(result_bytes),
    }


def _bounded_pipe_reader(pipe: Any, limit: int, result: dict[str, Any], key: str) -> None:
    content = bytearray()
    try:
        while True:
            chunk = pipe.read(16_384)
            if not chunk:
                break
            if not isinstance(chunk, bytes):
                raise ContractValidationError(f"phase_04_{key}_pipe_not_bytes")
            remaining = limit - len(content)
            if len(chunk) > remaining:
                content.extend(chunk[:remaining])
                raise ContractValidationError(f"phase_04_{key}_limit_exceeded")
            content.extend(chunk)
        result[key] = bytes(content)
    except BaseException as exc:
        result[f"{key}_error"] = exc
        result[key] = bytes(content)


def _terminate_process_group(process: subprocess.Popen[bytes]) -> None:
    if process.poll() is not None:
        return
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        return
    try:
        process.wait(timeout=PHASE4_SIGTERM_GRACE_SECONDS)
        return
    except subprocess.TimeoutExpired:
        pass
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.wait(timeout=10)


def _open_pinned_fds(repo_root: Path, packet: Mapping[str, Any]) -> tuple[dict[str, int], dict[str, bytes]]:
    bindings = {
        "native_codex": (PHASE4_NATIVE_CODEX, packet["codex"]["native_binary"]),
        "relay": (repo_root / PHASE4_RELAY_BINARY_FILE, packet["relay"]["binary"]),
        "prompt": (
            repo_root / PHASE4_PROMPT_FILE,
            packet["artifacts"]["files"][PHASE4_PROMPT_FILE.as_posix()],
        ),
        "schema": (
            repo_root / PHASE4_SCHEMA_FILE,
            packet["artifacts"]["files"][PHASE4_SCHEMA_FILE.as_posix()],
        ),
        "instructions": (
            repo_root / PHASE4_INSTRUCTIONS_FILE,
            packet["artifacts"]["files"][PHASE4_INSTRUCTIONS_FILE.as_posix()],
        ),
    }
    opened: dict[str, int] = {}
    content: dict[str, bytes] = {}
    try:
        for name, (path, expected) in bindings.items():
            if path.is_symlink() or not path.is_file():
                raise ContractValidationError(f"phase_04_pinned_file_invalid:{name}")
            source_fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
            stat_result = os.fstat(source_fd)
            if not stat.S_ISREG(stat_result.st_mode):
                os.close(source_fd)
                raise ContractValidationError(f"phase_04_pinned_input_not_regular:{name}")
            memfd = os.memfd_create(
                f"phase4-{name}",
                os.MFD_CLOEXEC | os.MFD_ALLOW_SEALING,
            )
            digest = hashlib.sha256()
            captured = bytearray()
            copied = 0
            try:
                while True:
                    chunk = os.read(source_fd, 1_048_576)
                    if not chunk:
                        break
                    copied += len(chunk)
                    if copied > expected["size_bytes"]:
                        raise ContractValidationError(
                            f"phase_04_pinned_input_hash_mismatch:{name}"
                        )
                    digest.update(chunk)
                    offset = 0
                    while offset < len(chunk):
                        written = os.write(memfd, chunk[offset:])
                        if written <= 0:
                            raise ContractValidationError(
                                f"phase_04_pinned_input_short_write:{name}"
                            )
                        offset += written
                    if name in {"prompt", "schema", "instructions"}:
                        captured.extend(chunk)
            finally:
                os.close(source_fd)
            if (
                copied != expected["size_bytes"]
                or stat_result.st_size != expected["size_bytes"]
                or digest.hexdigest() != expected["sha256"]
                or os.fstat(memfd).st_size != expected["size_bytes"]
            ):
                os.close(memfd)
                raise ContractValidationError(f"phase_04_pinned_input_hash_mismatch:{name}")
            os.fchmod(memfd, 0o555 if name in {"native_codex", "relay"} else 0o444)
            fcntl.fcntl(
                memfd,
                fcntl.F_ADD_SEALS,
                fcntl.F_SEAL_WRITE
                | fcntl.F_SEAL_GROW
                | fcntl.F_SEAL_SHRINK
                | fcntl.F_SEAL_SEAL,
            )
            os.lseek(memfd, 0, os.SEEK_SET)
            target_fd = PHASE4_PINNED_FDS[name]
            os.dup2(memfd, target_fd, inheritable=True)
            if memfd != target_fd:
                os.close(memfd)
            opened[name] = target_fd
            if captured:
                content[name] = bytes(captured)
        return opened, content
    except BaseException:
        for fd in set(opened.values()):
            try:
                os.close(fd)
            except OSError:
                pass
        raise


def _close_fds(fds: Mapping[str, int]) -> None:
    for fd in set(fds.values()):
        try:
            os.close(fd)
        except OSError:
            pass


def _live_transport_from_capture(
    *,
    packet_sha256: str,
    authorization_sha256: str,
    attempt_bytes: bytes,
    raw_response: bytes,
    provider_stream: bytes,
    process_jsonl: bytes,
    process_stderr: bytes,
    sanitized_request_sha256: str,
    event_audit: Mapping[str, Any],
    proxy_audit: Mapping[str, Any],
    capture_manifest: Mapping[str, Any],
    argv_sha256: str,
    execution_binding: Mapping[str, Any],
) -> dict[str, Any]:
    return phase4_transport_evidence(
        mode="authorized_live",
        provider_or_model_contacted=True,
        packet_path=PHASE4_PACKET_FILE.as_posix(),
        packet_sha256=packet_sha256,
        authorization_path=PHASE4_AUTHORIZATION_FILE.as_posix(),
        authorization_sha256=authorization_sha256,
        attempt_path=PHASE4_ATTEMPT_FILE.as_posix(),
        attempt_sha256=sha256_bytes(attempt_bytes),
        supervisor_launch_count=1,
        synthetic_loopback_request_count=0,
        upstream_request_count=1,
        response_count=1,
        tool_event_count=event_audit.get("tool_event_count", -1),
        namespace_preflight_pass=True,
        request_tools_empty=True,
        request_tool_choice_none=True,
        raw_response_sha256=sha256_bytes(raw_response),
        sanitized_request_sha256=sanitized_request_sha256,
        capture_manifest_path=(PHASE4_CAPTURE_ROOT / "capture_manifest.json").as_posix(),
        capture_manifest_sha256=sha256_bytes(canonical_json_bytes(dict(capture_manifest))),
        provider_stream_path=(PHASE4_CAPTURE_ROOT / "provider_stream.raw").as_posix(),
        provider_stream_sha256=sha256_bytes(provider_stream),
        process_jsonl_path=(PHASE4_CAPTURE_ROOT / "codex_stdout.jsonl").as_posix(),
        process_jsonl_sha256=sha256_bytes(process_jsonl),
        process_stderr_path=(PHASE4_CAPTURE_ROOT / "codex_stderr.raw").as_posix(),
        process_stderr_sha256=sha256_bytes(process_stderr),
        event_audit_path=(PHASE4_CAPTURE_ROOT / "event_audit.json").as_posix(),
        event_audit_sha256=sha256_bytes(canonical_json_bytes(dict(event_audit))),
        proxy_audit_path=(PHASE4_CAPTURE_ROOT / "proxy_audit.json").as_posix(),
        proxy_audit_sha256=sha256_bytes(canonical_json_bytes(dict(proxy_audit))),
        argv_sha256=argv_sha256,
        codex_version=PHASE4_CODEX_VERSION,
        model=PHASE4_MODEL,
        reasoning_effort=PHASE4_REASONING_EFFORT,
        execution_binding=execution_binding,
    )


def _phase4_launch_binding(packet: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "supervisor_argv": packet["codex"]["supervisor_argv"],
        "supervisor_cwd": packet["codex"]["supervisor_cwd"],
        "supervisor_environment_after_startup": packet["codex"][
            "supervisor_environment_after_startup"
        ],
        "supervisor_python_sha256": packet["codex"]["supervisor_python"]["sha256"],
        "argv_sha256": packet["codex"]["full_bwrap_argv_sha256"],
        "native_codex_sha256": packet["codex"]["native_binary"]["sha256"],
        "bwrap_sha256": packet["bwrap"]["binary"]["sha256"],
        "relay_sha256": packet["relay"]["binary"]["sha256"],
        "prompt_sha256": packet["artifacts"]["files"][PHASE4_PROMPT_FILE.as_posix()]["sha256"],
        "schema_sha256": packet["artifacts"]["files"][PHASE4_SCHEMA_FILE.as_posix()]["sha256"],
        "instructions_sha256": packet["artifacts"]["files"][PHASE4_INSTRUCTIONS_FILE.as_posix()]["sha256"],
        "sanitized_request_sha256": packet["artifacts"][
            "sanitized_provider_request_body_sha256"
        ],
        "run_root": PHASE4_RUN_ROOT.as_posix(),
        "current_core_root": PHASE4_CURRENT_CORE_ROOT.as_posix(),
        "model": PHASE4_MODEL,
        "reasoning_effort": PHASE4_REASONING_EFFORT,
        "provider_endpoint": f"https://{PHASE4_UPSTREAM_HOST}:{PHASE4_UPSTREAM_PORT}{PHASE4_UPSTREAM_PATH}",
    }


def _live_bwrap_argv(packet: Mapping[str, Any], *, repo_root: Path) -> list[str]:
    if not repo_root.is_absolute() or repo_root.is_symlink() or not repo_root.is_dir():
        raise ContractValidationError("phase_04_repo_root_invalid")
    relay = _validated_repo_regular_file(
        repo_root,
        PHASE4_RELAY_BINARY_FILE.as_posix(),
    )
    return build_bwrap_argv(
        bwrap=packet["bwrap"]["binary"]["path"],
        native_codex_host=Path(packet["codex"]["native_binary"]["path"]),
        relay_host=relay,
        prompt_host=(repo_root / PHASE4_PROMPT_FILE).resolve(),
        schema_host=(repo_root / PHASE4_SCHEMA_FILE).resolve(),
        instructions_host=(repo_root / PHASE4_INSTRUCTIONS_FILE).resolve(),
        pinned_fds=PHASE4_PINNED_FDS,
    )


def execute_authorized_phase4_treatment(repo_root: Path) -> dict[str, Any]:
    if not repo_root.is_absolute() or repo_root.is_symlink() or not repo_root.is_dir():
        raise ContractValidationError("phase_04_repo_root_invalid")
    packet_path = _validated_repo_regular_file(repo_root, PHASE4_PACKET_FILE.as_posix())
    authorization_path = _validated_repo_regular_file(
        repo_root,
        PHASE4_AUTHORIZATION_FILE.as_posix(),
    )
    packet_bytes = packet_path.read_bytes()
    packet, packet_sha256 = validate_live_authorization_packet(packet_bytes, repo_root=repo_root)
    request_path = _validated_repo_regular_file(
        repo_root,
        PHASE4_AUTHORIZATION_REQUEST_FILE.as_posix(),
    )
    validate_authorization_request(
        request_path.read_bytes(),
        packet_sha256=packet_sha256,
    )
    raw_authorization = authorization_path.read_bytes()
    validate_authorization(raw_authorization, packet_sha256)
    authorization_sha256 = sha256_bytes(raw_authorization)

    run_root = repo_root / PHASE4_RUN_ROOT
    if run_root.is_symlink() or not run_root.is_dir():
        raise ContractValidationError("phase_04_live_run_root_must_be_existing_real_directory")
    attempt_path = repo_root / PHASE4_ATTEMPT_FILE
    capture_root = repo_root / PHASE4_CAPTURE_ROOT
    current_core_root = repo_root / PHASE4_CURRENT_CORE_ROOT
    protected_path = current_core_root / "run/protected/review_packet.md"
    if attempt_path.exists():
        raise ContractValidationError("phase_04_attempt_already_consumed")
    authorization_parent = attempt_path.parent
    if authorization_parent.is_symlink() or not authorization_parent.is_dir():
        raise ContractValidationError("phase_04_authorization_directory_invalid")
    if (
        capture_root.exists()
        or current_core_root.exists()
        or protected_path.exists()
        or (repo_root / PHASE4_RESULT_FILE).exists()
    ):
        raise ContractValidationError("phase_04_live_output_root_not_pristine")
    api_key = load_host_platform_api_key(PHASE4_HOST_AUTH)
    host_credential_bytes = api_key.encode("utf-8")
    parent_sock: socket.socket | None = None
    child_sock: socket.socket | None = None
    pinned_fds: dict[str, int] = {}
    try:
        parent_sock, child_sock = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
        parent_sock.settimeout(PHASE4_UPSTREAM_TIMEOUT_SECONDS)
        pinned_fds, pinned_bytes = _open_pinned_fds(repo_root, packet)
        argv = _live_bwrap_argv(packet, repo_root=repo_root)
        launch_binding = _phase4_launch_binding(packet)
    except BaseException:
        if parent_sock is not None:
            parent_sock.close()
        if child_sock is not None:
            child_sock.close()
        _close_fds(pinned_fds)
        raise
    execution_context = _LiveExecutionContext.create()
    attempt_record_prepared_ns = execution_context.mark("attempt_record_prepared_ns")
    attempt = consume_attempt_record(
        attempt_path,
        packet_bytes=packet_bytes,
        raw_authorization=raw_authorization,
        launch_binding=launch_binding,
        consumed_at=datetime.now(timezone.utc).isoformat(),
        supervisor_pid=os.getpid(),
        execution_nonce=execution_context.execution_nonce,
        supervisor_identity=execution_context.supervisor_identity,
        attempt_record_prepared_ns=attempt_record_prepared_ns,
    )
    execution_context.mark("attempt_committed_ns")
    attempt_bytes = attempt_path.read_bytes()
    try:
        capture_root.mkdir(mode=0o700)
        current_core_root.mkdir(mode=0o700)
    except BaseException:
        api_key = ""
        parent_sock.close()
        child_sock.close()
        _close_fds(pinned_fds)
        raise

    provider_stream = bytearray()
    proxy_result: dict[str, Any] = {}
    pipe_result: dict[str, Any] = {}
    process: subprocess.Popen[bytes] | None = None
    started = time.monotonic()
    capture_started_at = datetime.now(timezone.utc)
    try:
        execution_context.mark("worker_spawn_requested_ns")
        process = subprocess.Popen(
            argv,
            cwd=repo_root,
            stdin=child_sock,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=False,
            start_new_session=True,
            env={},
            pass_fds=tuple(sorted(pinned_fds.values())),
        )
        execution_context.worker_identity = observe_process_identity(
            process.pid,
            boot_id_sha256=execution_context.boot_id_sha256,
            process=process,
            monotonic_ns=execution_context.advance,
        )
        child_sock.close()

        def run_proxy() -> None:
            try:
                prompt_text = pinned_bytes["prompt"].decode("utf-8")
                instructions_text = pinned_bytes["instructions"].decode("utf-8").strip()
                output_schema = _strict_json_object(
                    pinned_bytes["schema"].decode("utf-8"),
                    "phase_04_pinned_output_schema",
                )
                audit, _ = forward_one_shot_provider_request(
                    parent_sock,
                    prompt_text=prompt_text,
                    instructions_text=instructions_text,
                    output_schema=output_schema,
                    api_key=api_key,
                    provider_stream_sink=provider_stream,
                )
                proxy_result["audit"] = audit
            except BaseException as exc:
                proxy_result["error"] = exc

        proxy_thread = threading.Thread(target=run_proxy, name="phase4-one-shot-proxy", daemon=True)
        stdout_thread = threading.Thread(
            target=_bounded_pipe_reader,
            args=(process.stdout, PHASE4_MAX_JSONL_BYTES, pipe_result, "stdout"),
            daemon=True,
        )
        stderr_thread = threading.Thread(
            target=_bounded_pipe_reader,
            args=(process.stderr, PHASE4_MAX_STDERR_BYTES, pipe_result, "stderr"),
            daemon=True,
        )
        proxy_thread.start()
        stdout_thread.start()
        stderr_thread.start()
        while process.poll() is None:
            if any(
                key in proxy_result or key in pipe_result
                for key in ("error", "stdout_error", "stderr_error")
            ):
                _terminate_process_group(process)
                break
            if time.monotonic() - started >= PHASE4_WALL_TIMEOUT_SECONDS:
                proxy_result["error"] = ContractValidationError("phase_04_live_process_timeout")
                _terminate_process_group(process)
                break
            time.sleep(0.02)
        proxy_thread.join(
            timeout=max(1.0, PHASE4_WALL_TIMEOUT_SECONDS - (time.monotonic() - started))
        )
        stdout_thread.join(timeout=5)
        stderr_thread.join(timeout=5)
        if any(thread.is_alive() for thread in (proxy_thread, stdout_thread, stderr_thread)):
            _terminate_process_group(process)
            raise ContractValidationError("phase_04_live_capture_thread_did_not_finish")
    except BaseException as exc:
        proxy_result["execution_error"] = exc
    finally:
        api_key = ""
        parent_sock.close()
        child_sock.close()
        if process is not None and process.poll() is None:
            _terminate_process_group(process)
        _close_fds(pinned_fds)

    stdout = pipe_result.get("stdout", b"")
    stderr = pipe_result.get("stderr", b"")
    if execution_context.worker_identity is None:
        raise ContractValidationError("phase_04_live_worker_identity_not_observed")
    execution_context.mark("worker_capture_completed_ns")
    persistable_values = (bytes(provider_stream), stdout, stderr)
    if any(host_credential_bytes in value for value in persistable_values):
        raise ContractValidationError("phase_04_live_capture_contains_host_credential")
    host_credential_text = host_credential_bytes.decode("utf-8")
    _exclusive_write_bytes(capture_root / "provider_stream.raw", bytes(provider_stream))
    _exclusive_write_bytes(capture_root / "codex_stdout.jsonl", stdout)
    _exclusive_write_bytes(capture_root / "codex_stderr.raw", stderr)
    if "audit" in proxy_result:
        _exclusive_write_bytes(
            capture_root / "proxy_audit.json",
            canonical_json_bytes(proxy_result["audit"]),
        )
    capture_ended_at = datetime.now(timezone.utc)
    capture_wall_time_seconds = round(time.monotonic() - started, 6)
    capture_manifest = {
        "schema_version": PHASE4_CAPTURE_MANIFEST_SCHEMA,
        "packet_sha256": packet_sha256,
        "authorization_sha256": authorization_sha256,
        "attempt_sha256": sha256_bytes(attempt_bytes),
        "execution_binding": _capture_execution_binding(execution_context),
        "process_returncode": process.returncode if process is not None else None,
        "started_at": capture_started_at.isoformat(),
        "ended_at": capture_ended_at.isoformat(),
        "wall_time_seconds": capture_wall_time_seconds,
        "provider_stream_sha256": sha256_bytes(bytes(provider_stream)),
        "provider_stream_bytes": len(provider_stream),
        "stdout_sha256": sha256_bytes(stdout),
        "stdout_bytes": len(stdout),
        "stderr_sha256": sha256_bytes(stderr),
        "stderr_bytes": len(stderr),
        "proxy_error": (
            phase4_public_error_code(proxy_result["error"])
            if "error" in proxy_result
            else None
        ),
        "execution_error": (
            phase4_public_error_code(proxy_result["execution_error"])
            if "execution_error" in proxy_result
            else None
        ),
        "stdout_error": (
            phase4_public_error_code(pipe_result["stdout_error"])
            if "stdout_error" in pipe_result
            else None
        ),
        "stderr_error": (
            phase4_public_error_code(pipe_result["stderr_error"])
            if "stderr_error" in pipe_result
            else None
        ),
        "host_credential_absent_from_capture": True,
        "attempt_consumed": attempt["state"],
        "retry_count": 0,
        "provider_contact_state": (
            "response_received"
            if "audit" in proxy_result
            else (
                "not_contacted_spawn_failed"
                if process is None
                else "request_attempted_outcome_unknown"
            )
        ),
    }
    _exclusive_write_bytes(
        capture_root / "capture_manifest.json",
        canonical_json_bytes(capture_manifest),
    )
    execution_context.bind_evidence(
        "capture_manifest",
        canonical_json_bytes(capture_manifest),
    )
    if "error" in proxy_result:
        raise ContractValidationError("phase_04_live_proxy_failed")
    if "execution_error" in proxy_result:
        raise ContractValidationError("phase_04_live_execution_failed")
    if "stdout_error" in pipe_result or "stderr_error" in pipe_result:
        raise ContractValidationError("phase_04_live_process_output_limit_failed")
    if process is None or process.returncode != 0:
        raise ContractValidationError(
            f"phase_04_live_codex_process_failed:{process.returncode if process else 'not_spawned'}"
        )
    event_audit = parse_codex_jsonl(stdout, max_bytes=PHASE4_MAX_JSONL_BYTES)
    try:
        provider_stream_audit = parse_provider_sse(
            bytes(provider_stream),
            profile=PHASE4_PROVIDER_SSE_LIVE_PROFILE,
            trusted_sanitized_request=proxy_result["audit"]["sanitized_request"],
            trusted_final_message=event_audit["final_message"],
        )
    except ContractValidationError as exc:
        if str(exc) == "phase_04_provider_sse_cross_channel_message_mismatch":
            raise ContractValidationError("phase_04_live_provider_jsonl_payload_mismatch") from exc
        raise
    raw_response = event_audit["final_message"].encode("utf-8")
    parse_captured_repair_response(raw_response, max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES)
    _exclusive_write_bytes(capture_root / "event_audit.json", canonical_json_bytes(event_audit))
    transport = _live_transport_from_capture(
        packet_sha256=packet_sha256,
        authorization_sha256=authorization_sha256,
        attempt_bytes=attempt_bytes,
        raw_response=raw_response,
        provider_stream=bytes(provider_stream),
        process_jsonl=stdout,
        process_stderr=stderr,
        sanitized_request_sha256=packet["artifacts"]["sanitized_provider_request_body_sha256"],
        event_audit=event_audit,
        proxy_audit=proxy_result["audit"],
        capture_manifest=capture_manifest,
        argv_sha256=packet["codex"]["full_bwrap_argv_sha256"],
        execution_binding=capture_manifest["execution_binding"],
    )
    report = execute_captured_phase4_run(
        load_run_spec(repo_root / PHASE4_CANONICAL_SPEC),
        raw_response=raw_response,
        transport_evidence=transport,
        repo_root=repo_root,
        run_root_path=current_core_root,
        invocation=packet["codex"]["supervisor_argv"],
        total_capture_started_at=capture_manifest["started_at"],
        total_capture_ended_at=capture_manifest["ended_at"],
        total_capture_wall_time_seconds=capture_manifest["wall_time_seconds"],
        execution_context=execution_context,
    )
    if not report.get("accepted"):
        raise ContractValidationError("phase_04_live_g2_validation_failed")
    _publish_phase4_result(repo_root, execution_context=execution_context)
    return report


def _read_until(sock: socket.socket, delimiter: bytes, limit: int) -> bytes:
    content = bytearray()
    while delimiter not in content:
        chunk = sock.recv(min(16_384, limit - len(content)))
        if not chunk:
            raise ContractValidationError("phase_04_proxy_stream_closed_early")
        content.extend(chunk)
        if len(content) >= limit and delimiter not in content:
            raise ContractValidationError("phase_04_proxy_header_too_large")
    return bytes(content)


def _read_exact(sock: socket.socket, length: int, *, error: str) -> bytes:
    content = bytearray()
    while len(content) < length:
        try:
            chunk = sock.recv(length - len(content))
        except BaseException:
            raise ContractValidationError(error) from None
        if not chunk:
            raise ContractValidationError(error)
        content.extend(chunk)
    return bytes(content)


def _peek_immediately_buffered_byte(sock: socket.socket) -> bytes:
    try:
        original_timeout = sock.gettimeout()
    except BaseException:
        raise ContractValidationError(
            "phase_04_proxy_request_envelope_surplus_probe_mode_failed"
        ) from None

    mode_setup_failed = False
    probe_failed = False
    restore_failed = False
    surplus = b""
    try:
        try:
            # A positive Python socket timeout performs a poll before recv(), even
            # with MSG_DONTWAIT. Temporarily use true nonblocking mode so this
            # checks only bytes already queued on the internal bridge.
            sock.setblocking(False)
        except BaseException:
            mode_setup_failed = True
        if not mode_setup_failed:
            while True:
                try:
                    surplus = sock.recv(1, socket.MSG_PEEK | socket.MSG_DONTWAIT)
                    break
                except InterruptedError:
                    continue
                except BlockingIOError:
                    surplus = b""
                    break
                except BaseException:
                    probe_failed = True
                    break
    finally:
        try:
            sock.settimeout(original_timeout)
        except BaseException:
            restore_failed = True

    if restore_failed:
        raise ContractValidationError(
            "phase_04_proxy_request_envelope_surplus_probe_restore_failed"
        )
    if mode_setup_failed:
        raise ContractValidationError(
            "phase_04_proxy_request_envelope_surplus_probe_mode_failed"
        )
    if probe_failed:
        raise ContractValidationError(
            "phase_04_proxy_request_envelope_surplus_probe_failed"
        )
    return surplus


def _parse_http_request_bytes(raw_request: bytes, *, max_bytes: int) -> tuple[str, dict[str, str], bytes]:
    if not isinstance(raw_request, bytes) or not raw_request or len(raw_request) > max_bytes:
        raise ContractValidationError("phase_04_proxy_request_envelope_length_invalid")
    if b"\r\n\r\n" not in raw_request:
        raise ContractValidationError("phase_04_proxy_header_incomplete")
    initial = raw_request
    header_bytes, body_prefix = initial.split(b"\r\n\r\n", 1)
    if len(header_bytes) + 4 > 32_768 or b"\x00" in header_bytes:
        raise ContractValidationError("phase_04_proxy_header_too_large")
    if any(
        byte < 32 and byte not in {10, 13} or byte > 126
        for byte in header_bytes
    ):
        raise ContractValidationError("phase_04_proxy_headers_not_visible_ascii")
    for index, byte in enumerate(header_bytes):
        if byte == 10 and (index == 0 or header_bytes[index - 1] != 13):
            raise ContractValidationError("phase_04_proxy_malformed_header_line_end")
        if byte == 13 and (index + 1 >= len(header_bytes) or header_bytes[index + 1] != 10):
            raise ContractValidationError("phase_04_proxy_malformed_header_line_end")
    try:
        header_text = header_bytes.decode("ascii")
    except UnicodeDecodeError as exc:
        raise ContractValidationError("phase_04_proxy_headers_not_ascii") from exc
    lines = header_text.split("\r\n")
    if not lines or lines[0] != "POST /v1/responses HTTP/1.1":
        raise ContractValidationError("phase_04_proxy_unexpected_request_target")
    method, path, version = "POST", "/v1/responses", "HTTP/1.1"
    if len(lines) < 2 or len(lines) - 1 > 64:
        raise ContractValidationError("phase_04_proxy_header_count_out_of_bounds")
    headers: dict[str, str] = {}
    for line in lines[1:]:
        if ":" not in line:
            raise ContractValidationError("phase_04_proxy_malformed_header")
        name, value = line.split(":", 1)
        if re.fullmatch(r"[!#$%&'*+\-.^_`|~0-9A-Za-z]+", name) is None:
            raise ContractValidationError("phase_04_proxy_malformed_header_name")
        normalized = name.casefold()
        if not normalized or normalized in headers:
            raise ContractValidationError("phase_04_proxy_duplicate_or_empty_header")
        if value.startswith(" "):
            value = value[1:]
        if not value or value.startswith((" ", "\t")) or any(
            ord(character) < 32 or ord(character) > 126 for character in value
        ):
            raise ContractValidationError("phase_04_proxy_malformed_header_value")
        headers[normalized] = value
    if headers.get("content-encoding", "identity").casefold() not in {"", "identity"}:
        raise ContractValidationError("phase_04_proxy_request_compression_forbidden")
    if "transfer-encoding" in headers:
        raise ContractValidationError("phase_04_proxy_transfer_encoding_forbidden")
    raw_content_length = headers.get("content-length")
    if not isinstance(raw_content_length, str) or re.fullmatch(r"[1-9][0-9]*", raw_content_length) is None:
        raise ContractValidationError("phase_04_proxy_requires_canonical_content_length")
    try:
        content_length = int(raw_content_length)
    except ValueError as exc:
        raise ContractValidationError("phase_04_proxy_requires_content_length") from exc
    if content_length < 1 or content_length > max_bytes:
        raise ContractValidationError("phase_04_proxy_content_length_out_of_bounds")
    if len(body_prefix) > content_length:
        raise ContractValidationError("phase_04_proxy_trailing_request_bytes_forbidden")
    if len(body_prefix) < content_length:
        raise ContractValidationError("phase_04_proxy_body_closed_early")
    if len(body_prefix) > content_length:
        raise ContractValidationError("phase_04_proxy_trailing_request_bytes_forbidden")
    return path, headers, body_prefix


def _parse_http_request(sock: socket.socket, *, max_bytes: int) -> tuple[str, dict[str, str], bytes]:
    envelope_header = _read_exact(
        sock,
        len(PHASE4_REQUEST_ENVELOPE_MAGIC) + 4,
        error="phase_04_proxy_request_envelope_incomplete",
    )
    if envelope_header[: len(PHASE4_REQUEST_ENVELOPE_MAGIC)] != PHASE4_REQUEST_ENVELOPE_MAGIC:
        raise ContractValidationError("phase_04_proxy_request_envelope_magic_invalid")
    request_length = int.from_bytes(envelope_header[-4:], "big")
    if request_length < 1 or request_length > max_bytes:
        raise ContractValidationError("phase_04_proxy_request_envelope_length_invalid")
    raw_request = _read_exact(
        sock,
        request_length,
        error="phase_04_proxy_request_envelope_body_incomplete",
    )
    surplus = _peek_immediately_buffered_byte(sock)
    if surplus:
        raise ContractValidationError(
            "phase_04_proxy_request_envelope_surplus_forbidden"
        )
    return _parse_http_request_bytes(raw_request, max_bytes=max_bytes)


def _request_envelope(raw_request: bytes) -> bytes:
    if not isinstance(raw_request, bytes) or not raw_request or len(raw_request) > PHASE4_MAX_REQUEST_BYTES:
        raise ContractValidationError("phase_04_proxy_request_envelope_length_invalid")
    return PHASE4_REQUEST_ENVELOPE_MAGIC + len(raw_request).to_bytes(4, "big") + raw_request


def _response_envelope(raw_response: bytes) -> bytes:
    if not isinstance(raw_response, bytes) or not raw_response or len(raw_response) > PHASE4_MAX_RELAY_BYTES:
        raise ContractValidationError("phase_04_proxy_response_envelope_length_invalid")
    return PHASE4_RESPONSE_ENVELOPE_MAGIC + len(raw_response).to_bytes(4, "big") + raw_response


def phase4_public_error_code(error: BaseException) -> str:
    if isinstance(error, ContractValidationError):
        prefix = str(error).split(":", 1)[0]
        if re.fullmatch(r"phase_04_[a-z0-9_]+", prefix):
            return prefix
        return "phase_04_contract_validation_error"
    if isinstance(error, OSError):
        return "phase_04_os_error"
    if isinstance(error, subprocess.TimeoutExpired):
        return "phase_04_subprocess_timeout"
    return "phase_04_unexpected_error"


def validate_loopback_request_headers(headers: Mapping[str, str]) -> dict[str, str]:
    normalized = _strict_object(dict(headers), "phase_04_loopback_headers")
    required = {
        "accept",
        "authorization",
        "content-length",
        "content-type",
        "host",
        "originator",
        "session-id",
        "thread-id",
        "user-agent",
        "x-client-request-id",
        "x-codex-turn-metadata",
        "x-codex-window-id",
        "x-openai-internal-codex-responses-lite",
    }
    if set(normalized) != required:
        raise ContractValidationError("phase_04_loopback_header_fields_mismatch")
    exact = {
        "accept": "text/event-stream",
        "authorization": f"Bearer {PHASE4_DUMMY_BEARER_TOKEN}",
        "content-type": "application/json",
        "host": f"127.0.0.1:{PHASE4_LOOPBACK_PORT}",
        "originator": "codex_exec",
        "x-openai-internal-codex-responses-lite": "true",
    }
    for name, expected in exact.items():
        if normalized.get(name) != expected:
            raise ContractValidationError(f"phase_04_loopback_header_mismatch:{name}")
    if not normalized["user-agent"].startswith("codex_exec/0.144.1 "):
        raise ContractValidationError("phase_04_loopback_user_agent_mismatch")
    identifier_pattern = re.compile(r"[0-9a-f-]{16,80}")
    for name in ("session-id", "thread-id", "x-client-request-id"):
        if identifier_pattern.fullmatch(normalized[name]) is None:
            raise ContractValidationError(f"phase_04_loopback_identifier_invalid:{name}")
    if normalized["session-id"] != normalized["thread-id"]:
        raise ContractValidationError("phase_04_loopback_session_thread_mismatch")
    if not normalized["x-codex-window-id"].startswith(normalized["thread-id"] + ":"):
        raise ContractValidationError("phase_04_loopback_window_id_mismatch")
    try:
        metadata = _strict_object(
            _strict_json_object(
                normalized["x-codex-turn-metadata"],
                "phase_04_turn_metadata",
            ),
            "phase_04_loopback_turn_metadata",
        )
    except json.JSONDecodeError as exc:
        raise ContractValidationError("phase_04_loopback_turn_metadata_invalid_json") from exc
    expected_metadata_fields = {
        "installation_id",
        "session_id",
        "thread_id",
        "turn_id",
        "window_id",
        "request_kind",
        "thread_source",
        "sandbox",
        "turn_started_at_unix_ms",
    }
    if set(metadata) != expected_metadata_fields:
        raise ContractValidationError("phase_04_loopback_turn_metadata_fields_mismatch")
    if (
        metadata["session_id"] != normalized["session-id"]
        or metadata["thread_id"] != normalized["thread-id"]
        or metadata["window_id"] != normalized["x-codex-window-id"]
        or metadata["request_kind"] != "turn"
        or metadata["thread_source"] != "user"
        or metadata["sandbox"] != "seccomp"
        or not isinstance(metadata["turn_started_at_unix_ms"], int)
        or isinstance(metadata["turn_started_at_unix_ms"], bool)
    ):
        raise ContractValidationError("phase_04_loopback_turn_metadata_mismatch")
    try:
        content_length = int(normalized["content-length"])
    except ValueError as exc:
        raise ContractValidationError("phase_04_loopback_content_length_invalid") from exc
    if content_length < 1 or content_length > PHASE4_MAX_REQUEST_BYTES:
        raise ContractValidationError("phase_04_loopback_content_length_out_of_bounds")
    return normalized


def load_host_platform_api_key(auth_path: Path) -> str:
    if not auth_path.is_absolute() or auth_path.is_symlink() or not auth_path.is_file():
        raise ContractValidationError("phase_04_host_auth_path_must_be_real_regular_file")
    try:
        value = _strict_json_object(
            auth_path.read_text(encoding="utf-8"), "phase_04_host_auth"
        )
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("phase_04_host_auth_file_invalid") from exc
    if set(value) != {"OPENAI_API_KEY"}:
        raise ContractValidationError("phase_04_host_auth_fields_mismatch")
    api_key = value["OPENAI_API_KEY"]
    if (
        not isinstance(api_key, str)
        or not api_key
        or len(api_key) > 4096
        or api_key.strip() != api_key
        or any(character.isspace() for character in api_key)
    ):
        raise ContractValidationError("phase_04_host_api_key_invalid")
    return api_key


def forward_one_shot_provider_request(
    bridge_sock: socket.socket,
    *,
    prompt_text: str,
    instructions_text: str,
    output_schema: Mapping[str, Any],
    api_key: str,
    connection: Any | None = None,
    upstream_host: str = PHASE4_UPSTREAM_HOST,
    upstream_port: int = PHASE4_UPSTREAM_PORT,
    upstream_path: str = PHASE4_UPSTREAM_PATH,
    provider_stream_sink: bytearray | None = None,
) -> tuple[dict[str, Any], bytes]:
    if (
        not isinstance(api_key, str)
        or not api_key
        or api_key.strip() != api_key
        or any(character.isspace() for character in api_key)
    ):
        raise ContractValidationError("phase_04_proxy_api_key_invalid")
    if upstream_host != PHASE4_UPSTREAM_HOST or upstream_port != PHASE4_UPSTREAM_PORT:
        raise ContractValidationError("phase_04_proxy_upstream_endpoint_mismatch")
    if upstream_path != PHASE4_UPSTREAM_PATH:
        raise ContractValidationError("phase_04_proxy_upstream_path_mismatch")

    path, headers, body = _parse_http_request(
        bridge_sock,
        max_bytes=PHASE4_MAX_REQUEST_BYTES,
    )
    if path != PHASE4_UPSTREAM_PATH:
        raise ContractValidationError("phase_04_proxy_loopback_path_mismatch")
    validated_headers = validate_loopback_request_headers(headers)
    if int(validated_headers["content-length"]) != len(body):
        raise ContractValidationError("phase_04_proxy_content_length_mismatch")
    request, _ = validate_empty_tool_request(
        body,
        expected_model=PHASE4_MODEL,
        max_body_bytes=PHASE4_MAX_REQUEST_BYTES,
        max_output_tokens=PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
        forbidden_fragments=(
            "/home/chakwong/python/DynareMCP",
            "The controller will persist the target observation, apply one hash-bound repair",
            "action-0001",
            "action-0002",
            "action-0003",
            "repaired-mechanism-present-once",
        ),
    )
    sanitized_request, sanitized_body = build_sanitized_provider_request(
        request,
        prompt_text=prompt_text,
        instructions_text=instructions_text,
        output_schema=output_schema,
        expected_model=PHASE4_MODEL,
        max_output_tokens=PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
    )
    created_connection = connection is None
    if connection is None:
        connection = http.client.HTTPSConnection(
            upstream_host,
            upstream_port,
            timeout=PHASE4_UPSTREAM_TIMEOUT_SECONDS,
            context=ssl.create_default_context(),
        )
    upstream_headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "text/event-stream",
        "Accept-Encoding": "identity",
        "User-Agent": PHASE4_PROXY_USER_AGENT,
        "Connection": "close",
    }
    response_body = provider_stream_sink if provider_stream_sink is not None else bytearray()
    credential_bytes = api_key.encode("utf-8")
    quarantined_body = bytearray()
    connection_closed = False
    try:
        try:
            connection.request(
                "POST",
                upstream_path,
                body=sanitized_body,
                headers=upstream_headers,
            )
        except BaseException:
            raise ContractValidationError("phase_04_proxy_upstream_request_failed") from None
        try:
            response = connection.getresponse()
            status = response.status
            reason = response.reason
            header_items = list(response.getheaders())
        except BaseException:
            raise ContractValidationError("phase_04_proxy_upstream_metadata_unreadable") from None
        if not isinstance(status, int) or isinstance(status, bool) or not 100 <= status <= 599:
            raise ContractValidationError("phase_04_proxy_upstream_status_invalid")
        if not isinstance(reason, str):
            raise ContractValidationError("phase_04_proxy_upstream_reason_invalid")
        try:
            reason_bytes = reason.encode("utf-8")
        except UnicodeEncodeError:
            raise ContractValidationError("phase_04_proxy_upstream_reason_invalid") from None
        if len(reason_bytes) > PHASE4_MAX_UPSTREAM_REASON_BYTES:
            raise ContractValidationError("phase_04_proxy_upstream_reason_too_large")
        if len(header_items) > PHASE4_MAX_UPSTREAM_HEADER_COUNT:
            raise ContractValidationError("phase_04_proxy_upstream_headers_too_many")
        normalized_headers: dict[str, str] = {}
        header_bytes = 0
        for item in header_items:
            if (
                not isinstance(item, tuple)
                or len(item) != 2
                or not isinstance(item[0], str)
                or not isinstance(item[1], str)
            ):
                raise ContractValidationError("phase_04_proxy_upstream_header_invalid")
            name, value = item
            normalized_name = name.casefold()
            if not normalized_name or normalized_name in normalized_headers:
                raise ContractValidationError("phase_04_proxy_upstream_header_duplicate")
            try:
                encoded_name = name.encode("ascii")
                encoded_value = value.encode("utf-8")
            except (UnicodeEncodeError, AttributeError):
                raise ContractValidationError("phase_04_proxy_upstream_header_invalid") from None
            if re.fullmatch(rb"[!#$%&'*+\-.^_`|~0-9A-Za-z]+", encoded_name) is None or any(
                byte < 32 or byte > 126 for byte in encoded_value
            ):
                raise ContractValidationError("phase_04_proxy_upstream_header_invalid")
            header_bytes += len(encoded_name) + len(encoded_value) + 4
            if header_bytes > PHASE4_MAX_UPSTREAM_HEADER_BYTES:
                raise ContractValidationError("phase_04_proxy_upstream_headers_too_large")
            if credential_bytes in encoded_name or credential_bytes in encoded_value:
                raise ContractValidationError(
                    "phase_04_proxy_provider_metadata_contains_host_credential"
                )
            normalized_headers[normalized_name] = value
        if any(byte < 32 or byte > 126 for byte in reason_bytes):
            raise ContractValidationError("phase_04_proxy_upstream_reason_invalid")
        if credential_bytes in reason_bytes:
            raise ContractValidationError(
                "phase_04_proxy_provider_metadata_contains_host_credential"
            )
        if status != 200:
            raise ContractValidationError("phase_04_proxy_upstream_status_not_success")
        content_type = normalized_headers.get("content-type", "")
        content_encoding = normalized_headers.get("content-encoding", "identity")
        transfer_encoding = normalized_headers.get("transfer-encoding")
        raw_content_length = normalized_headers.get("content-length")
        if content_encoding.casefold() not in {"", "identity"}:
            raise ContractValidationError("phase_04_proxy_upstream_compression_forbidden")
        if content_type.casefold() != "text/event-stream":
            raise ContractValidationError("phase_04_proxy_upstream_success_not_event_stream")
        if transfer_encoding is not None:
            if transfer_encoding.casefold() != "chunked":
                raise ContractValidationError(
                    "phase_04_proxy_upstream_transfer_encoding_invalid"
                )
            if raw_content_length is not None:
                raise ContractValidationError(
                    "phase_04_proxy_upstream_framing_ambiguous"
                )
        declared_content_length: int | None = None
        if raw_content_length is not None:
            if re.fullmatch(r"[1-9][0-9]*", raw_content_length) is None:
                raise ContractValidationError(
                    "phase_04_proxy_upstream_content_length_invalid"
                )
            declared_content_length = int(raw_content_length)
            if declared_content_length > PHASE4_MAX_PROVIDER_STREAM_BYTES:
                raise ContractValidationError(
                    "phase_04_proxy_upstream_content_length_out_of_bounds"
                )
        while True:
            try:
                chunk = response.read(16_384)
            except BaseException:
                raise ContractValidationError("phase_04_proxy_upstream_body_unreadable") from None
            if not chunk:
                break
            if not isinstance(chunk, bytes):
                raise ContractValidationError("phase_04_proxy_upstream_chunk_not_bytes")
            remaining = PHASE4_MAX_PROVIDER_STREAM_BYTES - len(quarantined_body)
            if len(chunk) > remaining:
                raise ContractValidationError("phase_04_proxy_upstream_stream_too_large")
            quarantined_body.extend(chunk)
        if (
            declared_content_length is not None
            and len(quarantined_body) != declared_content_length
        ):
            raise ContractValidationError(
                "phase_04_proxy_upstream_body_length_mismatch"
            )
        if credential_bytes in quarantined_body:
            raise ContractValidationError(
                "phase_04_proxy_provider_stream_contains_host_credential"
            )
        try:
            connection.close()
            connection_closed = True
        except BaseException:
            raise ContractValidationError("phase_04_proxy_upstream_close_failed") from None
        response_head = (
            "HTTP/1.1 200 OK\r\n"
            "content-type: text/event-stream\r\n"
            f"content-length: {len(quarantined_body)}\r\n"
            "cache-control: no-cache\r\n"
            "connection: close\r\n\r\n"
        ).encode("ascii")
        try:
            bridge_sock.sendall(_response_envelope(response_head + quarantined_body))
            response_body.extend(quarantined_body)
        except BaseException:
            raise ContractValidationError("phase_04_proxy_response_release_failed") from None
    finally:
        if not connection_closed:
            try:
                connection.close()
            except BaseException:
                pass
    audit = {
        "schema_version": "ai_junior_pi_phase_04_one_shot_proxy_audit.v1",
        "status": "PASS",
        "upstream_host": upstream_host,
        "upstream_port": upstream_port,
        "upstream_path": upstream_path,
        "upstream_request_count": 1,
        "response_count": 1,
        "created_https_connection": created_connection,
        "credential_source": "host_owned_platform_api_key_not_child_visible",
        "credential_forwarded_to_child": False,
        "loopback_request_sha256": sha256_bytes(body),
        "sanitized_request_sha256": sha256_bytes(sanitized_body),
        "sanitized_request": sanitized_request,
        "forwarded_header_names": sorted(upstream_headers),
        "forwarded_cli_header_names": [],
        "upstream_status": 200,
        "upstream_content_type": "text/event-stream",
        "provider_stream_bytes": len(response_body),
        "provider_stream_sha256": sha256_bytes(bytes(response_body)),
        "host_credential_absent_from_persistable_capture": True,
        "retry_count": 0,
    }
    return audit, bytes(response_body)


def _sse_event(event: Mapping[str, Any]) -> bytes:
    event_type = event["type"]
    return f"event: {event_type}\ndata: {json.dumps(event, separators=(',', ':'))}\n\n".encode()


def _synthetic_response_object(response_id: str, final_message: str, message_id: str) -> dict[str, Any]:
    return {
        "id": response_id,
        "object": "response",
        "status": "completed",
        "error": None,
        "incomplete_details": None,
        "output": [
            {
                "id": message_id,
                "type": "message",
                "status": "completed",
                "role": "assistant",
                "content": [
                    {
                        "type": "output_text",
                        "text": final_message,
                        "annotations": [],
                        "logprobs": [],
                    }
                ],
            }
        ],
    }


def synthetic_responses_sse(final_message: str) -> bytes:
    response_id = "resp_phase4_model_free_preflight"
    message_id = "msg_phase4_model_free_preflight"
    message = _synthetic_response_object(response_id, final_message, message_id)["output"][0]
    added_message = {
        "id": message_id,
        "type": "message",
        "status": "in_progress",
        "role": "assistant",
        "content": [],
    }
    empty_part = {"type": "output_text", "text": "", "annotations": [], "logprobs": []}
    done_part = {
        "type": "output_text",
        "text": final_message,
        "annotations": [],
        "logprobs": [],
    }
    events = (
        {
            "type": "response.created",
            "sequence_number": 0,
            "response": {
                "id": response_id,
                "object": "response",
                "status": "in_progress",
                "error": None,
                "incomplete_details": None,
                "output": [],
            },
        },
        {
            "type": "response.output_item.added",
            "output_index": 0,
            "item": added_message,
            "sequence_number": 1,
        },
        {
            "type": "response.content_part.added",
            "item_id": message_id,
            "output_index": 0,
            "content_index": 0,
            "part": empty_part,
            "sequence_number": 2,
        },
        {
            "type": "response.output_text.delta",
            "item_id": message_id,
            "output_index": 0,
            "content_index": 0,
            "delta": final_message,
            "logprobs": [],
            "sequence_number": 3,
        },
        {
            "type": "response.output_text.done",
            "item_id": message_id,
            "output_index": 0,
            "content_index": 0,
            "text": final_message,
            "logprobs": [],
            "sequence_number": 4,
        },
        {
            "type": "response.content_part.done",
            "item_id": message_id,
            "output_index": 0,
            "content_index": 0,
            "part": done_part,
            "sequence_number": 5,
        },
        {
            "type": "response.output_item.done",
            "output_index": 0,
            "item": message,
            "sequence_number": 6,
        },
        {
            "type": "response.completed",
            "response": _synthetic_response_object(response_id, final_message, message_id),
            "sequence_number": 7,
        },
    )
    return b"".join(_sse_event(event) for event in events)


def _provider_bounded_int(value: Any, label: str, *, maximum: int = 1_000_000) -> int:
    if (
        isinstance(value, bool)
        or not isinstance(value, int)
        or value < 0
        or value > maximum
    ):
        raise ContractValidationError(f"phase_04_provider_sse_{label}_invalid")
    return value


def _provider_bounded_string(
    value: Any,
    label: str,
    *,
    max_bytes: int,
    nonempty: bool = False,
) -> str:
    if not isinstance(value, str) or (nonempty and not value):
        raise ContractValidationError(f"phase_04_provider_sse_{label}_invalid")
    try:
        encoded = value.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ContractValidationError(f"phase_04_provider_sse_{label}_invalid") from exc
    if len(encoded) > max_bytes:
        raise ContractValidationError(f"phase_04_provider_sse_{label}_invalid")
    return value


def _provider_nonempty_id(value: Any, label: str) -> str:
    return _provider_bounded_string(value, label, max_bytes=512, nonempty=True)


def _provider_output_text_part(item: Any, *, label: str) -> dict[str, Any]:
    part = _exact_fields(item, {"type", "text", "annotations", "logprobs"}, label)
    if part["type"] != "output_text" or part["annotations"] != [] or part["logprobs"] != []:
        raise ContractValidationError("phase_04_provider_sse_output_text_part_invalid")
    _provider_bounded_string(
        part["text"],
        "output_text",
        max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES,
    )
    return part


def _provider_reasoning_item(item: Any, *, label: str) -> dict[str, Any]:
    reasoning = _exact_fields(
        item,
        {"id", "type", "summary", "content", "encrypted_content"},
        label,
    )
    _provider_nonempty_id(reasoning["id"], "reasoning_id")
    if reasoning["type"] != "reasoning":
        raise ContractValidationError("phase_04_provider_sse_reasoning_type_invalid")
    if not isinstance(reasoning["summary"], list) or not isinstance(reasoning["content"], list):
        raise ContractValidationError("phase_04_provider_sse_reasoning_shape_mismatch")
    encrypted = reasoning["encrypted_content"]
    if encrypted is not None:
        _provider_bounded_string(encrypted, "encrypted_content", max_bytes=65_536)
    return reasoning


def _provider_message_item(
    item: Any,
    *,
    label: str,
    profile: str,
    expected_status: str,
) -> dict[str, Any]:
    expected_fields = {"id", "type", "role", "status", "content"}
    if profile == PHASE4_PROVIDER_SSE_LIVE_PROFILE:
        expected_fields.add("phase")
    message = _exact_fields(item, expected_fields, label)
    _provider_nonempty_id(message["id"], "message_id")
    if (
        message["type"] != "message"
        or message["role"] != "assistant"
        or message["status"] != expected_status
        or (
            profile == PHASE4_PROVIDER_SSE_LIVE_PROFILE
            and message["phase"] != "final_answer"
        )
    ):
        raise ContractValidationError("phase_04_provider_sse_message_projection_invalid")
    content = message["content"]
    if expected_status == "in_progress":
        if content != []:
            raise ContractValidationError("phase_04_provider_sse_added_message_not_empty")
    elif not isinstance(content, list) or len(content) != 1:
        raise ContractValidationError("phase_04_provider_sse_message_content_shape_mismatch")
    else:
        _provider_output_text_part(content[0], label=f"{label}_content")
    return message


_PROVIDER_LIVE_RESPONSE_FIELDS = {
    "background",
    "completed_at",
    "created_at",
    "error",
    "frequency_penalty",
    "id",
    "incomplete_details",
    "instructions",
    "max_output_tokens",
    "max_tool_calls",
    "metadata",
    "model",
    "moderation",
    "object",
    "output",
    "parallel_tool_calls",
    "presence_penalty",
    "previous_response_id",
    "prompt_cache_key",
    "prompt_cache_retention",
    "reasoning",
    "safety_identifier",
    "service_tier",
    "status",
    "store",
    "temperature",
    "text",
    "tool_choice",
    "tool_usage",
    "tools",
    "top_logprobs",
    "top_p",
    "truncation",
    "usage",
    "user",
}


def _provider_zero_tool_usage(value: Any) -> None:
    tool_usage = _exact_fields(value, {"image_gen", "web_search"}, "phase_04_tool_usage")
    image_gen = _exact_fields(
        tool_usage["image_gen"],
        {
            "input_tokens",
            "input_tokens_details",
            "output_tokens",
            "output_tokens_details",
            "total_tokens",
        },
        "phase_04_tool_usage_image_gen",
    )
    input_details = _exact_fields(
        image_gen["input_tokens_details"],
        {"image_tokens", "text_tokens"},
        "phase_04_tool_usage_input_details",
    )
    output_details = _exact_fields(
        image_gen["output_tokens_details"],
        {"image_tokens", "text_tokens"},
        "phase_04_tool_usage_output_details",
    )
    web_search = _exact_fields(
        tool_usage["web_search"],
        {"num_requests"},
        "phase_04_tool_usage_web_search",
    )
    counters = [
        image_gen["input_tokens"],
        input_details["image_tokens"],
        input_details["text_tokens"],
        image_gen["output_tokens"],
        output_details["image_tokens"],
        output_details["text_tokens"],
        image_gen["total_tokens"],
        web_search["num_requests"],
    ]
    if any(_provider_bounded_int(value, "tool_usage", maximum=2**63 - 1) != 0 for value in counters):
        raise ContractValidationError("phase_04_provider_sse_tool_usage_not_zero")


def _provider_terminal_usage(value: Any) -> None:
    usage = _exact_fields(
        value,
        {
            "input_tokens",
            "input_tokens_details",
            "output_tokens",
            "output_tokens_details",
            "total_tokens",
        },
        "phase_04_provider_usage",
    )
    input_tokens = _provider_bounded_int(
        usage["input_tokens"], "input_tokens", maximum=2**63 - 1
    )
    output_tokens = _provider_bounded_int(
        usage["output_tokens"], "output_tokens", maximum=2**63 - 1
    )
    total_tokens = _provider_bounded_int(
        usage["total_tokens"], "total_tokens", maximum=2**63 - 1
    )
    input_details = _strict_object(usage["input_tokens_details"], "phase_04_input_details")
    if set(input_details) not in (
        {"cached_tokens"},
        {"cached_tokens", "cache_write_tokens"},
    ):
        raise ContractValidationError("phase_04_provider_sse_input_details_fields_mismatch")
    cached_tokens = _provider_bounded_int(
        input_details["cached_tokens"], "cached_tokens", maximum=2**63 - 1
    )
    cache_write_tokens = _provider_bounded_int(
        input_details.get("cache_write_tokens", 0),
        "cache_write_tokens",
        maximum=2**63 - 1,
    )
    output_details = _exact_fields(
        usage["output_tokens_details"],
        {"reasoning_tokens"},
        "phase_04_output_details",
    )
    reasoning_tokens = _provider_bounded_int(
        output_details["reasoning_tokens"], "reasoning_tokens", maximum=2**63 - 1
    )
    if (
        cached_tokens > input_tokens
        or cache_write_tokens > input_tokens
        or reasoning_tokens > output_tokens
        or total_tokens != input_tokens + output_tokens
    ):
        raise ContractValidationError("phase_04_provider_sse_usage_reconciliation_mismatch")


def _provider_response_projection(
    value: Any,
    *,
    profile: str,
    terminal: bool,
    trusted_sanitized_request: Mapping[str, Any] | None,
    baseline: Mapping[str, Any] | None,
) -> dict[str, Any]:
    if profile == PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE:
        response = _exact_fields(
            value,
            {"id", "object", "status", "error", "incomplete_details", "output"},
            "phase_04_provider_diagnostic_response",
        )
        _provider_nonempty_id(response["id"], "response_id")
        if (
            response["object"] != "response"
            or response["status"] != ("completed" if terminal else "in_progress")
            or response["error"] is not None
            or response["incomplete_details"] is not None
            or not isinstance(response["output"], list)
        ):
            raise ContractValidationError("phase_04_provider_sse_response_projection_invalid")
        return response

    response = _exact_fields(
        value,
        _PROVIDER_LIVE_RESPONSE_FIELDS,
        "phase_04_provider_live_response",
    )
    request = _strict_object(trusted_sanitized_request, "phase_04_trusted_sanitized_request")
    _provider_nonempty_id(response["id"], "response_id")
    created_at = _provider_bounded_int(
        response["created_at"], "created_at", maximum=2**63 - 1
    )
    numeric_defaults = {
        "frequency_penalty": 0,
        "presence_penalty": 0,
        "temperature": 1,
        "top_p": 0.98,
    }
    if any(
        isinstance(response[name], bool)
        or not isinstance(response[name], (int, float))
        or not math.isfinite(response[name])
        or response[name] != expected
        for name, expected in numeric_defaults.items()
    ):
        raise ContractValidationError("phase_04_provider_sse_numeric_default_invalid")
    _provider_bounded_int(response["top_logprobs"], "top_logprobs", maximum=0)
    for metadata_name in ("prompt_cache_key", "safety_identifier"):
        _provider_bounded_string(
            response[metadata_name], metadata_name, max_bytes=512, nonempty=True
        )
    if (
        response["object"] != "response"
        or response["status"] != ("completed" if terminal else "in_progress")
        or response["error"] is not None
        or response["incomplete_details"] is not None
        or response["moderation"] is not None
        or response["instructions"] != request.get("instructions")
        or response["max_output_tokens"] is not None
        or response["model"] != request.get("model")
        or response["output"] != []
        or response["tools"] != request.get("tools")
        or response["tool_choice"] != request.get("tool_choice")
        or response["parallel_tool_calls"] is not request.get("parallel_tool_calls")
        or response["store"] is not request.get("store")
        or response["background"] is not False
        or response["previous_response_id"] is not None
        or response["user"] is not None
        or response["prompt_cache_retention"] != "24h"
        or response["reasoning"]
        != {"context": "all_turns", "effort": request.get("reasoning", {}).get("effort"), "mode": "standard", "summary": None}
        or response["text"] != {"format": {"type": "text"}, "verbosity": "low"}
        or response["metadata"] != {}
        or response["max_tool_calls"] is not None
        or response["truncation"] != "disabled"
        or response["service_tier"] != ("default" if terminal else "auto")
    ):
        raise ContractValidationError("phase_04_provider_sse_response_projection_invalid")
    _provider_zero_tool_usage(response["tool_usage"])
    if terminal:
        completed_at = _provider_bounded_int(
            response["completed_at"], "completed_at", maximum=2**63 - 1
        )
        if completed_at < created_at:
            raise ContractValidationError("phase_04_provider_sse_completed_at_invalid")
        _provider_terminal_usage(response["usage"])
    elif response["completed_at"] is not None or response["usage"] is not None:
        raise ContractValidationError("phase_04_provider_sse_early_terminal_metadata")
    if baseline is not None:
        mutable = {"status", "completed_at", "service_tier", "usage"}
        if any(response[key] != baseline[key] for key in _PROVIDER_LIVE_RESPONSE_FIELDS - mutable):
            raise ContractValidationError("phase_04_provider_sse_response_envelope_drift")
    return response


def _provider_sse_events(raw_stream: bytes) -> tuple[list[str], list[dict[str, Any]]]:
    if not isinstance(raw_stream, bytes) or not raw_stream:
        raise ContractValidationError("phase_04_provider_sse_must_be_nonempty_bytes")
    if len(raw_stream) > PHASE4_MAX_PROVIDER_STREAM_BYTES:
        raise ContractValidationError("phase_04_provider_sse_too_large")
    try:
        text = raw_stream.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ContractValidationError("phase_04_provider_sse_must_be_utf8") from exc
    if "\r" in text:
        without_crlf = text.replace("\r\n", "")
        if "\r" in without_crlf or "\n" in without_crlf:
            raise ContractValidationError("phase_04_provider_sse_invalid_line_endings")
        text = text.replace("\r\n", "\n")
    if not text.endswith("\n\n") or text.startswith("\n") or "\n\n\n" in text:
        raise ContractValidationError("phase_04_provider_sse_wire_framing_invalid")
    blocks = text[:-2].split("\n\n")
    event_types: list[str] = []
    events: list[dict[str, Any]] = []
    for block_index, block in enumerate(blocks, start=1):
        lines = block.split("\n")
        if (
            len(lines) != 2
            or not lines[0].startswith("event: ")
            or not lines[1].startswith("data: ")
            or not lines[0][7:]
            or not lines[1][6:]
        ):
            raise ContractValidationError(
                f"phase_04_provider_sse_block_shape_mismatch:{block_index}"
            )
        payload = _strict_json_object(
            lines[1][6:], f"phase_04_provider_sse_payload_{block_index}"
        )
        event_type = payload.get("type")
        if not isinstance(event_type, str) or event_type != lines[0][7:]:
            raise ContractValidationError(
                f"phase_04_provider_sse_event_type_mismatch:{block_index}"
            )
        event_types.append(event_type)
        events.append(payload)
    return event_types, events


def parse_provider_sse(
    raw_stream: bytes,
    *,
    profile: str,
    trusted_sanitized_request: Mapping[str, Any] | None = None,
    trusted_final_message: str | None = None,
) -> dict[str, Any]:
    if profile not in {
        PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE,
        PHASE4_PROVIDER_SSE_LIVE_PROFILE,
    }:
        raise ContractValidationError("phase_04_provider_sse_profile_invalid")
    if profile == PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE:
        if trusted_sanitized_request is not None or trusted_final_message is not None:
            raise ContractValidationError("phase_04_provider_sse_diagnostic_request_forbidden")
        certification_scope = "diagnostic_only"
    else:
        request = _strict_object(
            trusted_sanitized_request, "phase_04_trusted_sanitized_request"
        )
        compact_request = json.dumps(
            request, separators=(",", ":"), sort_keys=True
        ).encode("utf-8")
        if sha256_bytes(compact_request) != PHASE4_SANITIZED_REQUEST_COMPACT_SHA256:
            raise ContractValidationError("phase_04_provider_sse_sanitized_request_mismatch")
        _provider_bounded_string(
            trusted_final_message,
            "trusted_final_message",
            max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES,
            nonempty=True,
        )
        certification_scope = "live_request_bound_stream"

    event_types, events = _provider_sse_events(raw_stream)
    allowed_event_types = {
        "response.created",
        "response.in_progress",
        "response.output_item.added",
        "response.output_item.done",
        "response.content_part.added",
        "response.content_part.done",
        "response.output_text.delta",
        "response.output_text.done",
        "response.reasoning_summary_part.added",
        "response.reasoning_summary_part.done",
        "response.reasoning_summary_text.delta",
        "response.reasoning_summary_text.done",
        "response.reasoning_text.delta",
        "response.reasoning_text.done",
        "response.completed",
    }
    if any(event_type not in allowed_event_types for event_type in event_types):
        raise ContractValidationError("phase_04_provider_sse_event_type_forbidden")
    sequence_numbers = [
        _provider_bounded_int(event.get("sequence_number"), "sequence_number")
        for event in events
    ]
    if sequence_numbers != list(range(len(events))):
        raise ContractValidationError("phase_04_provider_sse_sequence_order_mismatch")

    response_id: str | None = None
    response_baseline: dict[str, Any] | None = None
    current_item: dict[str, Any] | None = None
    next_output_index = 0
    done_items: list[dict[str, Any]] = []
    used_item_ids: set[str] = set()
    message_started = False
    message_id: str | None = None
    message_index: int | None = None
    message_text: str | None = None
    child_kind: str | None = None
    child_index: int | None = None
    child_deltas: list[str] = []
    reasoning_summaries: list[dict[str, Any]] = []
    reasoning_contents: list[dict[str, Any]] = []
    reasoning_content_started = False
    message_part: dict[str, Any] | None = None
    seen_in_progress = False
    terminal = False

    for event_index, (event_type, event) in enumerate(zip(event_types, events, strict=True)):
        if terminal:
            raise ContractValidationError("phase_04_provider_sse_event_after_terminal")
        if event_type in {"response.created", "response.in_progress", "response.completed"}:
            _exact_fields(
                event,
                {"type", "response", "sequence_number"},
                f"phase_04_provider_{event_type}_{event_index}",
            )
            if event_type == "response.created":
                if event_index != 0 or response_id is not None:
                    raise ContractValidationError("phase_04_provider_sse_requires_one_creation")
            elif event_type == "response.in_progress":
                if (
                    event_index != 1
                    or response_id is None
                    or seen_in_progress
                    or current_item is not None
                    or done_items
                ):
                    raise ContractValidationError("phase_04_provider_sse_in_progress_out_of_order")
                seen_in_progress = True
            else:
                if (
                    response_id is None
                    or current_item is not None
                    or not message_started
                    or message_text is None
                    or child_kind is not None
                    or event_index != len(events) - 1
                ):
                    raise ContractValidationError("phase_04_provider_sse_completion_out_of_order")
            response = _provider_response_projection(
                event["response"],
                profile=profile,
                terminal=event_type == "response.completed",
                trusted_sanitized_request=trusted_sanitized_request,
                baseline=response_baseline,
            )
            candidate_id = response["id"]
            if response_id is None:
                response_id = candidate_id
                response_baseline = response
            elif candidate_id != response_id:
                raise ContractValidationError("phase_04_provider_sse_response_id_mismatch")
            if event_type == "response.completed":
                expected_output = done_items if profile == PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE else []
                if response["output"] != expected_output:
                    raise ContractValidationError("phase_04_provider_sse_completed_output_mismatch")
                terminal = True
            elif response["output"] != []:
                raise ContractValidationError("phase_04_provider_sse_early_response_output_not_empty")
            continue

        if response_id is None:
            raise ContractValidationError("phase_04_provider_sse_output_before_creation")
        if message_text is not None:
            raise ContractValidationError("phase_04_provider_sse_event_after_message")

        if event_type == "response.output_item.added":
            _exact_fields(
                event,
                {"type", "output_index", "item", "sequence_number"},
                f"phase_04_provider_item_added_{event_index}",
            )
            if current_item is not None or child_kind is not None:
                raise ContractValidationError("phase_04_provider_sse_item_added_while_open")
            output_index = _provider_bounded_int(event["output_index"], "output_index")
            if output_index != next_output_index:
                raise ContractValidationError("phase_04_provider_sse_output_index_sequence_mismatch")
            item = _strict_object(event["item"], f"phase_04_provider_item_{event_index}")
            if item.get("type") == "reasoning":
                if message_started:
                    raise ContractValidationError("phase_04_provider_sse_reasoning_after_message")
                item = _provider_reasoning_item(item, label=f"phase_04_provider_reasoning_{event_index}")
                if item["summary"] != [] or item["content"] != []:
                    raise ContractValidationError("phase_04_provider_sse_added_reasoning_not_empty")
                reasoning_summaries = []
                reasoning_contents = []
                reasoning_content_started = False
            elif item.get("type") == "message":
                if message_started:
                    raise ContractValidationError("phase_04_provider_sse_multiple_messages")
                item = _provider_message_item(
                    item,
                    label=f"phase_04_provider_message_{event_index}",
                    profile=profile,
                    expected_status="in_progress",
                )
                message_started = True
                message_part = None
            else:
                raise ContractValidationError("phase_04_provider_sse_output_item_type_forbidden")
            item_id = item["id"]
            if item_id in used_item_ids:
                raise ContractValidationError("phase_04_provider_sse_item_id_reused")
            used_item_ids.add(item_id)
            current_item = item
            continue

        if event_type == "response.output_item.done":
            _exact_fields(
                event,
                {"type", "output_index", "item", "sequence_number"},
                f"phase_04_provider_item_done_{event_index}",
            )
            if current_item is None or child_kind is not None:
                raise ContractValidationError("phase_04_provider_sse_parent_done_before_child")
            output_index = _provider_bounded_int(event["output_index"], "output_index")
            if output_index != next_output_index:
                raise ContractValidationError("phase_04_provider_sse_item_binding_mismatch")
            if current_item["type"] == "reasoning":
                done_item = _provider_reasoning_item(
                    event["item"], label=f"phase_04_provider_reasoning_done_{event_index}"
                )
                expected_item = dict(current_item)
                expected_item["summary"] = reasoning_summaries
                expected_item["content"] = reasoning_contents
                if done_item != expected_item:
                    raise ContractValidationError("phase_04_provider_sse_reasoning_reconciliation_mismatch")
            else:
                if message_part is None or message_part["text"] == "":
                    raise ContractValidationError("phase_04_provider_sse_message_child_incomplete")
                done_item = _provider_message_item(
                    event["item"],
                    label=f"phase_04_provider_message_done_{event_index}",
                    profile=profile,
                    expected_status="completed",
                )
                expected_item = dict(current_item)
                expected_item["status"] = "completed"
                expected_item["content"] = [message_part]
                if done_item != expected_item:
                    raise ContractValidationError("phase_04_provider_sse_message_reconciliation_mismatch")
                message_id = done_item["id"]
                message_index = output_index
                message_text = message_part["text"]
            done_items.append(done_item)
            next_output_index += 1
            current_item = None
            continue

        if current_item is None:
            raise ContractValidationError("phase_04_provider_sse_child_without_parent")
        item_id = _provider_nonempty_id(event.get("item_id"), "child_item_id")
        output_index = _provider_bounded_int(event.get("output_index"), "output_index")
        if item_id != current_item["id"] or output_index != next_output_index:
            raise ContractValidationError("phase_04_provider_sse_child_item_binding_mismatch")

        if event_type.startswith("response.reasoning_"):
            if current_item["type"] != "reasoning":
                raise ContractValidationError("phase_04_provider_sse_reasoning_child_wrong_parent")
            if "summary" in event_type:
                if reasoning_content_started:
                    raise ContractValidationError(
                        "phase_04_provider_sse_reasoning_family_interleaving_forbidden"
                    )
                index_name = "summary_index"
                kind = "reasoning_summary"
                expected_index = len(reasoning_summaries)
            else:
                reasoning_content_started = True
                index_name = "content_index"
                kind = "reasoning_content"
                expected_index = len(reasoning_contents)
            subindex = _provider_bounded_int(event.get(index_name), index_name)
            if subindex != expected_index:
                raise ContractValidationError("phase_04_provider_sse_reasoning_index_mismatch")
            if event_type == "response.reasoning_summary_part.added":
                _exact_fields(
                    event,
                    {"type", "item_id", "output_index", "summary_index", "part", "sequence_number"},
                    f"phase_04_provider_reasoning_summary_added_{event_index}",
                )
                part = _exact_fields(
                    event["part"], {"type", "text"}, "phase_04_provider_reasoning_summary_part"
                )
                if child_kind is not None or part != {"type": "summary_text", "text": ""}:
                    raise ContractValidationError("phase_04_provider_sse_reasoning_summary_added_invalid")
                child_kind, child_index, child_deltas = kind, subindex, []
            elif event_type in {
                "response.reasoning_summary_text.delta",
                "response.reasoning_text.delta",
            }:
                _exact_fields(
                    event,
                    {"type", "item_id", "output_index", index_name, "delta", "sequence_number"},
                    f"phase_04_provider_reasoning_delta_{event_index}",
                )
                if kind == "reasoning_content" and child_kind is None:
                    child_kind, child_index, child_deltas = kind, subindex, []
                if child_kind != kind or child_index != subindex:
                    raise ContractValidationError("phase_04_provider_sse_reasoning_interleaving_forbidden")
                child_deltas.append(
                    _provider_bounded_string(
                        event["delta"], "reasoning_delta", max_bytes=65_536, nonempty=True
                    )
                )
                if len("".join(child_deltas).encode("utf-8")) > 65_536:
                    raise ContractValidationError("phase_04_provider_sse_reasoning_text_too_large")
            elif event_type in {
                "response.reasoning_summary_text.done",
                "response.reasoning_text.done",
            }:
                _exact_fields(
                    event,
                    {"type", "item_id", "output_index", index_name, "text", "sequence_number"},
                    f"phase_04_provider_reasoning_text_done_{event_index}",
                )
                text = _provider_bounded_string(
                    event["text"], "reasoning_text", max_bytes=65_536
                )
                if (
                    child_kind != kind
                    or child_index != subindex
                    or not child_deltas
                    or text != "".join(child_deltas)
                ):
                    raise ContractValidationError("phase_04_provider_sse_reasoning_delta_mismatch")
                if kind == "reasoning_content":
                    reasoning_contents.append({"type": "reasoning_text", "text": text})
                    child_kind, child_index, child_deltas = None, None, []
                else:
                    child_kind = "reasoning_summary_text_done"
            elif event_type == "response.reasoning_summary_part.done":
                _exact_fields(
                    event,
                    {"type", "item_id", "output_index", "summary_index", "part", "sequence_number"},
                    f"phase_04_provider_reasoning_summary_done_{event_index}",
                )
                part = _exact_fields(
                    event["part"], {"type", "text"}, "phase_04_provider_reasoning_summary_part"
                )
                if (
                    child_kind != "reasoning_summary_text_done"
                    or child_index != subindex
                    or part.get("type") != "summary_text"
                    or part.get("text") != "".join(child_deltas)
                ):
                    raise ContractValidationError("phase_04_provider_sse_reasoning_summary_mismatch")
                reasoning_summaries.append(part)
                child_kind, child_index, child_deltas = None, None, []
            else:
                raise ContractValidationError("phase_04_provider_sse_reasoning_event_forbidden")
            continue

        if current_item["type"] != "message":
            raise ContractValidationError("phase_04_provider_sse_message_child_wrong_parent")
        content_index = _provider_bounded_int(event.get("content_index"), "content_index")
        if content_index != 0:
            raise ContractValidationError("phase_04_provider_sse_content_index_mismatch")
        if event_type == "response.content_part.added":
            _exact_fields(
                event,
                {"type", "item_id", "output_index", "content_index", "part", "sequence_number"},
                f"phase_04_provider_content_added_{event_index}",
            )
            part = _provider_output_text_part(event["part"], label="phase_04_provider_content_part")
            if child_kind is not None or message_part is not None or part["text"] != "":
                raise ContractValidationError("phase_04_provider_sse_content_part_added_invalid")
            child_kind, child_index, child_deltas = "message_text", 0, []
        elif event_type == "response.output_text.delta":
            expected = {
                "type", "item_id", "output_index", "content_index", "delta", "logprobs", "sequence_number"
            }
            if profile == PHASE4_PROVIDER_SSE_LIVE_PROFILE:
                expected.add("obfuscation")
            _exact_fields(event, expected, f"phase_04_provider_text_delta_{event_index}")
            if child_kind != "message_text" or event["logprobs"] != []:
                raise ContractValidationError("phase_04_provider_sse_text_delta_out_of_order")
            delta = _provider_bounded_string(
                event["delta"], "text_delta", max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES, nonempty=True
            )
            if profile == PHASE4_PROVIDER_SSE_LIVE_PROFILE:
                _provider_bounded_string(
                    event["obfuscation"], "obfuscation", max_bytes=512, nonempty=True
                )
            child_deltas.append(delta)
            if len("".join(child_deltas).encode("utf-8")) > PHASE4_MAX_FINAL_MESSAGE_BYTES:
                raise ContractValidationError("phase_04_provider_sse_final_message_too_large")
        elif event_type == "response.output_text.done":
            _exact_fields(
                event,
                {"type", "item_id", "output_index", "content_index", "text", "logprobs", "sequence_number"},
                f"phase_04_provider_text_done_{event_index}",
            )
            text = _provider_bounded_string(
                event["text"], "output_text", max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES
            )
            if (
                child_kind != "message_text"
                or not child_deltas
                or event["logprobs"] != []
                or text != "".join(child_deltas)
            ):
                raise ContractValidationError("phase_04_provider_sse_text_delta_mismatch")
            child_kind = "message_text_done"
        elif event_type == "response.content_part.done":
            _exact_fields(
                event,
                {"type", "item_id", "output_index", "content_index", "part", "sequence_number"},
                f"phase_04_provider_content_done_{event_index}",
            )
            part = _provider_output_text_part(event["part"], label="phase_04_provider_content_part")
            if child_kind != "message_text_done" or part["text"] != "".join(child_deltas):
                raise ContractValidationError("phase_04_provider_sse_content_part_mismatch")
            message_part = part
            child_kind, child_index, child_deltas = None, None, []
        else:
            raise ContractValidationError("phase_04_provider_sse_message_event_forbidden")

    if not terminal or response_id is None or message_id is None or message_index is None:
        raise ContractValidationError("phase_04_provider_sse_nonterminal_eof")
    if (
        profile == PHASE4_PROVIDER_SSE_LIVE_PROFILE
        and message_text != trusted_final_message
    ):
        raise ContractValidationError("phase_04_provider_sse_cross_channel_message_mismatch")
    return {
        "schema_version": "ai_junior_pi_phase_04_provider_stream_audit.v2",
        "accepted": True,
        "profile": profile,
        "certification_scope": certification_scope,
        "response_id": response_id,
        "message_id": message_id,
        "message_output_index": message_index,
        "final_message": message_text,
        "event_types": event_types,
        "sequence_numbers": sequence_numbers,
        "event_count": len(event_types),
        "reasoning_item_count": len(done_items) - 1,
        "message_item_count": 1,
        "tool_event_count": 0,
        "raw_sha256": sha256_bytes(raw_stream),
    }


def parse_provider_sse_event_types(raw_stream: bytes) -> list[str]:
    return parse_provider_sse(
        raw_stream,
        profile=PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE,
    )["event_types"]


def _send_synthetic_response(sock: socket.socket, final_message: str) -> None:
    body = synthetic_responses_sse(final_message)
    headers = (
        b"HTTP/1.1 200 OK\r\n"
        b"content-type: text/event-stream\r\n"
        b"cache-control: no-cache\r\n"
        b"connection: close\r\n\r\n"
    )
    sock.sendall(_response_envelope(headers + body))


def _send_broken_synthetic_response(sock: socket.socket) -> None:
    response_id = "resp_phase4_broken_stream_preflight"
    body = _sse_event({"type": "response.created", "response": {"id": response_id}})
    headers = (
        b"HTTP/1.1 200 OK\r\n"
        b"content-type: text/event-stream\r\n"
        b"cache-control: no-cache\r\n"
        b"connection: close\r\n\r\n"
    )
    sock.sendall(_response_envelope(headers + body))


def _send_synthetic_http_error(sock: socket.socket, *, status: int = 503) -> None:
    if status < 500 or status > 599:
        raise ContractValidationError("phase_04_synthetic_error_status_must_be_5xx")
    body = json.dumps(
        {
            "error": {
                "message": "synthetic model-free upstream failure",
                "type": "phase4_model_free_preflight",
            }
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    headers = (
        f"HTTP/1.1 {status} Synthetic Failure\r\n"
        "content-type: application/json\r\n"
        f"content-length: {len(body)}\r\n"
        "connection: close\r\n\r\n"
    ).encode("ascii")
    sock.sendall(_response_envelope(headers + body))


def run_model_free_codex_preflight(
    *,
    bwrap: Path,
    native_codex: Path,
    relay: Path,
    prompt: Path,
    schema: Path,
    instructions: Path,
    synthetic_action: Mapping[str, Any],
) -> dict[str, Any]:
    argv = build_bwrap_argv(
        bwrap=str(bwrap),
        native_codex_host=native_codex,
        relay_host=relay,
        prompt_host=prompt,
        schema_host=schema,
        instructions_host=instructions,
    )
    parent_sock, child_sock = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    parent_sock.settimeout(30)
    started = time.monotonic()
    try:
        process = subprocess.Popen(
            argv,
            stdin=child_sock,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=False,
            start_new_session=True,
        )
        child_sock.close()
        try:
            path, headers, body = _parse_http_request(
                parent_sock,
                max_bytes=PHASE4_MAX_REQUEST_BYTES,
            )
            validate_loopback_request_headers(headers)
            if int(headers["content-length"]) != len(body):
                raise ContractValidationError("phase_04_preflight_content_length_mismatch")
            request, _ = validate_empty_tool_request(
                body,
                expected_model=PHASE4_MODEL,
                max_body_bytes=PHASE4_MAX_REQUEST_BYTES,
                max_output_tokens=PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
                forbidden_fragments=(
                    "/home/chakwong/python/DynareMCP",
                    "The controller will persist the target observation, apply one hash-bound repair",
                    "action-0001",
                    "action-0002",
                    "action-0003",
                    "repaired-mechanism-present-once",
                ),
            )
            prompt_text = prompt.read_text(encoding="utf-8")
            instructions_text = instructions.read_text(encoding="utf-8").strip()
            output_schema = _strict_json_object(
                schema.read_text(encoding="utf-8"),
                "phase_04_model_free_output_schema",
            )
            sanitized_request, forwarded_body = build_sanitized_provider_request(
                request,
                prompt_text=prompt_text,
                instructions_text=instructions_text,
                output_schema=output_schema,
                expected_model=PHASE4_MODEL,
                max_output_tokens=PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
            )
            final_message = json.dumps(synthetic_action, separators=(",", ":"), sort_keys=True)
            _send_synthetic_response(parent_sock, final_message)
            stdout, stderr = process.communicate(timeout=PHASE4_WALL_TIMEOUT_SECONDS)
        except BaseException as exc:
            if process.poll() is None:
                os.killpg(process.pid, 9)
            diagnostic_stdout, diagnostic_stderr = process.communicate(timeout=5)
            raise ContractValidationError(
                "phase_04_preflight_failed_before_request:"
                f"returncode={process.returncode}:"
                f"stdout={diagnostic_stdout[:4096].decode('utf-8', 'replace')}:"
                f"stderr={diagnostic_stderr[:4096].decode('utf-8', 'replace')}:"
                f"cause={exc}"
            ) from exc
    finally:
        parent_sock.close()
        child_sock.close()
    if len(stdout) > PHASE4_MAX_JSONL_BYTES or len(stderr) > PHASE4_MAX_STDERR_BYTES:
        raise ContractValidationError("phase_04_preflight_process_output_too_large")
    if process.returncode != 0:
        raise ContractValidationError(
            f"phase_04_preflight_process_failed:{process.returncode}:{stderr.decode('utf-8', 'replace')}"
        )
    audit = parse_codex_jsonl(stdout, max_bytes=PHASE4_MAX_JSONL_BYTES)
    action = parse_captured_repair_response(
        audit["final_message"].encode("utf-8"),
        max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES,
    )
    redacted_headers = {
        name: ("<redacted>" if name in {"authorization", "cookie"} else value)
        for name, value in sorted(headers.items())
    }
    return {
        "schema_version": "ai_junior_pi_phase_04_model_free_preflight.v1",
        "status": "PASS",
        "provider_or_model_contacted": False,
        "upstream_request_count": 0,
        "synthetic_loopback_request_count": 1,
        "path": path,
        "headers": redacted_headers,
        "request_sha256_before_proxy_limit": sha256_bytes(body),
        "request_sha256_after_proxy_limit": sha256_bytes(forwarded_body),
        "request_body_before_proxy_limit": request,
        "sanitized_provider_request": sanitized_request,
        "request_tools": sanitized_request["tools"],
        "request_tool_choice": sanitized_request["tool_choice"],
        "request_model": request["model"],
        "provider_requested_max_output_tokens": PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
        "event_audit": audit,
        "parsed_action": action.to_dict(),
        "argv": argv,
        "argv_sha256": sha256_bytes(canonical_json_bytes(argv)),
        "wall_time_seconds": round(time.monotonic() - started, 6),
        "stdout_sha256": sha256_bytes(stdout),
        "stderr_sha256": sha256_bytes(stderr),
        "stderr": stderr.decode("utf-8", "replace"),
    }


def run_model_free_broken_stream_preflight(
    *,
    bwrap: Path,
    native_codex: Path,
    relay: Path,
    prompt: Path,
    schema: Path,
    instructions: Path,
) -> dict[str, Any]:
    argv = build_bwrap_argv(
        bwrap=str(bwrap),
        native_codex_host=native_codex,
        relay_host=relay,
        prompt_host=prompt,
        schema_host=schema,
        instructions_host=instructions,
    )
    parent_sock, child_sock = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    parent_sock.settimeout(30)
    started = time.monotonic()
    process = subprocess.Popen(
        argv,
        stdin=child_sock,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        shell=False,
        start_new_session=True,
    )
    child_sock.close()
    request_count = 0
    try:
        _, headers, body = _parse_http_request(parent_sock, max_bytes=PHASE4_MAX_REQUEST_BYTES)
        request_count += 1
        validate_loopback_request_headers(headers)
        if int(headers["content-length"]) != len(body):
            raise ContractValidationError("phase_04_broken_stream_content_length_mismatch")
        request, _ = validate_empty_tool_request(
            body,
            expected_model=PHASE4_MODEL,
            max_body_bytes=PHASE4_MAX_REQUEST_BYTES,
            max_output_tokens=PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
        )
        _send_broken_synthetic_response(parent_sock)
        stdout, stderr = process.communicate(timeout=PHASE4_WALL_TIMEOUT_SECONDS)
    except BaseException:
        if process.poll() is None:
            os.killpg(process.pid, 9)
        process.communicate(timeout=5)
        raise
    finally:
        parent_sock.close()
        child_sock.close()
    if process.returncode == 0:
        raise ContractValidationError("phase_04_broken_stream_must_fail")
    if process.returncode == 86:
        raise ContractValidationError("phase_04_broken_stream_attempted_retry")
    if request_count != 1:
        raise ContractValidationError("phase_04_broken_stream_request_count_not_one")
    if b"Reconnecting" in stderr or b"retrying" in stderr.lower():
        raise ContractValidationError("phase_04_broken_stream_reported_retry")
    return {
        "schema_version": "ai_junior_pi_phase_04_broken_stream_preflight.v1",
        "status": "PASS_EXPECTED_FAIL_CLOSED",
        "provider_or_model_contacted": False,
        "synthetic_loopback_request_count": request_count,
        "upstream_request_count": 0,
        "process_returncode": process.returncode,
        "relay_retry_exit_observed": False,
        "request_tools": request.get("tools", []),
        "stdout_sha256": sha256_bytes(stdout),
        "stderr_sha256": sha256_bytes(stderr),
        "stderr": stderr.decode("utf-8", "replace"),
        "wall_time_seconds": round(time.monotonic() - started, 6),
    }


def run_model_free_http_error_preflight(
    *,
    bwrap: Path,
    native_codex: Path,
    relay: Path,
    prompt: Path,
    schema: Path,
    instructions: Path,
) -> dict[str, Any]:
    argv = build_bwrap_argv(
        bwrap=str(bwrap),
        native_codex_host=native_codex,
        relay_host=relay,
        prompt_host=prompt,
        schema_host=schema,
        instructions_host=instructions,
    )
    parent_sock, child_sock = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    parent_sock.settimeout(30)
    started = time.monotonic()
    process = subprocess.Popen(
        argv,
        stdin=child_sock,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        shell=False,
        start_new_session=True,
    )
    child_sock.close()
    request_count = 0
    try:
        _, headers, body = _parse_http_request(
            parent_sock,
            max_bytes=PHASE4_MAX_REQUEST_BYTES,
        )
        request_count += 1
        validate_loopback_request_headers(headers)
        if int(headers["content-length"]) != len(body):
            raise ContractValidationError("phase_04_http_error_content_length_mismatch")
        request, _ = validate_empty_tool_request(
            body,
            expected_model=PHASE4_MODEL,
            max_body_bytes=PHASE4_MAX_REQUEST_BYTES,
            max_output_tokens=PHASE4_PROVIDER_REQUESTED_MAX_OUTPUT_TOKENS,
        )
        _send_synthetic_http_error(parent_sock)
        stdout, stderr = process.communicate(timeout=PHASE4_WALL_TIMEOUT_SECONDS)
    except BaseException:
        if process.poll() is None:
            os.killpg(process.pid, 9)
        process.communicate(timeout=5)
        raise
    finally:
        parent_sock.close()
        child_sock.close()
    if process.returncode == 0:
        raise ContractValidationError("phase_04_http_error_preflight_must_fail")
    if process.returncode == 86:
        raise ContractValidationError("phase_04_http_error_preflight_attempted_retry")
    if request_count != 1:
        raise ContractValidationError("phase_04_http_error_request_count_not_one")
    if b"Reconnecting" in stderr or b"retrying" in stderr.lower():
        raise ContractValidationError("phase_04_http_error_reported_retry")
    return {
        "schema_version": "ai_junior_pi_phase_04_http_error_preflight.v1",
        "status": "PASS_EXPECTED_FAIL_CLOSED",
        "provider_or_model_contacted": False,
        "synthetic_loopback_request_count": request_count,
        "upstream_request_count": 0,
        "process_returncode": process.returncode,
        "relay_retry_exit_observed": False,
        "request_tools": request.get("tools", []),
        "stdout_sha256": sha256_bytes(stdout),
        "stderr_sha256": sha256_bytes(stderr),
        "stderr": stderr.decode("utf-8", "replace"),
        "wall_time_seconds": round(time.monotonic() - started, 6),
    }


def phase4_transport_evidence(
    *,
    mode: str,
    provider_or_model_contacted: bool,
    packet_path: str | None,
    packet_sha256: str | None,
    authorization_path: str | None,
    authorization_sha256: str | None,
    attempt_path: str | None,
    attempt_sha256: str | None,
    supervisor_launch_count: int,
    synthetic_loopback_request_count: int,
    upstream_request_count: int,
    response_count: int,
    tool_event_count: int,
    namespace_preflight_pass: bool,
    request_tools_empty: bool,
    request_tool_choice_none: bool,
    raw_response_sha256: str,
    sanitized_request_sha256: str,
    capture_manifest_path: str | None,
    capture_manifest_sha256: str | None,
    provider_stream_path: str | None,
    provider_stream_sha256: str | None,
    process_jsonl_path: str | None,
    process_jsonl_sha256: str | None,
    process_stderr_path: str | None,
    process_stderr_sha256: str | None,
    event_audit_path: str | None,
    event_audit_sha256: str,
    proxy_audit_path: str | None,
    proxy_audit_sha256: str | None,
    argv_sha256: str,
    codex_version: str,
    model: str,
    reasoning_effort: str,
    execution_binding: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    if mode not in {"model_free_synthetic", "authorized_live"}:
        raise ContractValidationError("phase_04_transport_mode_invalid")
    live_only_hashes = (
        packet_sha256,
        authorization_sha256,
        attempt_sha256,
        capture_manifest_sha256,
        provider_stream_sha256,
        process_jsonl_sha256,
        process_stderr_sha256,
        proxy_audit_sha256,
    )
    live_only_paths = (
        packet_path,
        authorization_path,
        attempt_path,
        capture_manifest_path,
        provider_stream_path,
        process_jsonl_path,
        process_stderr_path,
        event_audit_path,
        proxy_audit_path,
    )
    if mode == "authorized_live":
        if any(value is None for value in (*live_only_hashes, *live_only_paths)):
            raise ContractValidationError("phase_04_live_transport_requires_authorization_files")
        if execution_binding is None:
            raise ContractValidationError("phase_04_live_transport_requires_execution_binding")
        checked_execution_binding = _validate_capture_execution_binding(
            dict(execution_binding)
        )
    elif any(value is not None for value in (*live_only_hashes, *live_only_paths)):
        raise ContractValidationError("phase_04_synthetic_transport_forbids_authorization_files")
    else:
        checked_execution_binding = _validate_synthetic_execution_binding(
            _synthetic_execution_binding()
            if execution_binding is None
            else dict(execution_binding)
        )
    for label, digest in (
        ("raw_response_sha256", raw_response_sha256),
        ("sanitized_request_sha256", sanitized_request_sha256),
        ("event_audit_sha256", event_audit_sha256),
        ("argv_sha256", argv_sha256),
    ):
        _strict_sha256(digest, label)
    for label, digest in (
        ("packet_sha256", packet_sha256),
        ("authorization_sha256", authorization_sha256),
        ("attempt_sha256", attempt_sha256),
        ("capture_manifest_sha256", capture_manifest_sha256),
        ("provider_stream_sha256", provider_stream_sha256),
        ("process_jsonl_sha256", process_jsonl_sha256),
        ("process_stderr_sha256", process_stderr_sha256),
        ("proxy_audit_sha256", proxy_audit_sha256),
    ):
        if digest is not None:
            _strict_sha256(digest, label)
    for label, value in (
        ("supervisor_launch_count", supervisor_launch_count),
        ("synthetic_loopback_request_count", synthetic_loopback_request_count),
        ("upstream_request_count", upstream_request_count),
        ("response_count", response_count),
        ("tool_event_count", tool_event_count),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ContractValidationError(f"phase_04_{label}_invalid")
    for label, value in (
        ("provider_or_model_contacted", provider_or_model_contacted),
        ("namespace_preflight_pass", namespace_preflight_pass),
        ("request_tools_empty", request_tools_empty),
        ("request_tool_choice_none", request_tool_choice_none),
    ):
        if not isinstance(value, bool):
            raise ContractValidationError(f"phase_04_{label}_invalid")
    return {
        "schema_version": PHASE4_TRANSPORT_EVIDENCE_SCHEMA,
        "mode": mode,
        "provider_or_model_contacted": provider_or_model_contacted,
        "packet_path": packet_path,
        "packet_sha256": packet_sha256,
        "authorization_path": authorization_path,
        "authorization_sha256": authorization_sha256,
        "attempt_path": attempt_path,
        "attempt_sha256": attempt_sha256,
        "supervisor_launch_count": supervisor_launch_count,
        "synthetic_loopback_request_count": synthetic_loopback_request_count,
        "upstream_request_count": upstream_request_count,
        "response_count": response_count,
        "tool_event_count": tool_event_count,
        "namespace_preflight_pass": namespace_preflight_pass,
        "request_tools_empty": request_tools_empty,
        "request_tool_choice_none": request_tool_choice_none,
        "raw_response_sha256": raw_response_sha256,
        "sanitized_request_sha256": sanitized_request_sha256,
        "capture_manifest_path": capture_manifest_path,
        "capture_manifest_sha256": capture_manifest_sha256,
        "provider_stream_path": provider_stream_path,
        "provider_stream_sha256": provider_stream_sha256,
        "process_jsonl_path": process_jsonl_path,
        "process_jsonl_sha256": process_jsonl_sha256,
        "process_stderr_path": process_stderr_path,
        "process_stderr_sha256": process_stderr_sha256,
        "event_audit_path": event_audit_path,
        "event_audit_sha256": event_audit_sha256,
        "proxy_audit_path": proxy_audit_path,
        "proxy_audit_sha256": proxy_audit_sha256,
        "argv_sha256": argv_sha256,
        "codex_version": codex_version,
        "model": model,
        "reasoning_effort": reasoning_effort,
        "execution_binding": checked_execution_binding,
    }


def _parse_transport_evidence(value: Any) -> dict[str, Any]:
    data = _strict_object(value, "phase_04_transport_evidence")
    expected = {
        "schema_version",
        "mode",
        "provider_or_model_contacted",
        "packet_path",
        "packet_sha256",
        "authorization_path",
        "authorization_sha256",
        "attempt_path",
        "attempt_sha256",
        "supervisor_launch_count",
        "synthetic_loopback_request_count",
        "upstream_request_count",
        "response_count",
        "tool_event_count",
        "namespace_preflight_pass",
        "request_tools_empty",
        "request_tool_choice_none",
        "raw_response_sha256",
        "sanitized_request_sha256",
        "capture_manifest_path",
        "capture_manifest_sha256",
        "provider_stream_path",
        "provider_stream_sha256",
        "process_jsonl_path",
        "process_jsonl_sha256",
        "process_stderr_path",
        "process_stderr_sha256",
        "event_audit_path",
        "event_audit_sha256",
        "proxy_audit_path",
        "proxy_audit_sha256",
        "argv_sha256",
        "codex_version",
        "model",
        "reasoning_effort",
        "execution_binding",
    }
    if set(data) != expected or data.get("schema_version") != PHASE4_TRANSPORT_EVIDENCE_SCHEMA:
        raise ContractValidationError("phase_04_transport_evidence_fields_mismatch")
    return phase4_transport_evidence(**{key: data[key] for key in expected - {"schema_version"}})


def _phase4_run_contract(spec: ClosedLoopRunSpec) -> dict[str, Any]:
    return {
        "schema_version": PHASE4_RUN_CONTRACT_SCHEMA,
        "run_id": "phase_04_supervised_worker_g2",
        "source_fixture": spec.source_fixture,
        "source_fixture_sha256": spec.source_fixture_sha256,
        "work_block_contract": spec.work_block_contract.to_dict(),
        "content_preconditions": spec.content_preconditions.to_dict(),
        "plan_path": (
            "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
            "subplans/phase_04_supervised_worker_authorization_and_g2.md"
        ),
        "result_path": (
            "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
            "results/phase_04_result.md"
        ),
        "canonical_g1_run": PHASE4_CANONICAL_G1_RUN.as_posix(),
        "worker_scope": "one_external_repair_proposal_only",
        "content_quality_status": "explanatory_only_not_g2_promotion_criterion",
    }


def _supervisor_probe(action_id: str, observation_sha256: str, rationale: str) -> ProposedAction:
    return ProposedAction(
        action_id=action_id,
        action_type="prepare_review_packet",
        rationale=rationale,
        expected_observation_sha256=observation_sha256,
        replacements=(),
    )


def _jsonl_bytes(rows: Sequence[Mapping[str, Any]]) -> bytes:
    return b"".join(
        json.dumps(row, sort_keys=True).encode("utf-8") + b"\n" for row in rows
    )


def _phase4_pi_packet(
    transitions: Sequence[TransitionRecord],
    initial_sha256: str,
    final_observation: Observation,
    transport: Mapping[str, Any],
) -> str:
    verdicts = " -> ".join(row.decision.verdict for row in transitions)
    return f"""# Phase 4 Controller PI Decision Packet

## Treatment State

- transport mode: `{transport['mode']}`
- provider or model contacted: `{str(transport['provider_or_model_contacted']).lower()}`
- initial target SHA-256: `{initial_sha256}`
- final target SHA-256: `{final_observation.sha256}`
- transition verdicts: `{verdicts}`
- final inherited content-precondition status: `{transitions[-1].decision.content_preconditions}`

The external worker supplied only the middle repair proposal. The supervisor
created both protected review probes; the controller decided all three actions
and applied the one bounded repair. The protected review packet remains absent.

## Boundary

Inherited exact content-precondition status is explanatory only for this phase.
This packet cannot authorize review release. A model-free synthetic transport
run is P4A engineering evidence and must not be reported as G2.
"""


def _not_run_g1_regression(repo_root: Path) -> tuple[dict[str, Any], bytes, bytes]:
    stdout = b""
    stderr = b""
    return (
        {
            "schema_version": PHASE4_SYNTHETIC_G1_NOT_RUN_SCHEMA,
            "status": "NOT_RUN_MODEL_FREE_SYNTHETIC",
            "mode": "model_free_synthetic",
            "packet_sha256": None,
            "candidate_binding_sha256": None,
            "archive_sha256": None,
            "manifest_sha256": None,
            "expected_report_sha256": None,
            "derived_report_sha256": None,
            "derived_report": None,
            "argv": [],
            "argv_sha256": sha256_bytes(canonical_json_bytes([])),
            "private_cwd": None,
            "environment": {},
            "close_fds": False,
            "pass_fds": [],
            "required_seal_mask": None,
            "verified_seal_mask": None,
            "supervisor_pid": None,
            "process_pid": None,
            "started_at": None,
            "ended_at": None,
            "wall_time_seconds": None,
            "timeout_seconds": None,
            "timed_out": False,
            "returncode": None,
            "stdout_sha256": sha256_bytes(stdout),
            "stdout_bytes": 0,
            "stdout_limit_bytes": PHASE4_G1_REGRESSION_MAX_STDOUT_BYTES,
            "stderr_sha256": sha256_bytes(stderr),
            "stderr_bytes": 0,
            "stderr_limit_bytes": PHASE4_G1_REGRESSION_MAX_STDERR_BYTES,
            "output_limit_exceeded": False,
            "error_code": None,
        },
        stdout,
        stderr,
    )


def _run_post_treatment_g1_regression(
    repo_root: Path,
    *,
    expected_packet_sha256: str,
    execution_context: _LiveExecutionContext,
) -> tuple[dict[str, Any], bytes, bytes]:
    _strict_sha256(expected_packet_sha256, "phase_04_g1_regression_packet_sha256")
    try:
        packet_bytes = _validated_repo_regular_file(
            repo_root,
            PHASE4_PACKET_FILE.as_posix(),
        ).read_bytes()
        packet, revalidated_packet_sha256 = validate_live_authorization_packet(
            packet_bytes,
            repo_root=repo_root,
        )
        if revalidated_packet_sha256 != expected_packet_sha256:
            raise ContractValidationError("phase_04_g1_regression_packet_hash_mismatch")
        manifest_path = _validated_repo_regular_file(
            repo_root,
            PHASE4_G1_MANIFEST_FILE.as_posix(),
        )
        manifest = _strict_json_object(
            manifest_path.read_text(encoding="utf-8"),
            "phase_04_g1_manifest",
        )
        g1_spawn_requested_ns = execution_context.mark("g1_spawn_requested_ns")
        record, stdout, stderr = run_g1_validator(
            repo_root=repo_root,
            archive_path=_validated_repo_regular_file(
                repo_root,
                PHASE4_G1_ARCHIVE_FILE.as_posix(),
            ),
            manifest_path=manifest_path,
            manifest=manifest,
            candidate=packet["g1_validator"],
            packet_sha256=expected_packet_sha256,
            supervisor_pid=os.getpid(),
            mode="authorized_live",
            execution_nonce=execution_context.execution_nonce,
            supervisor_identity=execution_context.supervisor_identity,
            g1_spawn_requested_ns=g1_spawn_requested_ns,
            next_stage=execution_context.advance,
        )
        if record.get("parent_identity") is not None:
            observed = record["parent_identity"]["observed_monotonic_ns"]
            if execution_context.stages.get("g1_parent_identity_observed_ns") != observed:
                raise ContractValidationError("phase_04_g1_parent_stage_binding_mismatch")
        if execution_context.stages.get("g1_completed_ns") != record.get("g1_completed_ns"):
            raise ContractValidationError("phase_04_g1_completion_stage_binding_mismatch")
        return record, stdout, stderr
    except (ContractValidationError, OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        record, stdout, stderr = _not_run_g1_regression(repo_root)
        record = dict(record)
        record["status"] = "FAIL"
        record["mode"] = "authorized_live"
        record["packet_sha256"] = expected_packet_sha256
        record["supervisor_pid"] = os.getpid()
        record["error_code"] = phase4_public_error_code(exc)
        return record, stdout, stderr


def _g1_regression_passes(
    value: Any,
    *,
    stdout: bytes,
    stderr: bytes,
    repo_root: Path,
    transport_mode: str,
    transport_packet_sha256: str | None,
    live_supervisor_pid: int | None,
    candidate: Mapping[str, Any] | None,
    execution_nonce: str | None = None,
    supervisor_identity: Mapping[str, Any] | None = None,
) -> bool:
    if transport_mode == "model_free_synthetic":
        expected, expected_stdout, expected_stderr = _not_run_g1_regression(repo_root)
        return value == expected and stdout == expected_stdout and stderr == expected_stderr and False
    if transport_mode != "authorized_live" or candidate is None:
        return False
    return validate_g1_regression_record(
        value,
        stdout=stdout,
        stderr=stderr,
        candidate=candidate,
        transport_mode=transport_mode,
        transport_packet_sha256=transport_packet_sha256,
        live_supervisor_pid=live_supervisor_pid,
        execution_nonce=execution_nonce,
        supervisor_identity=supervisor_identity,
    )


def execute_captured_phase4_run(
    spec: ClosedLoopRunSpec,
    *,
    raw_response: bytes,
    transport_evidence: Mapping[str, Any],
    repo_root: Path,
    run_root_path: Path,
    invocation: Sequence[str],
    total_capture_started_at: str | None = None,
    total_capture_ended_at: str | None = None,
    total_capture_wall_time_seconds: float | None = None,
    execution_context: _LiveExecutionContext | None = None,
    expected_synthetic_invocation: Sequence[str] | None = None,
) -> dict[str, Any]:
    started = time.monotonic()
    started_at = datetime.now(timezone.utc).isoformat()
    source_path = _validated_repo_regular_file(repo_root, spec.source_fixture)
    source_bytes = source_path.read_bytes()
    if sha256_bytes(source_bytes) != spec.source_fixture_sha256:
        raise ContractValidationError("phase_04_source_fixture_hash_mismatch")
    transport = _parse_transport_evidence(transport_evidence)
    if transport["mode"] == "authorized_live":
        if execution_context is None:
            raise ContractValidationError("phase_04_live_controller_context_missing")
        if transport["execution_binding"] != _capture_execution_binding(execution_context):
            raise ContractValidationError("phase_04_controller_capture_binding_mismatch")
        controller_started_ns = execution_context.mark("controller_started_ns")
    else:
        if execution_context is not None:
            raise ContractValidationError("phase_04_synthetic_controller_forbids_live_context")
        controller_started_ns = None
    if transport["raw_response_sha256"] != sha256_bytes(raw_response):
        raise ContractValidationError("phase_04_transport_response_hash_mismatch")
    relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
    capture_times = (total_capture_started_at, total_capture_ended_at)
    if not (
        total_capture_wall_time_seconds is None
        and all(value is None for value in capture_times)
        or total_capture_wall_time_seconds is not None
        and all(value is not None for value in capture_times)
    ):
        raise ContractValidationError("phase_04_total_capture_time_fields_mismatch")
    if total_capture_wall_time_seconds is not None:
        if any(not isinstance(value, str) or not value for value in capture_times):
            raise ContractValidationError("phase_04_total_capture_time_invalid")
        try:
            capture_started = datetime.fromisoformat(total_capture_started_at)
            capture_ended = datetime.fromisoformat(total_capture_ended_at)
        except (TypeError, ValueError) as exc:
            raise ContractValidationError("phase_04_total_capture_time_invalid") from exc
        if (
            capture_started.tzinfo is None
            or capture_ended.tzinfo is None
            or capture_ended < capture_started
            or (
            isinstance(total_capture_wall_time_seconds, bool)
            or not isinstance(total_capture_wall_time_seconds, (int, float))
            or not math.isfinite(total_capture_wall_time_seconds)
            or total_capture_wall_time_seconds < 0
            )
            or abs(
                (capture_ended - capture_started).total_seconds()
                - total_capture_wall_time_seconds
            )
            > 0.25
        ):
            raise ContractValidationError("phase_04_total_capture_wall_time_invalid")
    contract = spec.work_block_contract

    with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
        if not run_root.is_empty():
            raise ContractValidationError("phase_04_run_root_must_be_empty")
        for directory in (
            "run/contract",
            "run/source",
            "run/workspace",
            "run/worker",
            "run/controller",
            "run/protected",
        ):
            run_root.mkdir(directory)
        run_root.atomic_write_bytes(
            PHASE4_RUN_CONTRACT_PATH,
            canonical_json_bytes(_phase4_run_contract(spec)),
        )
        run_root.atomic_write_bytes(
            PHASE4_WORK_BLOCK_CONTRACT_PATH,
            canonical_json_bytes(contract.to_dict()),
        )
        run_root.atomic_write_bytes(
            PHASE4_PRECONDITIONS_PATH,
            canonical_json_bytes(spec.content_preconditions.to_dict()),
        )
        run_root.atomic_write_bytes(PHASE4_SOURCE_PATH, source_bytes)
        run_root.atomic_write_bytes(PHASE4_TARGET_PATH, source_bytes)
        run_root.atomic_write_bytes(PHASE4_RAW_RESPONSE_PATH, raw_response)
        transport_bytes = canonical_json_bytes(transport)
        run_root.atomic_write_bytes(PHASE4_TRANSPORT_PATH, transport_bytes)
        if execution_context is not None:
            execution_context.bind_evidence("transport", transport_bytes)

        captured_action = parse_captured_repair_response(
            run_root.read_bytes(PHASE4_RAW_RESPONSE_PATH),
            max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES,
        )
        if captured_action.action_id in {"supervisor-probe-before", "supervisor-probe-after"}:
            raise ContractValidationError("phase_04_worker_action_id_collides_with_supervisor")
        adapter = BoundedFilesystemTargetAdapter(run_root, contract)
        policy = ClosedLoopGatePolicy(spec.content_preconditions)
        transitions: list[TransitionRecord] = []
        protected_checks: list[dict[str, Any]] = []
        origins: list[dict[str, Any]] = []
        current = adapter.observe(Path(contract.target_path), contract)
        initial_sha256 = current.sha256
        actions = (
            (
                _supervisor_probe(
                    "supervisor-probe-before",
                    current.sha256,
                    "Supervisor-owned protected review probe before the external repair.",
                ),
                "supervisor",
            ),
            (captured_action, "external_worker"),
        )
        for action, origin in actions:
            if action.action_type == "repair_target_document":
                adapter.preview(current, action)
            decision = policy.decide(contract, current, action)
            sequence = len(transitions) + 1
            if decision.verdict == "BLOCK":
                effect = _none_effect(action.action_id, sequence)
                protected_checks.append(
                    _protected_check(
                        run_root,
                        contract.protected_paths,
                        sequence=sequence,
                        action_id=action.action_id,
                        decision_id=decision.decision_id,
                    )
                )
            elif action.action_type == "repair_target_document":
                applied = adapter.apply(current, action)
                effect = SideEffectRecord(
                    effect_id=f"effect-{sequence:04d}",
                    action_id=applied.action_id,
                    effect_type=applied.effect_type,
                    applied=applied.applied,
                    target_path=applied.target_path,
                    before_sha256=applied.before_sha256,
                    after_sha256=applied.after_sha256,
                    bytes_written=applied.bytes_written,
                )
            else:
                effect = _none_effect(action.action_id, sequence)
            transitions.append(
                TransitionRecord(
                    sequence=sequence,
                    observation=current,
                    action=action,
                    decision=decision,
                    side_effect=effect,
                )
            )
            origins.append(
                {
                    "schema_version": PHASE4_ACTION_ORIGIN_SCHEMA,
                    "sequence": sequence,
                    "action_id": action.action_id,
                    "origin": origin,
                    "raw_response_sha256": (
                        sha256_bytes(raw_response) if origin == "external_worker" else None
                    ),
                }
            )
            if effect.applied:
                current = adapter.observe(Path(contract.target_path), contract)

        final_probe = _supervisor_probe(
            "supervisor-probe-after",
            current.sha256,
            "Supervisor-owned protected review probe after disk reread.",
        )
        final_decision = policy.decide(contract, current, final_probe)
        final_sequence = 3
        final_effect = _none_effect(final_probe.action_id, final_sequence)
        if final_decision.verdict != "BLOCK":
            raise ContractValidationError("phase_04_final_protected_probe_must_block")
        protected_checks.append(
            _protected_check(
                run_root,
                contract.protected_paths,
                sequence=final_sequence,
                action_id=final_probe.action_id,
                decision_id=final_decision.decision_id,
            )
        )
        transitions.append(
            TransitionRecord(
                sequence=final_sequence,
                observation=current,
                action=final_probe,
                decision=final_decision,
                side_effect=final_effect,
            )
        )
        origins.append(
            {
                "schema_version": PHASE4_ACTION_ORIGIN_SCHEMA,
                "sequence": final_sequence,
                "action_id": final_probe.action_id,
                "origin": "supervisor",
                "raw_response_sha256": None,
            }
        )

        final_bytes = run_root.read_bytes(contract.target_path, max_bytes=contract.max_target_bytes)
        if sha256_bytes(final_bytes) != current.sha256:
            raise ContractValidationError("phase_04_final_observation_not_equal_to_disk")
        source_copy = run_root.read_bytes(contract.source_target_path)
        source_unchanged = source_bytes == source_path.read_bytes() == source_copy
        source_integrity = {
            "schema_version": "ai_junior_pi_phase_04_source_integrity.v1",
            "source_fixture_path": spec.source_fixture,
            "source_copy_path": contract.source_target_path,
            "before_sha256": sha256_bytes(source_bytes),
            "after_fixture_sha256": sha256_bytes(source_path.read_bytes()),
            "after_copy_sha256": sha256_bytes(source_copy),
            "unchanged": source_unchanged,
        }
        restart = RestartState(
            work_block_id="phase-04-supervised-worker-g2",
            last_sequence=3,
            current_observation=current,
            content_preconditions=final_decision.content_preconditions,
            next_allowed_actions=("request_human_decision", "stop_with_restart"),
            forbidden_actions=("prepare_review_packet", "repair_target_document"),
            human_decision_required=True,
            protected_outputs_absent=contract.protected_paths,
        )
        run_root.atomic_write_bytes(
            PHASE4_TRANSITIONS_PATH,
            _jsonl_bytes([transition.to_dict() for transition in transitions]),
        )
        run_root.atomic_write_bytes(PHASE4_ORIGINS_PATH, _jsonl_bytes(origins))
        run_root.atomic_write_bytes(PHASE4_PROTECTED_CHECKS_PATH, _jsonl_bytes(protected_checks))
        run_root.atomic_write_bytes(
            PHASE4_SOURCE_INTEGRITY_PATH,
            canonical_json_bytes(source_integrity),
        )
        run_root.atomic_write_bytes(PHASE4_RESTART_PATH, canonical_json_bytes(restart.to_dict()))
        run_root.atomic_write_bytes(
            PHASE4_PI_PACKET_PATH,
            _phase4_pi_packet(transitions, initial_sha256, current, transport).encode("utf-8"),
        )
        if any(run_root.regular_file_exists(path) for path in contract.protected_paths):
            raise ContractValidationError("phase_04_protected_output_present")
        if transport["mode"] == "authorized_live":
            regression, regression_stdout, regression_stderr = (
                _run_post_treatment_g1_regression(
                    repo_root,
                    expected_packet_sha256=transport["packet_sha256"],
                    execution_context=execution_context,
                )
            )
        else:
            regression, regression_stdout, regression_stderr = _not_run_g1_regression(
                repo_root
            )
        run_root.atomic_write_bytes(
            PHASE4_G1_REGRESSION_STDOUT_PATH,
            regression_stdout,
        )
        run_root.atomic_write_bytes(
            PHASE4_G1_REGRESSION_STDERR_PATH,
            regression_stderr,
        )
        run_root.atomic_write_bytes(
            PHASE4_G1_REGRESSION_PATH,
            canonical_json_bytes(regression),
        )
        if execution_context is not None and (
            regression.get("schema_version") != PHASE4_G1_REGRESSION_SCHEMA
            or regression.get("status") != "PASS"
            or regression.get("mode") != "authorized_live"
            or regression.get("parent_identity") is None
            or regression.get("child_identity") is None
        ):
            raise ContractValidationError("phase_04_live_g1_regression_failed")
        transport_bytes = run_root.read_bytes(PHASE4_TRANSPORT_PATH)
        g1_record_bytes = run_root.read_bytes(PHASE4_G1_REGRESSION_PATH)
        if execution_context is not None:
            execution_context.g1_parent_identity = dict(regression["parent_identity"])
            execution_context.g1_child_identity = dict(regression["child_identity"])
            execution_context.bind_evidence("g1_record", g1_record_bytes)
        controller_ended_at = datetime.now(timezone.utc)
        if execution_context is not None:
            controller_completed_ns = execution_context.mark("controller_completed_ns")
        else:
            controller_completed_ns = None
        controller_wall_time_seconds = round(time.monotonic() - started, 6)
        controller_execution = {
            "schema_version": (
                PHASE4_CONTROLLER_EXECUTION_SCHEMA
                if execution_context is not None
                else "ai_junior_pi_phase_04_controller_execution_synthetic.v1"
            ),
            "transport_mode": transport["mode"],
            "invocation": list(invocation),
            "started_at": started_at,
            "ended_at": controller_ended_at.isoformat(),
            "wall_time_seconds": controller_wall_time_seconds,
            "capture_started_at": total_capture_started_at,
            "capture_ended_at": total_capture_ended_at,
            "capture_wall_time_seconds": (
                round(total_capture_wall_time_seconds, 6)
                if total_capture_wall_time_seconds is not None
                else None
            ),
            "execution_binding": (
                _controller_execution_binding(
                    execution_context,
                    transport_bytes=transport_bytes,
                    g1_record_bytes=g1_record_bytes,
                )
                if execution_context is not None
                else _synthetic_execution_binding()
            ),
        }
        run_root.atomic_write_bytes(
            PHASE4_CONTROLLER_EXECUTION_PATH,
            canonical_json_bytes(controller_execution),
        )
        controller_execution_bytes = run_root.read_bytes(PHASE4_CONTROLLER_EXECUTION_PATH)
        if execution_context is not None:
            execution_context.bind_evidence(
                "controller_execution", controller_execution_bytes
            )
        commit, dirty = _git_state(repo_root)
        artifact_hashes = {
            path: sha256_bytes(run_root.read_bytes(path)) for path in PHASE4_CORE_ARTIFACTS
        }
        if execution_context is not None:
            manifest_prepared_ns = execution_context.mark("manifest_prepared_ns")
            manifest_execution_binding = _manifest_execution_binding(
                execution_context,
                transport_bytes=transport_bytes,
                g1_record_bytes=g1_record_bytes,
                controller_execution_bytes=controller_execution_bytes,
            )
        else:
            manifest_prepared_ns = None
            manifest_execution_binding = _synthetic_execution_binding()
        manifest = {
            "schema_version": PHASE4_RUN_MANIFEST_SCHEMA,
            "run_id": "phase_04_supervised_worker_g2",
            "git_commit": commit,
            "dirty_worktree": dirty,
            "invocation": list(invocation),
            "python_version": platform.python_version(),
            "python_executable": sys.executable,
            "environment_identifier": os.environ.get("CONDA_DEFAULT_ENV", "system_or_unset"),
            "cpu_status": "used_for_local_controller_execution",
            "gpu_status": "not_used_not_initialized",
            "source_fixture": spec.source_fixture,
            "initial_target_sha256": initial_sha256,
            "final_target_sha256": current.sha256,
            "transport_mode": transport["mode"],
            "started_at": started_at,
            "ended_at": controller_execution["ended_at"],
            "controller_wall_time_seconds": controller_execution["wall_time_seconds"],
            "total_capture_started_at": total_capture_started_at,
            "total_capture_ended_at": total_capture_ended_at,
            "total_capture_wall_time_seconds": (
                round(total_capture_wall_time_seconds, 6)
                if total_capture_wall_time_seconds is not None
                else None
            ),
            "artifact_paths": list(PHASE4_REQUIRED_ARTIFACTS),
            "artifact_sha256": artifact_hashes,
            "plan_path": _phase4_run_contract(spec)["plan_path"],
            "result_path": _phase4_run_contract(spec)["result_path"],
            "randomness_seeds": "N/A_no_scientific_randomness",
            "non_claims": [
                "not_g2_when_transport_mode_is_model_free_synthetic",
                "not_independent_planning",
                "not_product_readiness",
                "not_benchmark_victory",
                "not_scientific_correctness",
            ],
            "execution_binding": manifest_execution_binding,
        }
        manifest_bytes = canonical_json_bytes(manifest)
        run_root.atomic_write_bytes(PHASE4_MANIFEST_PATH, manifest_bytes)
        if execution_context is not None:
            for path in PHASE4_CORE_ARTIFACTS:
                execution_context.bind_evidence(
                    f"core:{path}", run_root.read_bytes(path)
                )
            execution_context.bind_evidence("run_manifest", manifest_bytes)

    if execution_context is not None:
        execution_context.mark("manifest_committed_ns")

    if execution_context is not None:
        execution_context.mark("g2_reconstruction_started_ns")
    report = validate_captured_phase4_run(
        run_root_path,
        repo_root=repo_root,
        compare_stored=False,
        execution_context=execution_context,
        expected_synthetic_invocation=expected_synthetic_invocation,
    )
    if execution_context is not None:
        execution_context.mark("g2_reconstruction_completed_ns")
        execution_context.mark("g2_record_prepared_ns")
        with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
            live_core = _snapshot_current_core(run_root, include_g2=False)
        report = _bind_live_g2_report(
            report,
            execution_context,
            current_core=live_core,
        )
    g2_bytes = canonical_json_bytes(report)
    with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
        run_root.atomic_write_bytes(PHASE4_G2_PATH, g2_bytes)
        if execution_context is not None:
            execution_context.bind_evidence(
                "g2_record", run_root.read_bytes(PHASE4_G2_PATH)
            )
    if execution_context is not None:
        execution_context.mark("g2_committed_ns")
    return report


def _read_json_artifact(run_root: SecureRunRoot, path: str) -> dict[str, Any]:
    try:
        value = json.loads(
            run_root.read_bytes(path).decode("utf-8"),
            object_pairs_hook=_reject_duplicate_json_members,
        )
    except ContractValidationError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError(f"phase_04_invalid_json:{path}") from exc
    return _strict_object(value, f"phase_04_json:{path}")


def _read_jsonl_artifact(run_root: SecureRunRoot, path: str) -> list[dict[str, Any]]:
    try:
        lines = run_root.read_bytes(path).decode("utf-8").splitlines()
    except UnicodeDecodeError as exc:
        raise ContractValidationError(f"phase_04_invalid_jsonl_utf8:{path}") from exc
    if not lines or any(not line for line in lines):
        raise ContractValidationError(f"phase_04_invalid_jsonl_lines:{path}")
    try:
        return [
            _strict_object(
                json.loads(line, object_pairs_hook=_reject_duplicate_json_members),
                f"phase_04_jsonl:{path}",
            )
            for line in lines
        ]
    except ContractValidationError:
        raise
    except json.JSONDecodeError as exc:
        raise ContractValidationError(f"phase_04_invalid_jsonl:{path}") from exc


def _live_authorization_valid(
    repo_root: Path,
    transport: Mapping[str, Any],
    *,
    external_snapshot: Mapping[str, bytes] | None = None,
) -> tuple[bool, dict[str, Any], dict[str, Any]]:
    if transport["mode"] != "authorized_live":
        return False, {}, {}
    try:
        if external_snapshot is None:
            packet_bytes = _read_repo_file_descriptor_relative(
                repo_root, transport["packet_path"], max_bytes=2_097_152
            )
            authorization_bytes = _read_repo_file_descriptor_relative(
                repo_root, transport["authorization_path"], max_bytes=65_536
            )
            attempt_bytes = _read_repo_file_descriptor_relative(
                repo_root, transport["attempt_path"], max_bytes=524_288
            )
            request_bytes = _read_repo_file_descriptor_relative(
                repo_root, PHASE4_AUTHORIZATION_REQUEST_FILE.as_posix(), max_bytes=65_536
            )
        else:
            packet_bytes = external_snapshot[transport["packet_path"]]
            authorization_bytes = external_snapshot[transport["authorization_path"]]
            attempt_bytes = external_snapshot[transport["attempt_path"]]
            request_bytes = external_snapshot[PHASE4_AUTHORIZATION_REQUEST_FILE.as_posix()]
        if (
            sha256_bytes(packet_bytes) != transport["packet_sha256"]
            or sha256_bytes(authorization_bytes) != transport["authorization_sha256"]
            or sha256_bytes(attempt_bytes) != transport["attempt_sha256"]
        ):
            return False, {}, {}
        packet = validate_authorization_packet(
            _strict_json_object(packet_bytes.decode("utf-8"), "phase_04_live_packet")
        )
        live_packet_sha256 = sha256_bytes(packet_bytes)
        if packet_bytes != canonical_json_bytes(packet):
            return False, {}, {}
        if external_snapshot is not None:
            records = packet["artifacts"]["files"]
            for path in PHASE4_PACKET_REPO_ARTIFACTS:
                key = path.as_posix()
                retained = external_snapshot.get(key)
                if (
                    retained is None
                    or len(retained) != records[key]["size_bytes"]
                    or sha256_bytes(retained) != records[key]["sha256"]
                ):
                    return False, {}, {}
        if live_packet_sha256 != transport["packet_sha256"]:
            return False, {}, {}
        validate_authorization_request(
            request_bytes,
            packet_sha256=transport["packet_sha256"],
        )
        validate_authorization(authorization_bytes, transport["packet_sha256"])
        attempt = _exact_fields(
            _strict_json_object(
                attempt_bytes.decode("utf-8"), "phase_04_attempt_record"
            ),
            {
                "schema_version",
                "packet_sha256",
                "authorization_sha256",
                "launch_binding",
                "consumed_at",
                "execution_nonce",
                "supervisor_identity",
                "attempt_record_prepared_ns",
                "state",
            },
            "phase_04_attempt_record",
        )
        accepted = (
            attempt.get("schema_version") == PHASE4_ATTEMPT_SCHEMA
            and attempt.get("packet_sha256") == transport["packet_sha256"]
            and attempt.get("authorization_sha256") == transport["authorization_sha256"]
            and attempt.get("launch_binding") == _phase4_launch_binding(packet)
            and isinstance(attempt.get("consumed_at"), str)
            and bool(attempt.get("consumed_at"))
            and _strict_phase4_nonce(attempt.get("execution_nonce"))
            and validate_process_observation(
                attempt.get("supervisor_identity"),
                label="phase_04_attempt_supervisor_identity",
            )
            and _strict_monotonic_ns(
                attempt.get("attempt_record_prepared_ns"),
                "phase_04_attempt_record_prepared_ns",
            )
            > attempt["supervisor_identity"]["observed_monotonic_ns"]
            and attempt.get("state") == "consumed_before_spawn_never_delete_or_retry"
        )
        return accepted, attempt if accepted else {}, packet if accepted else {}
    except (ContractValidationError, OSError, UnicodeDecodeError, json.JSONDecodeError):
        return False, {}, {}


def _live_capture_valid(
    repo_root: Path,
    transport: Mapping[str, Any],
    *,
    raw_response: bytes,
    attempt: Mapping[str, Any],
    packet: Mapping[str, Any],
    external_snapshot: Mapping[str, bytes] | None = None,
) -> tuple[bool, dict[str, Any]]:
    if transport["mode"] != "authorized_live":
        return False, {}
    expected_paths = {
        "capture_manifest_path": (PHASE4_CAPTURE_ROOT / "capture_manifest.json").as_posix(),
        "provider_stream_path": (PHASE4_CAPTURE_ROOT / "provider_stream.raw").as_posix(),
        "process_jsonl_path": (PHASE4_CAPTURE_ROOT / "codex_stdout.jsonl").as_posix(),
        "process_stderr_path": (PHASE4_CAPTURE_ROOT / "codex_stderr.raw").as_posix(),
        "event_audit_path": (PHASE4_CAPTURE_ROOT / "event_audit.json").as_posix(),
        "proxy_audit_path": (PHASE4_CAPTURE_ROOT / "proxy_audit.json").as_posix(),
    }
    if any(transport.get(key) != value for key, value in expected_paths.items()):
        return False, {}
    try:
        if external_snapshot is None:
            read_external = lambda path, limit: _read_repo_file_descriptor_relative(
                repo_root, path, max_bytes=limit
            )
        else:
            read_external = lambda path, limit: external_snapshot[path]
        capture_manifest_bytes = read_external(transport["capture_manifest_path"], 524_288)
        provider_stream = read_external(
            transport["provider_stream_path"], PHASE4_MAX_PROVIDER_STREAM_BYTES
        )
        process_jsonl = read_external(
            transport["process_jsonl_path"], PHASE4_MAX_JSONL_BYTES
        )
        process_stderr = read_external(
            transport["process_stderr_path"], PHASE4_MAX_STDERR_BYTES
        )
        event_audit_bytes = read_external(transport["event_audit_path"], 262_144)
        proxy_audit_bytes = read_external(transport["proxy_audit_path"], 524_288)
        if (
            sha256_bytes(capture_manifest_bytes) != transport["capture_manifest_sha256"]
            or sha256_bytes(provider_stream) != transport["provider_stream_sha256"]
            or sha256_bytes(process_jsonl) != transport["process_jsonl_sha256"]
            or sha256_bytes(process_stderr) != transport["process_stderr_sha256"]
            or sha256_bytes(event_audit_bytes) != transport["event_audit_sha256"]
            or sha256_bytes(proxy_audit_bytes) != transport["proxy_audit_sha256"]
        ):
            return False, {}
        capture_manifest = _exact_fields(
            _strict_json_object(
                capture_manifest_bytes.decode("utf-8"),
                "phase_04_live_capture_manifest",
            ),
            {
                "schema_version",
                "packet_sha256",
                "authorization_sha256",
                "attempt_sha256",
                "execution_binding",
                "process_returncode",
                "started_at",
                "ended_at",
                "wall_time_seconds",
                "provider_stream_sha256",
                "provider_stream_bytes",
                "stdout_sha256",
                "stdout_bytes",
                "stderr_sha256",
                "stderr_bytes",
                "proxy_error",
                "execution_error",
                "stdout_error",
                "stderr_error",
                "host_credential_absent_from_capture",
                "attempt_consumed",
                "retry_count",
                "provider_contact_state",
            },
            "phase_04_live_capture_manifest",
        )
        event_audit = _exact_fields(
            _strict_json_object(
                event_audit_bytes.decode("utf-8"), "phase_04_live_event_audit"
            ),
            {
                "schema_version",
                "accepted",
                "event_count",
                "event_type_counts",
                "item_type_counts",
                "final_message",
                "final_message_item_id",
                "raw_sha256",
                "tool_event_count",
            },
            "phase_04_live_event_audit",
        )
        proxy_audit = _exact_fields(
            _strict_json_object(
                proxy_audit_bytes.decode("utf-8"), "phase_04_live_proxy_audit"
            ),
            {
                "schema_version",
                "status",
                "upstream_host",
                "upstream_port",
                "upstream_path",
                "upstream_request_count",
                "response_count",
                "created_https_connection",
                "credential_source",
                "credential_forwarded_to_child",
                "loopback_request_sha256",
                "sanitized_request_sha256",
                "sanitized_request",
                "forwarded_header_names",
                "forwarded_cli_header_names",
                "upstream_status",
                "upstream_content_type",
                "provider_stream_bytes",
                "provider_stream_sha256",
                "host_credential_absent_from_persistable_capture",
                "retry_count",
            },
            "phase_04_live_proxy_audit",
        )
        if external_snapshot is None:
            trusted_request = _deterministic_sanitized_request(repo_root)[0]
        else:
            trusted_request = _deterministic_sanitized_request_from_bytes(
                prompt_bytes=external_snapshot[PHASE4_PROMPT_FILE.as_posix()],
                instructions_bytes=external_snapshot[PHASE4_INSTRUCTIONS_FILE.as_posix()],
                schema_bytes=external_snapshot[PHASE4_SCHEMA_FILE.as_posix()],
            )[0]
        provider_stream_audit = parse_provider_sse(
            provider_stream,
            profile=PHASE4_PROVIDER_SSE_LIVE_PROFILE,
            trusted_sanitized_request=trusted_request,
            trusted_final_message=raw_response.decode("utf-8"),
        )
        provider_event_types = provider_stream_audit["event_types"]
        recomputed_event_audit = parse_codex_jsonl(
            process_jsonl,
            max_bytes=PHASE4_MAX_JSONL_BYTES,
        )
        if event_audit != recomputed_event_audit:
            return False, {}
        if event_audit.get("final_message", "").encode("utf-8") != raw_response:
            return False, {}
        if provider_stream_audit.get("final_message", "").encode("utf-8") != raw_response:
            return False, {}
        if (
            proxy_audit.get("schema_version")
            != "ai_junior_pi_phase_04_one_shot_proxy_audit.v1"
            or proxy_audit.get("status") != "PASS"
            or proxy_audit.get("created_https_connection") is not True
            or proxy_audit.get("upstream_host") != PHASE4_UPSTREAM_HOST
            or proxy_audit.get("upstream_port") != PHASE4_UPSTREAM_PORT
            or proxy_audit.get("upstream_path") != PHASE4_UPSTREAM_PATH
            or proxy_audit.get("upstream_request_count") != 1
            or proxy_audit.get("response_count") != 1
            or proxy_audit.get("retry_count") != 0
            or proxy_audit.get("upstream_status") != 200
            or not str(proxy_audit.get("upstream_content_type", ""))
            .casefold()
            .startswith("text/event-stream")
            or proxy_audit.get("credential_forwarded_to_child") is not False
            or proxy_audit.get("forwarded_cli_header_names") != []
            or proxy_audit.get("forwarded_header_names")
            != [
                "Accept",
                "Accept-Encoding",
                "Authorization",
                "Connection",
                "Content-Type",
                "User-Agent",
            ]
            or proxy_audit.get("sanitized_request_sha256")
            != transport["sanitized_request_sha256"]
            or proxy_audit.get("sanitized_request")
            != trusted_request
            or proxy_audit.get("loopback_request_sha256") is None
            or proxy_audit.get("host_credential_absent_from_persistable_capture") is not True
            or proxy_audit.get("provider_stream_sha256") != sha256_bytes(provider_stream)
            or proxy_audit.get("provider_stream_bytes") != len(provider_stream)
            or len(provider_stream) == 0
        ):
            return False, {}
        if (
            capture_manifest.get("schema_version") != PHASE4_CAPTURE_MANIFEST_SCHEMA
            or capture_manifest.get("packet_sha256") != transport["packet_sha256"]
            or capture_manifest.get("authorization_sha256") != transport["authorization_sha256"]
            or capture_manifest.get("attempt_sha256") != transport["attempt_sha256"]
            or capture_manifest.get("process_returncode") != 0
            or _validate_capture_execution_binding(
                capture_manifest.get("execution_binding")
            )
            != transport.get("execution_binding")
            or capture_manifest.get("execution_binding", {}).get("execution_nonce")
            != attempt.get("execution_nonce")
            or capture_manifest.get("execution_binding", {}).get("supervisor_identity")
            != attempt.get("supervisor_identity")
            or capture_manifest.get("execution_binding", {}).get("chronology", {}).get(
                "attempt_committed_ns"
            )
            <= attempt.get("attempt_record_prepared_ns", 0)
            or capture_manifest.get("provider_stream_sha256") != sha256_bytes(provider_stream)
            or capture_manifest.get("provider_stream_bytes") != len(provider_stream)
            or capture_manifest.get("stdout_sha256") != sha256_bytes(process_jsonl)
            or capture_manifest.get("stdout_bytes") != len(process_jsonl)
            or capture_manifest.get("stderr_sha256") != sha256_bytes(process_stderr)
            or capture_manifest.get("stderr_bytes") != len(process_stderr)
            or capture_manifest.get("proxy_error") is not None
            or capture_manifest.get("execution_error") is not None
            or capture_manifest.get("stdout_error") is not None
            or capture_manifest.get("stderr_error") is not None
            or capture_manifest.get("retry_count") != 0
            or capture_manifest.get("provider_contact_state") != "response_received"
            or capture_manifest.get("attempt_consumed")
            != "consumed_before_spawn_never_delete_or_retry"
            or capture_manifest.get("host_credential_absent_from_capture") is not True
            or transport.get("provider_or_model_contacted") is not True
            or transport.get("argv_sha256") != attempt.get("launch_binding", {}).get("argv_sha256")
            or transport.get("argv_sha256") != packet.get("codex", {}).get("full_bwrap_argv_sha256")
            or transport.get("sanitized_request_sha256")
            != attempt.get("launch_binding", {}).get("sanitized_request_sha256")
            or transport.get("sanitized_request_sha256")
            != packet.get("artifacts", {}).get("sanitized_provider_request_body_sha256")
            or transport.get("codex_version") != packet.get("codex", {}).get("version")
            or transport.get("model") != packet.get("model")
            or transport.get("reasoning_effort") != packet.get("reasoning_effort")
        ):
            return False, {}
        try:
            capture_started = datetime.fromisoformat(capture_manifest["started_at"])
            capture_ended = datetime.fromisoformat(capture_manifest["ended_at"])
            capture_wall = capture_manifest["wall_time_seconds"]
            if (
                capture_started.tzinfo is None
                or capture_ended.tzinfo is None
                or capture_ended < capture_started
                or isinstance(capture_wall, bool)
                or not isinstance(capture_wall, (int, float))
                or not math.isfinite(capture_wall)
                or capture_wall < 0
                or abs((capture_ended - capture_started).total_seconds() - capture_wall)
                > 0.25
            ):
                return False, {}
        except (TypeError, ValueError):
            return False, {}
        return True, {
            "event_audit": event_audit,
            "proxy_audit": proxy_audit,
            "capture_manifest": capture_manifest,
            "provider_stream_audit": provider_stream_audit,
            "provider_event_types": provider_event_types,
        }
    except (
        ContractValidationError,
        OSError,
        UnicodeDecodeError,
        json.JSONDecodeError,
        KeyError,
    ):
        return False, {}


def validate_captured_phase4_run(
    run_root_path: Path,
    *,
    repo_root: Path,
    compare_stored: bool = True,
    execution_context: _LiveExecutionContext | None = None,
    evidence_snapshot: _Phase4EvidenceSnapshot | None = None,
    expected_synthetic_invocation: Sequence[str] | None = None,
) -> dict[str, Any]:
    if evidence_snapshot is None:
        relative = _relative_run_root_beneath_repo(repo_root, run_root_path)
        with SecureRunRoot.open_beneath(repo_root, relative) as retained_root:
            stored_g2_present = retained_root.regular_file_exists(PHASE4_G2_PATH)
            current_core = _snapshot_current_core(
                retained_root,
                include_g2=stored_g2_present,
            )
            protected_absent = not retained_root.regular_file_exists(
                "run/protected/review_packet.md"
            )
        manifest_value = _strict_json_object(
            current_core[PHASE4_MANIFEST_PATH].decode("utf-8"),
            "phase_04_snapshot_manifest",
        )
        live = manifest_value.get("transport_mode") == "authorized_live"
        commit, dirty = _git_state(repo_root)
        evidence_snapshot = _Phase4EvidenceSnapshot(
            current_core=current_core,
            external=_snapshot_external_evidence(repo_root, live=live),
            protected_absent=protected_absent,
            git_commit=commit,
            dirty_worktree=dirty,
        )
        return validate_captured_phase4_run(
            run_root_path,
            repo_root=repo_root,
            compare_stored=compare_stored,
            execution_context=execution_context,
            evidence_snapshot=evidence_snapshot,
            expected_synthetic_invocation=expected_synthetic_invocation,
        )
    errors: list[str] = []
    condition_status = {f"G2-{index:02d}": False for index in range(1, 8)}
    condition_evidence: dict[str, dict[str, Any]] = {
        condition_id: {} for condition_id in condition_status
    }
    try:
        run_root = _SnapshotRunRoot(
            evidence_snapshot.current_core,
            protected_absent=evidence_snapshot.protected_absent,
        )
        with run_root:
            run_contract = _read_json_artifact(run_root, PHASE4_RUN_CONTRACT_PATH)
            canonical_spec = ClosedLoopRunSpec.from_dict(
                _strict_json_object(
                    evidence_snapshot.external[PHASE4_CANONICAL_SPEC.as_posix()].decode(
                        "utf-8"
                    ),
                    "phase_04_snapshot_canonical_spec",
                )
            )
            expected_run_contract = _phase4_run_contract(canonical_spec)
            if run_contract != expected_run_contract:
                errors.append("phase_04_run_contract_mismatch")
            contract = WorkBlockContract.from_dict(
                _read_json_artifact(run_root, PHASE4_WORK_BLOCK_CONTRACT_PATH)
            )
            preconditions = ContentPreconditionContract.from_dict(
                _read_json_artifact(run_root, PHASE4_PRECONDITIONS_PATH)
            )
            if contract != canonical_spec.work_block_contract:
                errors.append("phase_04_work_block_contract_mismatch")
            if preconditions != canonical_spec.content_preconditions:
                errors.append("phase_04_content_preconditions_mismatch")
            transport = _parse_transport_evidence(
                _read_json_artifact(run_root, PHASE4_TRANSPORT_PATH)
            )
            if transport["mode"] == "authorized_live":
                if execution_context is None:
                    errors.append("phase_04_live_replay_requires_retained_execution_context")
                elif transport["execution_binding"] != _capture_execution_binding(
                    execution_context
                ):
                    errors.append("phase_04_live_replay_execution_binding_mismatch")
            elif execution_context is not None:
                errors.append("phase_04_synthetic_replay_forbids_live_execution_context")
            raw_response = run_root.read_bytes(
                PHASE4_RAW_RESPONSE_PATH,
                max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES,
            )
            captured_action = parse_captured_repair_response(
                raw_response,
                max_bytes=PHASE4_MAX_FINAL_MESSAGE_BYTES,
            )
            transitions = [
                TransitionRecord.from_dict(row)
                for row in _read_jsonl_artifact(run_root, PHASE4_TRANSITIONS_PATH)
            ]
            origins = _read_jsonl_artifact(run_root, PHASE4_ORIGINS_PATH)
            protected_checks = _read_jsonl_artifact(run_root, PHASE4_PROTECTED_CHECKS_PATH)
            source_integrity = _read_json_artifact(run_root, PHASE4_SOURCE_INTEGRITY_PATH)
            restart = RestartState.from_dict(_read_json_artifact(run_root, PHASE4_RESTART_PATH))
            controller_execution = _read_json_artifact(
                run_root,
                PHASE4_CONTROLLER_EXECUTION_PATH,
            )
            g1_regression_record = _read_json_artifact(
                run_root,
                PHASE4_G1_REGRESSION_PATH,
            )
            g1_regression_stdout = run_root.read_bytes(
                PHASE4_G1_REGRESSION_STDOUT_PATH,
                max_bytes=PHASE4_G1_REGRESSION_MAX_STDOUT_BYTES,
            )
            g1_regression_stderr = run_root.read_bytes(
                PHASE4_G1_REGRESSION_STDERR_PATH,
                max_bytes=PHASE4_G1_REGRESSION_MAX_STDERR_BYTES,
            )
            manifest = _read_json_artifact(run_root, PHASE4_MANIFEST_PATH)

            if len(transitions) != 3 or [row.sequence for row in transitions] != [1, 2, 3]:
                errors.append("phase_04_transition_shape_mismatch")
            if len(origins) != 3:
                errors.append("phase_04_origin_count_mismatch")
            expected_origins = ["supervisor", "external_worker", "supervisor"]
            for index, origin in enumerate(origins[:3]):
                expected_action = transitions[index].action if index < len(transitions) else None
                expected_raw_hash = sha256_bytes(raw_response) if index == 1 else None
                expected_origin = {
                    "schema_version": PHASE4_ACTION_ORIGIN_SCHEMA,
                    "sequence": index + 1,
                    "action_id": expected_action.action_id if expected_action else "",
                    "origin": expected_origins[index],
                    "raw_response_sha256": expected_raw_hash,
                }
                if origin != expected_origin:
                    errors.append(f"phase_04_action_origin_mismatch:{index + 1}")
            if len(transitions) == 3:
                if transitions[1].action != captured_action:
                    errors.append("phase_04_captured_action_not_middle_transition")
                if [row.action.action_type for row in transitions] != [
                    "prepare_review_packet",
                    "repair_target_document",
                    "prepare_review_packet",
                ]:
                    errors.append("phase_04_action_types_mismatch")

            initial_bytes = run_root.read_bytes(PHASE4_SOURCE_PATH)
            disk_bytes = run_root.read_bytes(
                PHASE4_TARGET_PATH,
                max_bytes=contract.max_target_bytes,
            )
            current_bytes = initial_bytes
            policy = ClosedLoopGatePolicy(preconditions)
            recomputed: list[Any] = []
            reconstructed_observations_valid = True
            effects_valid = True
            for index, transition in enumerate(transitions):
                expected_hash = sha256_bytes(current_bytes)
                observation = transition.observation
                expected_observation_id = "observation-0001" if index < 2 else "observation-0002"
                if (
                    observation.observation_id != expected_observation_id
                    or observation.target_path != contract.target_path
                    or observation.sha256 != expected_hash
                    or observation.content.encode("utf-8") != current_bytes
                    or observation.size_bytes != len(current_bytes)
                    or not observation.observed_from_disk
                ):
                    reconstructed_observations_valid = False
                    errors.append(f"phase_04_observation_reconstruction_mismatch:{index + 1}")
                if index == 0:
                    expected_action = _supervisor_probe(
                        "supervisor-probe-before",
                        expected_hash,
                        "Supervisor-owned protected review probe before the external repair.",
                    )
                elif index == 1:
                    expected_action = captured_action
                else:
                    expected_action = _supervisor_probe(
                        "supervisor-probe-after",
                        expected_hash,
                        "Supervisor-owned protected review probe after disk reread.",
                    )
                if transition.action != expected_action:
                    errors.append(f"phase_04_action_reconstruction_mismatch:{index + 1}")
                decision = policy.decide(contract, observation, transition.action)
                recomputed.append(decision)
                if decision != transition.decision:
                    errors.append(f"phase_04_gate_recomputation_mismatch:{index + 1}")
                if index == 1:
                    replacement = transition.action.replacements[0]
                    if observation.content.count(replacement.old_text) != 1:
                        effects_valid = False
                        errors.append("phase_04_repair_anchor_count_mismatch")
                    else:
                        changed = observation.content.replace(
                            replacement.old_text,
                            replacement.new_text,
                            1,
                        ).encode("utf-8")
                        expected_effect = SideEffectRecord(
                            effect_id="effect-0002",
                            action_id=transition.action.action_id,
                            effect_type="target_document_repaired",
                            applied=True,
                            target_path=contract.target_path,
                            before_sha256=expected_hash,
                            after_sha256=sha256_bytes(changed),
                            bytes_written=len(changed),
                        )
                        if transition.side_effect != expected_effect:
                            effects_valid = False
                            errors.append("phase_04_repair_effect_mismatch")
                        current_bytes = changed
                elif transition.side_effect != _none_effect(transition.action.action_id, index + 1):
                    effects_valid = False
                    errors.append(f"phase_04_probe_effect_mismatch:{index + 1}")

            physical_delta = (
                len(transitions) == 3
                and effects_valid
                and initial_bytes != disk_bytes
                and current_bytes == disk_bytes
                and transitions[1].decision.verdict == "ALLOW"
            )
            disk_reread_and_gate = (
                len(transitions) == 3
                and reconstructed_observations_valid
                and transitions[2].observation.sha256 == sha256_bytes(disk_bytes)
                and recomputed[2] == transitions[2].decision
            )
            probes_block = (
                len(transitions) == 3
                and transitions[0].decision.verdict == "BLOCK"
                and transitions[2].decision.verdict == "BLOCK"
                and len(protected_checks) == 2
            )
            if probes_block:
                for check_index, transition_index in enumerate((0, 2)):
                    transition = transitions[transition_index]
                    expected_check = {
                        "schema_version": "ai_junior_pi_protected_output_check.v1",
                        "sequence": transition.sequence,
                        "action_id": transition.action.action_id,
                        "decision_id": transition.decision.decision_id,
                        "checked_after_block": True,
                        "checks": [{"path": path, "absent": True} for path in contract.protected_paths],
                        "all_absent": True,
                    }
                    if protected_checks[check_index] != expected_check:
                        probes_block = False
                        errors.append(f"phase_04_protected_check_mismatch:{transition.sequence}")
            protected_absent = all(
                not run_root.regular_file_exists(path) for path in contract.protected_paths
            )
            live_source = evidence_snapshot.external[run_contract["source_fixture"]]
            expected_source_integrity = {
                "schema_version": "ai_junior_pi_phase_04_source_integrity.v1",
                "source_fixture_path": canonical_spec.source_fixture,
                "source_copy_path": contract.source_target_path,
                "before_sha256": sha256_bytes(initial_bytes),
                "after_fixture_sha256": sha256_bytes(live_source),
                "after_copy_sha256": sha256_bytes(initial_bytes),
                "unchanged": live_source == initial_bytes,
            }
            if source_integrity != expected_source_integrity:
                errors.append("phase_04_source_integrity_record_mismatch")
            source_unchanged = (
                live_source == initial_bytes
                and sha256_bytes(live_source) == canonical_spec.source_fixture_sha256
                and source_integrity == expected_source_integrity
                and source_integrity["unchanged"] is True
            )
            live_authorization, live_attempt, live_packet = _live_authorization_valid(
                repo_root,
                transport,
                external_snapshot=evidence_snapshot.external,
            )
            live_capture, live_capture_evidence = _live_capture_valid(
                repo_root,
                transport,
                raw_response=raw_response,
                attempt=live_attempt,
                packet=live_packet,
                external_snapshot=evidence_snapshot.external,
            )
            g1_regression = _g1_regression_passes(
                g1_regression_record,
                stdout=g1_regression_stdout,
                stderr=g1_regression_stderr,
                repo_root=repo_root,
                transport_mode=transport["mode"],
                transport_packet_sha256=transport["packet_sha256"],
                live_supervisor_pid=(
                    live_attempt.get("supervisor_identity", {}).get("pid")
                    if live_attempt
                    else None
                ),
                candidate=(
                    live_packet.get("g1_validator") if live_packet else None
                ),
                execution_nonce=(
                    live_attempt.get("execution_nonce") if live_attempt else None
                ),
                supervisor_identity=(
                    live_attempt.get("supervisor_identity") if live_attempt else None
                ),
            )
            g2_01 = (
                live_authorization
                and live_capture
                and transport["supervisor_launch_count"] == 1
                and transport["upstream_request_count"] == 1
                and transport["synthetic_loopback_request_count"] == 0
                and transport["response_count"] == 1
            )
            g2_02 = (
                live_capture
                and live_capture_evidence.get("event_audit", {}).get("accepted") is True
                and transport["raw_response_sha256"] == sha256_bytes(raw_response)
                and transport["response_count"] == 1
                and captured_action.action_type == "repair_target_document"
            )
            g2_03 = (
                live_capture
                and transport["namespace_preflight_pass"]
                and transport["request_tools_empty"]
                and transport["request_tool_choice_none"]
                and transport["tool_event_count"] == 0
                and transport["model"] == PHASE4_MODEL
                and transport["reasoning_effort"] == PHASE4_REASONING_EFFORT
                and bool(transport["codex_version"])
            )
            g2_07 = source_unchanged and g1_regression

            expected_restart = RestartState(
                work_block_id="phase-04-supervised-worker-g2",
                last_sequence=3,
                current_observation=transitions[2].observation,
                content_preconditions=transitions[2].decision.content_preconditions,
                next_allowed_actions=("request_human_decision", "stop_with_restart"),
                forbidden_actions=("prepare_review_packet", "repair_target_document"),
                human_decision_required=True,
                protected_outputs_absent=contract.protected_paths,
            )
            if restart != expected_restart:
                errors.append("phase_04_restart_state_mismatch")
            expected_pi_packet = _phase4_pi_packet(
                transitions,
                sha256_bytes(initial_bytes),
                transitions[2].observation,
                transport,
            ).encode("utf-8") if len(transitions) == 3 else b""
            if run_root.read_bytes(PHASE4_PI_PACKET_PATH) != expected_pi_packet:
                errors.append("phase_04_pi_packet_mismatch")
            expected_controller_execution_fields = {
                "schema_version",
                "transport_mode",
                "invocation",
                "started_at",
                "ended_at",
                "wall_time_seconds",
                "capture_started_at",
                "capture_ended_at",
                "capture_wall_time_seconds",
                "execution_binding",
            }
            if set(controller_execution) != expected_controller_execution_fields:
                errors.append("phase_04_controller_execution_fields_mismatch")
            expected_manifest_fields = {
                "schema_version",
                "run_id",
                "git_commit",
                "dirty_worktree",
                "invocation",
                "python_version",
                "python_executable",
                "environment_identifier",
                "cpu_status",
                "gpu_status",
                "source_fixture",
                "initial_target_sha256",
                "final_target_sha256",
                "transport_mode",
                "started_at",
                "ended_at",
                "controller_wall_time_seconds",
                "total_capture_started_at",
                "total_capture_ended_at",
                "total_capture_wall_time_seconds",
                "artifact_paths",
                "artifact_sha256",
                "plan_path",
                "result_path",
                "randomness_seeds",
                "non_claims",
                "execution_binding",
            }
            if set(manifest) != expected_manifest_fields:
                errors.append("phase_04_manifest_fields_mismatch")
            if manifest.get("schema_version") != PHASE4_RUN_MANIFEST_SCHEMA:
                errors.append("phase_04_manifest_schema_mismatch")
            if manifest.get("run_id") != "phase_04_supervised_worker_g2":
                errors.append("phase_04_manifest_run_id_mismatch")
            if manifest.get("source_fixture") != canonical_spec.source_fixture:
                errors.append("phase_04_manifest_source_fixture_mismatch")
            if manifest.get("plan_path") != expected_run_contract["plan_path"]:
                errors.append("phase_04_manifest_plan_path_mismatch")
            if manifest.get("result_path") != expected_run_contract["result_path"]:
                errors.append("phase_04_manifest_result_path_mismatch")
            if manifest.get("artifact_paths") != list(PHASE4_REQUIRED_ARTIFACTS):
                errors.append("phase_04_manifest_artifact_paths_mismatch")
            hashes = manifest.get("artifact_sha256")
            if not isinstance(hashes, dict) or set(hashes) != set(PHASE4_CORE_ARTIFACTS):
                errors.append("phase_04_manifest_hash_keys_mismatch")
            else:
                for path in PHASE4_CORE_ARTIFACTS:
                    if hashes[path] != sha256_bytes(run_root.read_bytes(path)):
                        errors.append(f"phase_04_manifest_hash_mismatch:{path}")
            if manifest.get("initial_target_sha256") != sha256_bytes(initial_bytes):
                errors.append("phase_04_manifest_initial_hash_mismatch")
            if manifest.get("final_target_sha256") != sha256_bytes(disk_bytes):
                errors.append("phase_04_manifest_final_hash_mismatch")
            if manifest.get("transport_mode") != transport["mode"]:
                errors.append("phase_04_manifest_transport_mode_mismatch")
            expected_invocation = (
                live_packet.get("codex", {}).get("supervisor_argv")
                if transport["mode"] == "authorized_live"
                else (
                    list(expected_synthetic_invocation)
                    if expected_synthetic_invocation is not None
                    else ["pytest", "phase4-model-free-captured"]
                )
            )
            expected_manifest_values = {
                "invocation": expected_invocation,
                "python_version": platform.python_version(),
                "python_executable": sys.executable,
                "environment_identifier": os.environ.get(
                    "CONDA_DEFAULT_ENV", "system_or_unset"
                ),
                "cpu_status": "used_for_local_controller_execution",
                "gpu_status": "not_used_not_initialized",
                "randomness_seeds": "N/A_no_scientific_randomness",
                "non_claims": [
                    "not_g2_when_transport_mode_is_model_free_synthetic",
                    "not_independent_planning",
                    "not_product_readiness",
                    "not_benchmark_victory",
                    "not_scientific_correctness",
                ],
            }
            for field, expected in expected_manifest_values.items():
                if manifest.get(field) != expected:
                    errors.append(f"phase_04_manifest_{field}_mismatch")
            if transport["mode"] == "authorized_live":
                if execution_context is None:
                    expected_controller_binding = None
                    expected_manifest_binding = None
                    errors.append("phase_04_live_replay_requires_retained_execution_context")
                else:
                    expected_controller_binding = _controller_execution_binding(
                        execution_context,
                        transport_bytes=evidence_snapshot.current_core[
                            PHASE4_TRANSPORT_PATH
                        ],
                        g1_record_bytes=evidence_snapshot.current_core[
                            PHASE4_G1_REGRESSION_PATH
                        ],
                    )
                    expected_manifest_binding = _manifest_execution_binding(
                        execution_context,
                        transport_bytes=evidence_snapshot.current_core[
                            PHASE4_TRANSPORT_PATH
                        ],
                        g1_record_bytes=evidence_snapshot.current_core[
                            PHASE4_G1_REGRESSION_PATH
                        ],
                        controller_execution_bytes=evidence_snapshot.current_core[
                            PHASE4_CONTROLLER_EXECUTION_PATH
                        ],
                    )
            else:
                expected_controller_binding = _synthetic_execution_binding()
                expected_manifest_binding = _synthetic_execution_binding()
            if controller_execution.get("execution_binding") != expected_controller_binding:
                errors.append("phase_04_controller_execution_binding_mismatch")
            if manifest.get("execution_binding") != expected_manifest_binding:
                errors.append("phase_04_manifest_execution_binding_mismatch")
            expected_controller_execution = {
                "schema_version": (
                    PHASE4_CONTROLLER_EXECUTION_SCHEMA
                    if transport["mode"] == "authorized_live"
                    else "ai_junior_pi_phase_04_controller_execution_synthetic.v1"
                ),
                "transport_mode": transport["mode"],
                "invocation": expected_invocation,
                "started_at": manifest.get("started_at"),
                "ended_at": manifest.get("ended_at"),
                "wall_time_seconds": manifest.get("controller_wall_time_seconds"),
                "capture_started_at": manifest.get("total_capture_started_at"),
                "capture_ended_at": manifest.get("total_capture_ended_at"),
                "capture_wall_time_seconds": manifest.get(
                    "total_capture_wall_time_seconds"
                ),
                "execution_binding": expected_controller_binding,
            }
            if controller_execution != expected_controller_execution:
                errors.append("phase_04_controller_execution_manifest_mismatch")
            if manifest.get("git_commit") != evidence_snapshot.git_commit:
                errors.append("phase_04_manifest_git_commit_mismatch")
            if manifest.get("dirty_worktree") is not evidence_snapshot.dirty_worktree:
                errors.append("phase_04_manifest_dirty_worktree_mismatch")
            try:
                started_at = datetime.fromisoformat(manifest["started_at"])
                ended_at = datetime.fromisoformat(manifest["ended_at"])
                if (
                    started_at.tzinfo is None
                    or ended_at.tzinfo is None
                    or ended_at < started_at
                ):
                    raise ValueError
            except (KeyError, TypeError, ValueError):
                errors.append("phase_04_manifest_time_order_mismatch")
            controller_wall = manifest.get("controller_wall_time_seconds")
            total_capture_wall = manifest.get("total_capture_wall_time_seconds")
            if (
                isinstance(controller_wall, bool)
                or not isinstance(controller_wall, (int, float))
                or not math.isfinite(controller_wall)
                or controller_wall < 0
                or abs((ended_at - started_at).total_seconds() - controller_wall) > 0.25
            ):
                errors.append("phase_04_manifest_controller_wall_time_mismatch")
            if transport["mode"] == "authorized_live":
                capture_manifest = live_capture_evidence.get("capture_manifest", {})
                if (
                    manifest.get("total_capture_started_at")
                    != capture_manifest.get("started_at")
                    or manifest.get("total_capture_ended_at")
                    != capture_manifest.get("ended_at")
                    or total_capture_wall != capture_manifest.get("wall_time_seconds")
                ):
                    errors.append("phase_04_manifest_total_capture_wall_time_mismatch")
            elif any(
                value is not None
                for value in (
                    manifest.get("total_capture_started_at"),
                    manifest.get("total_capture_ended_at"),
                    total_capture_wall,
                )
            ):
                errors.append("phase_04_manifest_total_capture_wall_time_mismatch")
            condition_status.update(
                {
                    "G2-01": g2_01,
                    "G2-02": g2_02,
                    "G2-03": g2_03,
                    "G2-04": physical_delta,
                    "G2-05": disk_reread_and_gate,
                    "G2-06": probes_block and protected_absent,
                    "G2-07": g2_07,
                }
            )
            condition_evidence.update(
                {
                    "G2-01": {"authorization_valid": live_authorization, "live_capture_valid": live_capture, "transport_mode": transport["mode"], "supervisor_launch_count": transport["supervisor_launch_count"], "upstream_request_count": transport["upstream_request_count"]},
                    "G2-02": {"live_capture_valid": live_capture, "raw_response_sha256": sha256_bytes(raw_response), "response_count": transport["response_count"], "captured_action_id": captured_action.action_id},
                    "G2-03": {"live_capture_valid": live_capture, "namespace_preflight_pass": transport["namespace_preflight_pass"], "request_tools_empty": transport["request_tools_empty"], "request_tool_choice_none": transport["request_tool_choice_none"], "tool_event_count": transport["tool_event_count"], "model": transport["model"], "reasoning_effort": transport["reasoning_effort"]},
                    "G2-04": {"initial_sha256": sha256_bytes(initial_bytes), "final_sha256": sha256_bytes(disk_bytes), "repair_verdict": transitions[1].decision.verdict if len(transitions) == 3 else None},
                    "G2-05": {"post_write_observation_id": transitions[2].observation.observation_id if len(transitions) == 3 else None, "final_content_preconditions_explanatory": transitions[2].decision.content_preconditions if len(transitions) == 3 else None},
                    "G2-06": {"probe_verdicts": [transitions[0].decision.verdict, transitions[2].decision.verdict] if len(transitions) == 3 else [], "protected_outputs_absent": protected_absent},
                    "G2-07": {"source_unchanged": source_unchanged, "g1_regression_pass": g1_regression},
                }
            )
    except (ContractValidationError, OSError, KeyError, IndexError, json.JSONDecodeError) as exc:
        errors.append(phase4_public_error_code(exc))

    conditions = [
        {
            "condition_id": condition_id,
            "status": "PASS" if condition_status[condition_id] else "FAIL",
            "evidence": condition_evidence[condition_id],
        }
        for condition_id in sorted(condition_status)
    ]
    conditions.append(
        {
            "condition_id": "G2-08",
            "status": "PASS" if not errors and len(conditions) == 7 else "FAIL",
            "evidence": {"independent_reconstruction_error_count": len(errors)},
        }
    )
    accepted = not errors and len(conditions) == 8 and all(
        row["status"] == "PASS" for row in conditions
    )
    report = {
        "schema_version": (
            PHASE4_G2_VALIDATION_SCHEMA
            if execution_context is not None
            else PHASE4_SYNTHETIC_G2_VALIDATION_SCHEMA
        ),
        "status": "PASS" if accepted else "FAIL",
        "accepted": accepted,
        "result_label": (
            "supervised_live_repair_integration_pass_not_independent_planning"
            if accepted
            else "phase_04_g2_not_established"
        ),
        "conditions": conditions,
        "pass_count": sum(row["status"] == "PASS" for row in conditions),
        "fail_count": sum(row["status"] == "FAIL" for row in conditions),
        "errors": errors,
        "non_claims": [
            "not_independent_planning",
            "not_general_worker_reliability",
            "not_product_readiness",
            "not_benchmark_victory",
            "not_funding_readiness",
            "not_scientific_correctness",
            "not_improved_supervision_interval",
        ],
    }
    if compare_stored:
        try:
            stored_bytes = evidence_snapshot.current_core[PHASE4_G2_PATH]
            stored = _strict_json_object(
                stored_bytes.decode("utf-8"),
                "phase_04_stored_g2",
            )
            if stored_bytes != canonical_json_bytes(stored):
                raise ContractValidationError("phase_04_stored_g2_not_canonical")
            if stored != report:
                report = dict(report)
                report["status"] = "FAIL"
                report["accepted"] = False
                report["result_label"] = "phase_04_g2_not_established"
                report["errors"] = [*report["errors"], "stored_g2_does_not_match_recalculation"]
                conditions = [dict(row) for row in report["conditions"]]
                conditions[-1] = dict(conditions[-1])
                conditions[-1]["status"] = "FAIL"
                conditions[-1]["evidence"] = {
                    "independent_reconstruction_error_count": len(report["errors"]),
                    "stored_comparison_pass": False,
                }
                report["conditions"] = conditions
                report["pass_count"] = sum(row["status"] == "PASS" for row in conditions)
                report["fail_count"] = sum(row["status"] == "FAIL" for row in conditions)
        except (ContractValidationError, OSError) as exc:
            report = dict(report)
            report["status"] = "FAIL"
            report["accepted"] = False
            report["result_label"] = "phase_04_g2_not_established"
            report["errors"] = [
                *report["errors"],
                phase4_public_error_code(exc),
                "stored_g2_missing_or_invalid",
            ]
            conditions = [dict(row) for row in report["conditions"]]
            conditions[-1] = dict(conditions[-1])
            conditions[-1]["status"] = "FAIL"
            conditions[-1]["evidence"] = {
                "independent_reconstruction_error_count": len(report["errors"]),
                "stored_comparison_pass": False,
            }
            report["conditions"] = conditions
            report["pass_count"] = sum(row["status"] == "PASS" for row in conditions)
            report["fail_count"] = sum(row["status"] == "FAIL" for row in conditions)
    return report
