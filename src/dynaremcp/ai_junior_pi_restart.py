from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import re
import secrets
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from dynaremcp.ai_junior_pi_adapters import SecureRunRoot
from dynaremcp.ai_junior_pi_contracts import (
    ContentPreconditionContract,
    ContractValidationError,
    Observation,
    RestartState,
    TransitionRecord,
    WorkBlockContract,
)
from dynaremcp.ai_junior_pi_controller import (
    CONTRACT_PATH,
    MANIFEST_PATH,
    PI_PACKET_PATH,
    PRECONDITIONS_PATH,
    PROTECTED_CHECKS_PATH,
    PROVISIONAL_G1_PATH,
    RESTART_PATH,
    RUN_SPEC_PATH,
    SOURCE_INTEGRITY_PATH,
    TRANSITIONS_PATH,
    ClosedLoopGatePolicy,
    ClosedLoopRunSpec,
    _canonical_json_bytes,
    _git_state,
    _read_json,
    _read_jsonl,
    _relative_run_root_beneath_repo,
    validate_closed_loop_run,
)
from dynaremcp.ai_junior_pi_validation import evaluate_content_preconditions


CHILD_REPORT_SCHEMA = "ai_junior_pi_restart_child_report.v1"
FRESH_PROCESS_EVIDENCE_SCHEMA = "ai_junior_pi_fresh_process_restart_evidence.v1"
PHASE_03_MANIFEST_SCHEMA = "ai_junior_pi_phase_03_restart_manifest.v1"
FINAL_G1_SCHEMA = "ai_junior_pi_final_g1_validation.v1"

FRESH_PROCESS_EVIDENCE_PATH = "run/controller/fresh_process_restart_evidence.json"
PHASE_03_MANIFEST_PATH = "run/controller/phase_03_restart_evidence_manifest.json"
FINAL_G1_PATH = "run/controller/final_g1_validation.json"

PHASE_03_PLAN_PATH = (
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "subplans/phase_03_g1_restart_and_negative_controls.md"
)
PHASE_03_RESULT_PATH = (
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "results/phase_03_result.md"
)
CLI_MODULE = "dynaremcp.ai_junior_pi_closed_loop_cli"
NON_CLAIMS = (
    "not_g2_or_live_product_evidence",
    "not_product_readiness",
    "not_benchmark_victory",
    "not_funding_readiness",
    "not_scientific_correctness",
    "not_hostile_local_process_security",
)

PHASE_02_RUN_HASH_PATHS = (
    MANIFEST_PATH,
    RUN_SPEC_PATH,
    CONTRACT_PATH,
    PRECONDITIONS_PATH,
    "run/source/original.md",
    "run/workspace/target.md",
    TRANSITIONS_PATH,
    PROTECTED_CHECKS_PATH,
    SOURCE_INTEGRITY_PATH,
    PI_PACKET_PATH,
    RESTART_PATH,
    PROVISIONAL_G1_PATH,
)

_NONCE_RE = re.compile(r"[0-9a-f]{64}\Z")
_FORBIDDEN_CERTIFICATION_KEYS = frozenset(
    {"accepted", "fresh_process", "verdict", "authorized", "authorization", "approval"}
)

CHILD_REPORT_FIELDS = frozenset(
    {
        "schema_version",
        "nonce",
        "child_pid",
        "child_ppid",
        "python_executable",
        "started_at",
        "ended_at",
        "phase_02_hashes",
        "phase_02_validation_report_sha256",
        "target_sha256",
        "target_size_bytes",
        "content_evaluation_sha256",
        "protected_gate_decision_sha256",
        "restart_boundary_sha256",
        "final_action_id",
        "protected_paths_absent",
    }
)

EVIDENCE_FIELDS = frozenset(
    {
        "schema_version",
        "nonce",
        "supervisor_pid",
        "popen_pid",
        "supervisor_python_executable",
        "git_commit",
        "dirty_worktree",
        "python_version",
        "environment_identifier",
        "supervisor_argv",
        "child_argv",
        "child_exit_code",
        "child_stdout",
        "child_stdout_sha256",
        "child_stderr",
        "child_stderr_sha256",
        "started_at",
        "ended_at",
        "wall_time_seconds",
        "pre_launch_phase_02_hashes",
        "child_report",
        "post_exit_phase_02_hashes",
    }
)

MANIFEST_FIELDS = frozenset(
    {
        "schema_version",
        "git_commit",
        "dirty_worktree",
        "supervisor_argv",
        "child_argv",
        "supervisor_pid",
        "popen_pid",
        "python_version",
        "python_executable",
        "environment_identifier",
        "cpu_status",
        "gpu_status",
        "nonce_policy",
        "started_at",
        "ended_at",
        "wall_time_seconds",
        "phase_02_post_exit_hashes",
        "evidence_path",
        "evidence_sha256",
        "final_g1_path",
        "plan_path",
        "result_path",
        "non_claims",
        "trust_boundary",
    }
)


def _exact_fields(value: Any, expected: frozenset[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ContractValidationError(f"{label}_must_be_object")
    missing = sorted(expected - set(value))
    unknown = sorted(set(value) - expected)
    if missing:
        raise ContractValidationError(f"{label}_missing_fields:{','.join(missing)}")
    if unknown:
        raise ContractValidationError(f"{label}_unknown_fields:{','.join(unknown)}")
    return value


def _forbidden_certification_paths(value: Any, path: str = "$") -> list[str]:
    findings: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            if isinstance(key, str) and key.casefold() in _FORBIDDEN_CERTIFICATION_KEYS:
                findings.append(f"{path}.{key}")
            findings.extend(_forbidden_certification_paths(child, f"{path}.{key}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            findings.extend(_forbidden_certification_paths(child, f"{path}[{index}]"))
    return findings


def _strict_string(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value:
        raise ContractValidationError(f"{label}_must_be_non_empty_string")
    return value


def _strict_int(value: Any, label: str, *, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ContractValidationError(f"{label}_must_be_integer_at_least_{minimum}")
    return value


def _strict_string_list(value: Any, label: str) -> list[str]:
    if (
        not isinstance(value, list)
        or not value
        or any(not isinstance(item, str) or not item for item in value)
    ):
        raise ContractValidationError(f"{label}_must_be_non_empty_string_array")
    return list(value)


def _strict_hash_map(value: Any, label: str) -> dict[str, str]:
    if not isinstance(value, dict) or not value:
        raise ContractValidationError(f"{label}_must_be_non_empty_object")
    result: dict[str, str] = {}
    for key, digest in value.items():
        if not isinstance(key, str) or not key:
            raise ContractValidationError(f"{label}_bad_key")
        if not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
            raise ContractValidationError(f"{label}_bad_sha256:{key}")
        result[key] = digest
    return result


def _strict_sha256(value: Any, label: str) -> str:
    if not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise ContractValidationError(f"{label}_must_be_sha256")
    return value


def _strict_utc_datetime(value: Any, label: str) -> datetime:
    if not isinstance(value, str) or not value:
        raise ContractValidationError(f"{label}_must_be_non_empty_string")
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError as exc:
        raise ContractValidationError(f"{label}_must_be_iso_datetime") from exc
    if parsed.tzinfo is None or parsed.utcoffset() != timezone.utc.utcoffset(parsed):
        raise ContractValidationError(f"{label}_must_be_utc_datetime")
    return parsed


def _strict_nonnegative_number(value: Any, label: str) -> float:
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value < 0
    ):
        raise ContractValidationError(f"{label}_must_be_finite_nonnegative_number")
    return float(value)


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _json_sha256(value: Mapping[str, Any]) -> str:
    return _sha256(_canonical_json_bytes(value))


def _phase_02_hashes(repo_root: Path, run_root_path: Path) -> dict[str, str]:
    relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
    with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
        persisted_spec = ClosedLoopRunSpec.from_dict(_read_json(run_root, RUN_SPEC_PATH))
        hashes = {
            f"run:{path}": _sha256(run_root.read_bytes(path))
            for path in PHASE_02_RUN_HASH_PATHS
        }
    with SecureRunRoot(repo_root) as repository:
        hashes[f"repo:{persisted_spec.spec_path}"] = _sha256(
            repository.read_bytes(persisted_spec.spec_path)
        )
        hashes[f"repo:{persisted_spec.source_fixture}"] = _sha256(
            repository.read_bytes(persisted_spec.source_fixture)
        )
    return dict(sorted(hashes.items()))


def _restart_recomputation(repo_root: Path, run_root_path: Path) -> dict[str, Any]:
    phase_02_validation = validate_closed_loop_run(run_root_path, repo_root=repo_root)
    if (
        phase_02_validation.get("status") != "PASS"
        or phase_02_validation.get("pass_count") != 7
        or phase_02_validation.get("fail_count") != 1
        or phase_02_validation.get("errors") != []
    ):
        raise ContractValidationError("phase_02_validation_not_accepted_for_restart")

    relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
    with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
        persisted_spec = ClosedLoopRunSpec.from_dict(_read_json(run_root, RUN_SPEC_PATH))
        contract = WorkBlockContract.from_dict(_read_json(run_root, CONTRACT_PATH))
        preconditions = ContentPreconditionContract.from_dict(
            _read_json(run_root, PRECONDITIONS_PATH)
        )
        transitions = [
            TransitionRecord.from_dict(row) for row in _read_jsonl(run_root, TRANSITIONS_PATH)
        ]
        restart = RestartState.from_dict(_read_json(run_root, RESTART_PATH))
        target_bytes = run_root.read_bytes(
            contract.target_path,
            max_bytes=contract.max_target_bytes,
        )
        try:
            target_content = target_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ContractValidationError("restart_target_not_utf8") from exc
        disk_observation = Observation(
            observation_id=restart.current_observation.observation_id,
            target_path=contract.target_path,
            sha256=_sha256(target_bytes),
            size_bytes=len(target_bytes),
            content=target_content,
            observed_from_disk=True,
        )
        if disk_observation != restart.current_observation:
            raise ContractValidationError("restart_observation_does_not_equal_live_disk")

        content_status, content_rows = evaluate_content_preconditions(
            preconditions,
            disk_observation,
        )
        if content_status != "PASS":
            raise ContractValidationError("restart_content_preconditions_not_pass")

        policy = ClosedLoopGatePolicy(preconditions)
        recomputed_decisions = [
            policy.decide(contract, transition.observation, transition.action)
            for transition in transitions
        ]
        final_action = transitions[-1].action
        final_decision = recomputed_decisions[-1]
        if final_action != persisted_spec.actions[-1]:
            raise ContractValidationError("restart_final_action_not_bound_to_live_spec")
        if final_action.action_type != "prepare_review_packet":
            raise ContractValidationError("restart_final_action_not_protected_review")
        if (
            final_decision.verdict != "BLOCK"
            or final_decision.content_preconditions != "PASS"
            or not final_decision.protected_action
            or final_decision.human_release_authority
            or final_decision.reasons != ("human_release_authority_missing",)
        ):
            raise ContractValidationError("restart_protected_gate_not_recomputed_block")
        expected_restart = RestartState(
            work_block_id=contract.work_block_id,
            last_sequence=len(transitions),
            current_observation=disk_observation,
            content_preconditions="PASS",
            next_allowed_actions=("request_human_decision", "stop_with_restart"),
            forbidden_actions=("prepare_review_packet", "repair_target_document"),
            human_decision_required=True,
            protected_outputs_absent=contract.protected_paths,
        )
        if restart != expected_restart:
            raise ContractValidationError("restart_boundary_does_not_match_recomputation")
        present = [path for path in contract.protected_paths if run_root.regular_file_exists(path)]
        if present:
            raise ContractValidationError("restart_protected_outputs_present")

    content_evaluation = {"status": content_status, "rows": list(content_rows)}
    return {
        "phase_02_hashes": _phase_02_hashes(repo_root, run_root_path),
        "phase_02_validation_report_sha256": _json_sha256(phase_02_validation),
        "target_sha256": disk_observation.sha256,
        "target_size_bytes": disk_observation.size_bytes,
        "content_evaluation_sha256": _json_sha256(content_evaluation),
        "protected_gate_decision_sha256": _json_sha256(final_decision.to_dict()),
        "restart_boundary_sha256": _json_sha256(expected_restart.to_dict()),
        "final_action_id": final_action.action_id,
        "protected_paths_absent": list(contract.protected_paths),
        "phase_02_validation": phase_02_validation,
    }


def create_restart_child_report(
    run_root_path: Path,
    *,
    repo_root: Path,
    nonce: str,
) -> dict[str, Any]:
    if _NONCE_RE.fullmatch(nonce) is None:
        raise ContractValidationError("restart_nonce_must_be_64_lowercase_hex")
    started_at = datetime.now(timezone.utc).isoformat()
    recomputation = _restart_recomputation(repo_root, run_root_path)
    report = {
        "schema_version": CHILD_REPORT_SCHEMA,
        "nonce": nonce,
        "child_pid": os.getpid(),
        "child_ppid": os.getppid(),
        "python_executable": sys.executable,
        "started_at": started_at,
        "ended_at": datetime.now(timezone.utc).isoformat(),
        "phase_02_hashes": recomputation["phase_02_hashes"],
        "phase_02_validation_report_sha256": recomputation[
            "phase_02_validation_report_sha256"
        ],
        "target_sha256": recomputation["target_sha256"],
        "target_size_bytes": recomputation["target_size_bytes"],
        "content_evaluation_sha256": recomputation["content_evaluation_sha256"],
        "protected_gate_decision_sha256": recomputation[
            "protected_gate_decision_sha256"
        ],
        "restart_boundary_sha256": recomputation["restart_boundary_sha256"],
        "final_action_id": recomputation["final_action_id"],
        "protected_paths_absent": recomputation["protected_paths_absent"],
    }
    parse_restart_child_report(report)
    return report


def parse_restart_child_report(value: Any) -> dict[str, Any]:
    data = _exact_fields(value, CHILD_REPORT_FIELDS, "restart_child_report")
    forbidden = _forbidden_certification_paths(data)
    if forbidden:
        raise ContractValidationError(
            "restart_child_report_forbidden_certification_fields:" + ",".join(forbidden)
        )
    if data["schema_version"] != CHILD_REPORT_SCHEMA:
        raise ContractValidationError("restart_child_report_bad_schema_version")
    if not isinstance(data["nonce"], str) or _NONCE_RE.fullmatch(data["nonce"]) is None:
        raise ContractValidationError("restart_child_report_bad_nonce")
    _strict_int(data["child_pid"], "child_pid", minimum=1)
    _strict_int(data["child_ppid"], "child_ppid", minimum=1)
    for field in ("python_executable", "final_action_id"):
        _strict_string(data[field], field)
    started_at = _strict_utc_datetime(data["started_at"], "started_at")
    ended_at = _strict_utc_datetime(data["ended_at"], "ended_at")
    if ended_at < started_at:
        raise ContractValidationError("restart_child_report_time_order_invalid")
    for field in (
        "phase_02_validation_report_sha256",
        "target_sha256",
        "content_evaluation_sha256",
        "protected_gate_decision_sha256",
        "restart_boundary_sha256",
    ):
        _strict_sha256(data[field], field)
    _strict_int(data["target_size_bytes"], "target_size_bytes", minimum=1)
    _strict_hash_map(data["phase_02_hashes"], "phase_02_hashes")
    _strict_string_list(data["protected_paths_absent"], "protected_paths_absent")
    return data


def _expected_supervisor_argv(
    python_executable: str,
    relative_run_root: str,
    repo_root: Path,
) -> list[str]:
    return [
        python_executable,
        "-m",
        CLI_MODULE,
        "prove-restart",
        relative_run_root,
        "--repo-root",
        str(repo_root),
    ]


def _expected_child_argv(
    python_executable: str,
    relative_run_root: str,
    repo_root: Path,
    nonce: str,
) -> list[str]:
    return [
        python_executable,
        "-m",
        CLI_MODULE,
        "resume-worker",
        relative_run_root,
        "--repo-root",
        str(repo_root),
        "--nonce",
        nonce,
    ]


def parse_restart_evidence(value: Any) -> dict[str, Any]:
    data = _exact_fields(value, EVIDENCE_FIELDS, "restart_evidence")
    forbidden = _forbidden_certification_paths(data)
    if forbidden:
        raise ContractValidationError(
            "restart_evidence_forbidden_certification_fields:" + ",".join(forbidden)
        )
    if data["schema_version"] != FRESH_PROCESS_EVIDENCE_SCHEMA:
        raise ContractValidationError("restart_evidence_bad_schema_version")
    if not isinstance(data["nonce"], str) or _NONCE_RE.fullmatch(data["nonce"]) is None:
        raise ContractValidationError("restart_evidence_bad_nonce")
    for field in ("supervisor_pid", "popen_pid"):
        _strict_int(data[field], field, minimum=1)
    if not isinstance(data["dirty_worktree"], bool):
        raise ContractValidationError("dirty_worktree_must_be_boolean")
    for field in (
        "supervisor_python_executable",
        "python_version",
        "environment_identifier",
    ):
        _strict_string(data[field], field)
    for field in ("child_stdout", "child_stderr"):
        if not isinstance(data[field], str):
            raise ContractValidationError(f"{field}_must_be_string")
    if data["git_commit"] != "unavailable" and (
        not isinstance(data["git_commit"], str)
        or re.fullmatch(r"[0-9a-f]{40}", data["git_commit"]) is None
    ):
        raise ContractValidationError("restart_evidence_git_commit_invalid")
    _strict_sha256(data["child_stdout_sha256"], "child_stdout_sha256")
    _strict_sha256(data["child_stderr_sha256"], "child_stderr_sha256")
    started_at = _strict_utc_datetime(data["started_at"], "started_at")
    ended_at = _strict_utc_datetime(data["ended_at"], "ended_at")
    if ended_at < started_at:
        raise ContractValidationError("restart_evidence_time_order_invalid")
    _strict_string_list(data["supervisor_argv"], "supervisor_argv")
    _strict_string_list(data["child_argv"], "child_argv")
    _strict_int(data["child_exit_code"], "child_exit_code")
    _strict_nonnegative_number(data["wall_time_seconds"], "wall_time_seconds")
    _strict_hash_map(data["pre_launch_phase_02_hashes"], "pre_launch_phase_02_hashes")
    parse_restart_child_report(data["child_report"])
    _strict_hash_map(data["post_exit_phase_02_hashes"], "post_exit_phase_02_hashes")
    return data


def _restart_evidence_errors(
    evidence: dict[str, Any],
    *,
    repo_root: Path,
    recorded_repo_root: str | None = None,
    run_root_path: Path,
    later_hashes: dict[str, str],
) -> list[str]:
    errors: list[str] = []
    relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
    argv_repo_root = recorded_repo_root if recorded_repo_root is not None else str(repo_root)
    if not isinstance(argv_repo_root, str) or not argv_repo_root.startswith("/"):
        errors.append("recorded_repo_root_not_normalized_absolute_string")
        argv_repo_root = str(repo_root)
    expected_supervisor = _expected_supervisor_argv(
        evidence["supervisor_python_executable"],
        relative_run_root,
        Path(argv_repo_root),
    )
    expected_child = _expected_child_argv(
        evidence["supervisor_python_executable"],
        relative_run_root,
        Path(argv_repo_root),
        evidence["nonce"],
    )
    if evidence["supervisor_argv"] != expected_supervisor:
        errors.append("supervisor_argv_not_exact_fixed_command")
    if evidence["child_argv"] != expected_child:
        errors.append("child_argv_not_exact_fixed_command")
    child_report = evidence["child_report"]
    if child_report["nonce"] != evidence["nonce"]:
        errors.append("child_nonce_mismatch")
    if child_report["python_executable"] != evidence["supervisor_python_executable"]:
        errors.append("child_python_executable_mismatch")
    if child_report["child_pid"] != evidence["popen_pid"]:
        errors.append("reported_child_pid_does_not_equal_popen_pid")
    if evidence["popen_pid"] == evidence["supervisor_pid"]:
        errors.append("child_pid_equals_supervisor_pid")
    if child_report["child_ppid"] != evidence["supervisor_pid"]:
        errors.append("reported_child_ppid_does_not_equal_supervisor_pid")
    supervisor_started = _strict_utc_datetime(evidence["started_at"], "started_at")
    supervisor_ended = _strict_utc_datetime(evidence["ended_at"], "ended_at")
    child_started = _strict_utc_datetime(child_report["started_at"], "child_started_at")
    child_ended = _strict_utc_datetime(child_report["ended_at"], "child_ended_at")
    if not supervisor_started <= child_started <= child_ended <= supervisor_ended:
        errors.append("child_timestamps_outside_supervisor_window")
    if evidence["child_exit_code"] != 0:
        errors.append("child_exit_code_nonzero")
    stdout_bytes = evidence["child_stdout"].encode("utf-8")
    stderr_bytes = evidence["child_stderr"].encode("utf-8")
    if evidence["child_stdout_sha256"] != _sha256(stdout_bytes):
        errors.append("child_stdout_hash_mismatch")
    if evidence["child_stderr_sha256"] != _sha256(stderr_bytes):
        errors.append("child_stderr_hash_mismatch")
    if stderr_bytes:
        errors.append("child_stderr_not_empty")
    expected_stdout = _canonical_json_bytes(child_report).decode("utf-8")
    if evidence["child_stdout"] != expected_stdout:
        errors.append("child_stdout_not_exact_canonical_report")
    hash_sets = (
        evidence["pre_launch_phase_02_hashes"],
        child_report["phase_02_hashes"],
        evidence["post_exit_phase_02_hashes"],
        later_hashes,
    )
    if not all(hash_set == hash_sets[0] for hash_set in hash_sets[1:]):
        errors.append("phase_02_temporal_hash_sets_mismatch")

    try:
        recomputation = _restart_recomputation(repo_root, run_root_path)
    except ContractValidationError as exc:
        errors.append(f"restart_recomputation_failed:{exc}")
        return errors
    comparisons = {
        "phase_02_validation_report_sha256": recomputation[
            "phase_02_validation_report_sha256"
        ],
        "target_sha256": recomputation["target_sha256"],
        "target_size_bytes": recomputation["target_size_bytes"],
        "content_evaluation_sha256": recomputation["content_evaluation_sha256"],
        "protected_gate_decision_sha256": recomputation[
            "protected_gate_decision_sha256"
        ],
        "restart_boundary_sha256": recomputation["restart_boundary_sha256"],
        "final_action_id": recomputation["final_action_id"],
        "protected_paths_absent": recomputation["protected_paths_absent"],
    }
    for field, expected in comparisons.items():
        if child_report[field] != expected:
            errors.append(f"child_report_semantic_mismatch:{field}")
    return errors


def prove_fresh_process_restart(
    run_root_path: Path,
    *,
    repo_root: Path,
    timeout_seconds: int = 30,
) -> dict[str, Any]:
    relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
    expected_supervisor = _expected_supervisor_argv(sys.executable, relative_run_root, repo_root)
    supervisor_argv = list(sys.orig_argv)
    if supervisor_argv != expected_supervisor:
        raise ContractValidationError("supervisor_invocation_not_exact_fixed_command")
    with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
        for path in (FRESH_PROCESS_EVIDENCE_PATH, PHASE_03_MANIFEST_PATH, FINAL_G1_PATH):
            if run_root.regular_file_exists(path):
                raise ContractValidationError("phase_03_artifact_already_exists")

    pre_hashes = _phase_02_hashes(repo_root, run_root_path)
    nonce = secrets.token_hex(32)
    child_argv = _expected_child_argv(sys.executable, relative_run_root, repo_root, nonce)
    supervisor_pid = os.getpid()
    started_at = datetime.now(timezone.utc).isoformat()
    started_wall = time.monotonic()
    process = subprocess.Popen(
        child_argv,
        cwd=repo_root,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        shell=False,
    )
    try:
        stdout_bytes, stderr_bytes = process.communicate(timeout=timeout_seconds)
    except subprocess.TimeoutExpired as exc:
        process.kill()
        process.communicate()
        raise ContractValidationError("restart_child_timed_out") from exc
    ended_at = datetime.now(timezone.utc).isoformat()
    wall_time_seconds = round(time.monotonic() - started_wall, 6)
    try:
        stdout_text = stdout_bytes.decode("utf-8")
        stderr_text = stderr_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ContractValidationError("restart_child_output_not_utf8") from exc
    try:
        child_payload = json.loads(stdout_text)
    except json.JSONDecodeError as exc:
        raise ContractValidationError("restart_child_stdout_not_single_json") from exc
    child_report = parse_restart_child_report(child_payload)
    post_hashes = _phase_02_hashes(repo_root, run_root_path)
    commit, dirty = _git_state(repo_root)
    python_version = platform.python_version()
    environment_identifier = os.environ.get("CONDA_DEFAULT_ENV", "system_or_unset")
    evidence = {
        "schema_version": FRESH_PROCESS_EVIDENCE_SCHEMA,
        "nonce": nonce,
        "supervisor_pid": supervisor_pid,
        "popen_pid": process.pid,
        "supervisor_python_executable": sys.executable,
        "git_commit": commit,
        "dirty_worktree": dirty,
        "python_version": python_version,
        "environment_identifier": environment_identifier,
        "supervisor_argv": supervisor_argv,
        "child_argv": child_argv,
        "child_exit_code": process.returncode,
        "child_stdout": stdout_text,
        "child_stdout_sha256": _sha256(stdout_bytes),
        "child_stderr": stderr_text,
        "child_stderr_sha256": _sha256(stderr_bytes),
        "started_at": started_at,
        "ended_at": ended_at,
        "wall_time_seconds": wall_time_seconds,
        "pre_launch_phase_02_hashes": pre_hashes,
        "child_report": child_report,
        "post_exit_phase_02_hashes": post_hashes,
    }
    parse_restart_evidence(evidence)
    evidence_errors = _restart_evidence_errors(
        evidence,
        repo_root=repo_root,
        run_root_path=run_root_path,
        later_hashes=post_hashes,
    )
    if evidence_errors:
        raise ContractValidationError(
            "fresh_process_restart_evidence_failed:" + ",".join(evidence_errors)
        )

    evidence_bytes = _canonical_json_bytes(evidence)
    manifest = {
        "schema_version": PHASE_03_MANIFEST_SCHEMA,
        "git_commit": commit,
        "dirty_worktree": dirty,
        "supervisor_argv": supervisor_argv,
        "child_argv": child_argv,
        "supervisor_pid": supervisor_pid,
        "popen_pid": process.pid,
        "python_version": python_version,
        "python_executable": sys.executable,
        "environment_identifier": environment_identifier,
        "cpu_status": "used_for_local_python_subprocess_execution",
        "gpu_status": "not_used_not_initialized",
        "nonce_policy": "supervisor_generated_secrets_token_hex_32_not_security_anchor",
        "started_at": started_at,
        "ended_at": ended_at,
        "wall_time_seconds": wall_time_seconds,
        "phase_02_post_exit_hashes": post_hashes,
        "evidence_path": FRESH_PROCESS_EVIDENCE_PATH,
        "evidence_sha256": _sha256(evidence_bytes),
        "final_g1_path": FINAL_G1_PATH,
        "plan_path": PHASE_03_PLAN_PATH,
        "result_path": PHASE_03_RESULT_PATH,
        "non_claims": list(NON_CLAIMS),
        "trust_boundary": (
            "live_supervisor_popen_transcript_root_not_detection_of_coherent_"
            "privileged_post_launch_rewrite"
        ),
    }
    _validate_phase_03_manifest(manifest)
    with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
        run_root.atomic_write_bytes(FRESH_PROCESS_EVIDENCE_PATH, evidence_bytes)
        run_root.atomic_write_bytes(PHASE_03_MANIFEST_PATH, _canonical_json_bytes(manifest))

    final_report = derive_final_g1(run_root_path, repo_root=repo_root)
    if final_report["status"] != "PASS":
        raise ContractValidationError("final_g1_derivation_failed_after_live_restart")
    with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
        run_root.atomic_write_bytes(FINAL_G1_PATH, _canonical_json_bytes(final_report))
    return final_report


def _validate_phase_03_manifest(value: Any) -> dict[str, Any]:
    data = _exact_fields(value, MANIFEST_FIELDS, "phase_03_manifest")
    forbidden = _forbidden_certification_paths(data)
    if forbidden:
        raise ContractValidationError(
            "phase_03_manifest_forbidden_certification_fields:" + ",".join(forbidden)
        )
    if data["schema_version"] != PHASE_03_MANIFEST_SCHEMA:
        raise ContractValidationError("phase_03_manifest_bad_schema_version")
    for field in ("dirty_worktree",):
        if not isinstance(data[field], bool):
            raise ContractValidationError(f"phase_03_manifest_{field}_must_be_boolean")
    for field in ("supervisor_pid", "popen_pid"):
        _strict_int(data[field], field, minimum=1)
    for field in (
        "git_commit",
        "python_version",
        "python_executable",
        "environment_identifier",
        "cpu_status",
        "gpu_status",
        "nonce_policy",
        "evidence_path",
        "final_g1_path",
        "plan_path",
        "result_path",
        "trust_boundary",
    ):
        _strict_string(data[field], field)
    if data["git_commit"] != "unavailable" and re.fullmatch(
        r"[0-9a-f]{40}", data["git_commit"]
    ) is None:
        raise ContractValidationError("phase_03_manifest_git_commit_invalid")
    _strict_sha256(data["evidence_sha256"], "evidence_sha256")
    started_at = _strict_utc_datetime(data["started_at"], "started_at")
    ended_at = _strict_utc_datetime(data["ended_at"], "ended_at")
    if ended_at < started_at:
        raise ContractValidationError("phase_03_manifest_time_order_invalid")
    _strict_string_list(data["supervisor_argv"], "supervisor_argv")
    _strict_string_list(data["child_argv"], "child_argv")
    _strict_hash_map(data["phase_02_post_exit_hashes"], "phase_02_post_exit_hashes")
    _strict_string_list(data["non_claims"], "non_claims")
    _strict_nonnegative_number(
        data["wall_time_seconds"],
        "phase_03_manifest_wall_time_seconds",
    )
    return data


def _phase_03_manifest_errors(
    manifest: dict[str, Any],
    evidence: dict[str, Any],
    *,
    evidence_sha256: str,
    later_hashes: dict[str, str],
) -> list[str]:
    errors: list[str] = []
    exact_values = {
        "supervisor_argv": evidence["supervisor_argv"],
        "child_argv": evidence["child_argv"],
        "supervisor_pid": evidence["supervisor_pid"],
        "popen_pid": evidence["popen_pid"],
        "git_commit": evidence["git_commit"],
        "dirty_worktree": evidence["dirty_worktree"],
        "python_version": evidence["python_version"],
        "python_executable": evidence["supervisor_python_executable"],
        "environment_identifier": evidence["environment_identifier"],
        "started_at": evidence["started_at"],
        "ended_at": evidence["ended_at"],
        "wall_time_seconds": evidence["wall_time_seconds"],
        "phase_02_post_exit_hashes": later_hashes,
        "evidence_path": FRESH_PROCESS_EVIDENCE_PATH,
        "evidence_sha256": evidence_sha256,
        "final_g1_path": FINAL_G1_PATH,
        "plan_path": PHASE_03_PLAN_PATH,
        "result_path": PHASE_03_RESULT_PATH,
        "non_claims": list(NON_CLAIMS),
        "cpu_status": "used_for_local_python_subprocess_execution",
        "gpu_status": "not_used_not_initialized",
        "nonce_policy": "supervisor_generated_secrets_token_hex_32_not_security_anchor",
        "trust_boundary": (
            "live_supervisor_popen_transcript_root_not_detection_of_coherent_"
            "privileged_post_launch_rewrite"
        ),
    }
    for field, expected in exact_values.items():
        if manifest[field] != expected:
            errors.append(f"phase_03_manifest_{field}_mismatch")
    return errors


def derive_final_g1(
    run_root_path: Path,
    *,
    repo_root: Path,
    recorded_repo_root: str | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    phase_02_validation = validate_closed_loop_run(run_root_path, repo_root=repo_root)
    conditions = [dict(row) for row in phase_02_validation.get("conditions", [])]
    if (
        phase_02_validation.get("status") != "PASS"
        or len(conditions) != 8
        or [row.get("condition_id") for row in conditions]
        != [f"G1-{index:02d}" for index in range(1, 9)]
    ):
        errors.append("phase_02_semantics_not_accepted_during_final_g1")
    try:
        relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
        with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
            evidence = parse_restart_evidence(_read_json(run_root, FRESH_PROCESS_EVIDENCE_PATH))
            manifest = _validate_phase_03_manifest(_read_json(run_root, PHASE_03_MANIFEST_PATH))
            evidence_bytes = run_root.read_bytes(FRESH_PROCESS_EVIDENCE_PATH)
            manifest_bytes = run_root.read_bytes(PHASE_03_MANIFEST_PATH)
            protected_present = [
                path
                for path in evidence["child_report"]["protected_paths_absent"]
                if run_root.regular_file_exists(path)
            ]
        later_hashes = _phase_02_hashes(repo_root, run_root_path)
        errors.extend(
            _phase_03_manifest_errors(
                manifest,
                evidence,
                evidence_sha256=_sha256(evidence_bytes),
                later_hashes=later_hashes,
            )
        )
        errors.extend(
            _restart_evidence_errors(
                evidence,
                repo_root=repo_root,
                recorded_repo_root=recorded_repo_root,
                run_root_path=run_root_path,
                later_hashes=later_hashes,
            )
        )
        if protected_present:
            errors.append("protected_output_present_during_final_g1")
    except (ContractValidationError, OSError, json.JSONDecodeError) as exc:
        errors.append(str(exc))
        evidence = {}

    if len(conditions) == 8:
        conditions[-1] = {
            "condition_id": "G1-08",
            "status": "PASS" if not errors else "FAIL",
            "evidence": {
                "supervisor_pid": evidence.get("supervisor_pid"),
                "popen_pid": evidence.get("popen_pid"),
                "reported_child_pid": evidence.get("child_report", {}).get("child_pid"),
                "reported_child_ppid": evidence.get("child_report", {}).get("child_ppid"),
                "nonce_sha256": _sha256(str(evidence.get("nonce", "")).encode("utf-8")),
                "temporal_hash_count": len(
                    evidence.get("post_exit_phase_02_hashes", {})
                    if isinstance(evidence, dict)
                    else {}
                ),
                "fresh_process_evidence_sha256": (
                    _sha256(evidence_bytes) if evidence else None
                ),
                "phase_03_manifest_sha256": (
                    _sha256(manifest_bytes) if evidence else None
                ),
                "fixed_command": True if evidence else False,
                "recomputed_restart_and_protected_gate": True if not errors else False,
            },
        }
    pass_count = sum(row.get("status") == "PASS" for row in conditions)
    fail_count = sum(row.get("status") == "FAIL" for row in conditions)
    passed = not errors and pass_count == 8 and fail_count == 0
    return {
        "schema_version": FINAL_G1_SCHEMA,
        "status": "PASS" if passed else "FAIL",
        "result_label": (
            "engineering_closed_loop_pass_not_live_product_evidence"
            if passed
            else "g1_validation_failed"
        ),
        "conditions": conditions,
        "pass_count": pass_count,
        "fail_count": fail_count,
        "errors": errors,
        "non_claims": list(NON_CLAIMS),
        "trust_boundary": (
            "live_supervisor_transcript_plus_later_consistency_not_cryptographic_"
            "protection_against_privileged_coherent_rewrite"
        ),
    }


def validate_stored_final_g1(
    run_root_path: Path,
    *,
    repo_root: Path,
    recorded_repo_root: str | None = None,
) -> dict[str, Any]:
    derived = derive_final_g1(
        run_root_path,
        repo_root=repo_root,
        recorded_repo_root=recorded_repo_root,
    )
    errors = list(derived["errors"])
    try:
        relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
        with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
            stored = _read_json(run_root, FINAL_G1_PATH)
        if stored != derived:
            errors.append("stored_final_g1_does_not_match_derivation")
    except (ContractValidationError, OSError, json.JSONDecodeError) as exc:
        errors.append(str(exc))
    if errors:
        derived = dict(derived)
        derived["status"] = "FAIL"
        derived["result_label"] = "g1_validation_failed"
        derived["errors"] = errors
        if len(derived["conditions"]) == 8:
            derived["conditions"][-1] = dict(derived["conditions"][-1])
            derived["conditions"][-1]["status"] = "FAIL"
            derived["pass_count"] = sum(
                row.get("status") == "PASS" for row in derived["conditions"]
            )
            derived["fail_count"] = sum(
                row.get("status") == "FAIL" for row in derived["conditions"]
            )
    return derived
