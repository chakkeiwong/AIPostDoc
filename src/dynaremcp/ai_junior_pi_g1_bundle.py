from __future__ import annotations

import ast
import builtins
import errno
import fcntl
import hashlib
import io
import json
import os
import platform
import re
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
import zipfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Iterator, Mapping

from dynaremcp.ai_junior_pi_contracts import ContractValidationError


G1_BUNDLE_MANIFEST_SCHEMA = "ai_junior_pi_phase_04_g1_validator_manifest.v1"
G1_CANDIDATE_BINDING_SCHEMA = "ai_junior_pi_phase_04a_05_candidate_binding.v2"
G1_PACKET_VALIDATOR_SCHEMA = "ai_junior_pi_phase_04_g1_validator_packet.v2"
G1_REGRESSION_SCHEMA = "ai_junior_pi_phase_04_g1_regression.v3"
G1_LIVE_INVOCATION_SCHEMA = "ai_junior_pi_phase_04_g1_invocation_live.v1"
G1_SYNTHETIC_INVOCATION_SCHEMA = "ai_junior_pi_phase_04_g1_invocation_synthetic.v1"
G1_LIVE_OUTPUT_SCHEMA = "ai_junior_pi_phase_04_g1_attested_output_live.v1"
G1_SYNTHETIC_OUTPUT_SCHEMA = "ai_junior_pi_phase_04_g1_output_synthetic.v1"
G1_SYNTHETIC_REGRESSION_SCHEMA = "ai_junior_pi_phase_04_g1_regression_synthetic.v1"
G1_NONPROMOTION_MARKER = "P4A_MODEL_FREE_NONPROMOTABLE"
G1_ARCHIVE_PATH = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase4/bin/phase4_g1_validator.pyz"
)
G1_MANIFEST_PATH = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase4/phase_04a_04_g1_validator_manifest.json"
)
G1_CANDIDATE_BINDING_PATH = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase4/phase_04a_04_candidate_packet_binding.json"
)
G1_CANONICAL_RUN = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "runs/phase_02_pr01_closed_loop"
)
G1_CANONICAL_SPEC = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "fixtures/pr01_run_spec.json"
)
G1_CANONICAL_SOURCE = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "fixtures/pr01_source_target.md"
)
G1_EXPECTED_REPORT = G1_CANONICAL_RUN / "run/controller/final_g1_validation.json"
G1_RECORDED_REPO_ROOT = "/home/chakwong/python/DynareMCP"
G1_FIXED_ARCHIVE_FD = 203
G1_FIXED_INVOCATION_FD = 204
G1_TIMEOUT_SECONDS = 30
G1_STDOUT_LIMIT = 65_536
G1_STDERR_LIMIT = 65_536
G1_REQUIRED_SEALS = (
    fcntl.F_SEAL_WRITE | fcntl.F_SEAL_GROW | fcntl.F_SEAL_SHRINK | fcntl.F_SEAL_SEAL
)
G1_CHILD_ENVIRONMENT = {"LANG": "C.UTF-8", "PATH": "/nonexistent", "TZ": "UTC"}
G1_SOURCE_FILES = (
    Path("src/dynaremcp/__init__.py"),
    Path("src/dynaremcp/ai_junior_pi_adapters.py"),
    Path("src/dynaremcp/ai_junior_pi_contracts.py"),
    Path("src/dynaremcp/ai_junior_pi_controller.py"),
    Path("src/dynaremcp/ai_junior_pi_validation.py"),
    Path("src/dynaremcp/ai_junior_pi_restart.py"),
    Path("src/dynaremcp/ai_junior_pi_g1_bundle.py"),
)
G1_CANONICAL_RUN_FILES = (
    "run/contract/content_preconditions.json",
    "run/contract/run_spec.json",
    "run/contract/work_block_contract.json",
    "run/controller/final_g1_validation.json",
    "run/controller/fresh_process_restart_evidence.json",
    "run/controller/phase_03_restart_evidence_manifest.json",
    "run/controller/pi_decision_packet.md",
    "run/controller/protected_output_checks.jsonl",
    "run/controller/provisional_g1_validation.json",
    "run/controller/restart_state.json",
    "run/controller/source_integrity.json",
    "run/controller/transitions.jsonl",
    "run/source/original.md",
    "run/workspace/target.md",
    "run_manifest.json",
)
_ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)
_SHA256_RE = re.compile(r"[0-9a-f]{64}\Z")
_NONCE_RE = re.compile(r"[0-9a-f]{64}\Z")
_BOOT_ID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\Z"
)
_FILE_RECORD_FIELDS = {"path", "sha256", "size_bytes", "regular_file", "symlink"}
_MEMBER_RECORD_FIELDS = {
    "path",
    "sha256",
    "size_bytes",
    "mode",
    "timestamp",
    "compression",
}
_EXPECTED_G1_CONDITION_IDS = [f"G1-{index:02d}" for index in range(1, 9)]
_RUNTIME_BINDING_FIELDS = {
    "schema_version",
    "status",
    "archive",
    "manifest",
    "embedded_snapshot_inventory",
    "expected_report_sha256",
    "expected_report",
    "interpreter",
    "interpreter_version",
    "child_argv",
    "child_argv_sha256",
    "environment",
    "private_cwd_policy",
    "fixed_validator_fd",
    "fixed_invocation_fd",
    "required_seal_mask",
    "close_fds",
    "pass_fds",
    "stdin",
    "stdout_limit_bytes",
    "stderr_limit_bytes",
    "timeout_seconds",
}


def _canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _strict_sha256(value: Any, label: str) -> str:
    if not isinstance(value, str) or _SHA256_RE.fullmatch(value) is None:
        raise ContractValidationError(f"{label}_must_be_sha256")
    return value


def _strict_nonnegative_int(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ContractValidationError(f"{label}_must_be_nonnegative_integer")
    return value


def _strict_positive_int(value: Any, label: str) -> int:
    result = _strict_nonnegative_int(value, label)
    if result == 0:
        raise ContractValidationError(f"{label}_must_be_positive_integer")
    return result


def _strict_bounded_int(
    value: Any,
    label: str,
    *,
    minimum: int,
    maximum: int,
) -> int:
    if (
        isinstance(value, bool)
        or not isinstance(value, int)
        or value < minimum
        or value > maximum
    ):
        raise ContractValidationError(f"{label}_out_of_bounds")
    return value


def _strict_execution_nonce(value: Any, label: str = "g1_execution_nonce") -> str:
    if not isinstance(value, str) or _NONCE_RE.fullmatch(value) is None:
        raise ContractValidationError(f"{label}_must_be_64_lowercase_hex")
    return value


def parse_boot_id_bytes(raw: bytes) -> str:
    if not isinstance(raw, bytes) or not raw or len(raw) > 128:
        raise ContractValidationError("g1_boot_id_bytes_invalid")
    if raw.endswith(b"\n"):
        raw = raw[:-1]
    if b"\n" in raw or b"\r" in raw:
        raise ContractValidationError("g1_boot_id_line_invalid")
    try:
        value = raw.decode("ascii")
    except UnicodeDecodeError as exc:
        raise ContractValidationError("g1_boot_id_ascii_invalid") from exc
    if _BOOT_ID_RE.fullmatch(value) is None:
        raise ContractValidationError("g1_boot_id_syntax_invalid")
    return value


def parse_proc_stat_start_ticks(raw: bytes, *, expected_pid: int) -> int:
    pid = _strict_bounded_int(
        expected_pid,
        "g1_process_pid",
        minimum=1,
        maximum=2**31 - 1,
    )
    if not isinstance(raw, bytes) or not raw or len(raw) > 65_536:
        raise ContractValidationError("g1_proc_stat_bytes_invalid")
    if raw.endswith(b"\n"):
        raw = raw[:-1]
    if b"\n" in raw or b"\r" in raw:
        raise ContractValidationError("g1_proc_stat_line_invalid")
    try:
        value = raw.decode("ascii")
    except UnicodeDecodeError as exc:
        raise ContractValidationError("g1_proc_stat_ascii_invalid") from exc
    prefix = f"{pid} ("
    if not value.startswith(prefix):
        raise ContractValidationError("g1_proc_stat_pid_mismatch")
    close = value.rfind(")")
    if close < len(prefix) or close + 2 > len(value) or value[close + 1] != " ":
        raise ContractValidationError("g1_proc_stat_comm_invalid")
    fields = value[close + 2 :].split()
    if len(fields) < 20 or len(fields[0]) != 1:
        raise ContractValidationError("g1_proc_stat_fields_invalid")
    try:
        start_ticks = int(fields[19], 10)
    except ValueError as exc:
        raise ContractValidationError("g1_proc_stat_start_ticks_invalid") from exc
    return _strict_bounded_int(
        start_ticks,
        "g1_process_start_ticks",
        minimum=0,
        maximum=2**63 - 1,
    )


def _read_bounded_regular_file(path: Path, *, label: str, maximum: int) -> bytes:
    if not path.is_absolute() or not path.name or ".." in path.parts:
        raise ContractValidationError(f"{label}_path_invalid")
    parent_fd = _open_physical_directory(path.parent, label=f"{label}_parent")
    flags = os.O_RDONLY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        fd = os.open(path.name, flags, dir_fd=parent_fd)
        try:
            metadata = os.fstat(fd)
            if (
                not stat.S_ISREG(metadata.st_mode)
                or metadata.st_size < 0
                or metadata.st_size > maximum
            ):
                raise ContractValidationError(f"{label}_not_bounded_regular")
            content = bytearray()
            while True:
                chunk = os.read(fd, min(4096, maximum + 1 - len(content)))
                if not chunk:
                    break
                content.extend(chunk)
                if len(content) > maximum:
                    raise ContractValidationError(f"{label}_too_large")
            return bytes(content)
        finally:
            os.close(fd)
    except OSError as exc:
        raise ContractValidationError(f"{label}_open_failed:{exc.errno}") from exc
    finally:
        os.close(parent_fd)


def read_boot_id_sha256() -> str:
    raw = _read_bounded_regular_file(
        Path("/proc/sys/kernel/random/boot_id"),
        label="g1_boot_id",
        maximum=128,
    )
    return _sha256(parse_boot_id_bytes(raw).encode("ascii"))


def validate_process_birth_tuple(value: Any, *, label: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != {
        "pid",
        "boot_id_sha256",
        "start_ticks",
    }:
        raise ContractValidationError(f"{label}_fields_mismatch")
    _strict_bounded_int(value["pid"], f"{label}_pid", minimum=1, maximum=2**31 - 1)
    _strict_sha256(value["boot_id_sha256"], f"{label}_boot_id_sha256")
    _strict_bounded_int(
        value["start_ticks"],
        f"{label}_start_ticks",
        minimum=0,
        maximum=2**63 - 1,
    )
    return value


def validate_process_observation(value: Any, *, label: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != {
        "pid",
        "boot_id_sha256",
        "start_ticks",
        "observed_monotonic_ns",
    }:
        raise ContractValidationError(f"{label}_fields_mismatch")
    validate_process_birth_tuple(
        {key: value[key] for key in ("pid", "boot_id_sha256", "start_ticks")},
        label=label,
    )
    _strict_bounded_int(
        value["observed_monotonic_ns"],
        f"{label}_observed_monotonic_ns",
        minimum=1,
        maximum=2**63 - 1,
    )
    return value


def process_birth_tuple(observation: Mapping[str, Any]) -> dict[str, Any]:
    validated = validate_process_observation(dict(observation), label="g1_process_observation")
    return {
        key: validated[key] for key in ("pid", "boot_id_sha256", "start_ticks")
    }


def observe_process_identity(
    pid: int,
    *,
    boot_id_sha256: str | None = None,
    process: subprocess.Popen[bytes] | None = None,
    require_self: bool = False,
    monotonic_ns: Callable[[], int] = time.monotonic_ns,
) -> dict[str, Any]:
    checked_pid = _strict_bounded_int(
        pid,
        "g1_process_pid",
        minimum=1,
        maximum=2**31 - 1,
    )
    if require_self and checked_pid != os.getpid():
        raise ContractValidationError("g1_process_identity_not_self")
    if process is not None:
        if process.pid != checked_pid or process.poll() is not None:
            raise ContractValidationError("g1_process_identity_not_retained_live_child")
    boot_digest = read_boot_id_sha256() if boot_id_sha256 is None else boot_id_sha256
    _strict_sha256(boot_digest, "g1_process_boot_id_sha256")
    stat_path = Path(f"/proc/{checked_pid}/stat")
    first = parse_proc_stat_start_ticks(
        _read_bounded_regular_file(stat_path, label="g1_proc_stat", maximum=65_536),
        expected_pid=checked_pid,
    )
    second = parse_proc_stat_start_ticks(
        _read_bounded_regular_file(stat_path, label="g1_proc_stat", maximum=65_536),
        expected_pid=checked_pid,
    )
    if first != second:
        raise ContractValidationError("g1_process_identity_changed_during_observation")
    if process is not None and process.poll() is not None:
        raise ContractValidationError("g1_process_exited_during_identity_observation")
    observed = _strict_bounded_int(
        monotonic_ns(),
        "g1_process_observed_monotonic_ns",
        minimum=1,
        maximum=2**63 - 1,
    )
    return {
        "pid": checked_pid,
        "boot_id_sha256": boot_digest,
        "start_ticks": first,
        "observed_monotonic_ns": observed,
    }


def validate_g1_observation_partial_order(
    *,
    g1_spawn_requested_ns: int,
    parent_observed_monotonic_ns: int,
    child_observed_monotonic_ns: int,
    g1_completed_ns: int,
) -> None:
    values = {
        name: _strict_bounded_int(value, name, minimum=1, maximum=2**63 - 1)
        for name, value in {
            "g1_spawn_requested_ns": g1_spawn_requested_ns,
            "parent_observed_monotonic_ns": parent_observed_monotonic_ns,
            "child_observed_monotonic_ns": child_observed_monotonic_ns,
            "g1_completed_ns": g1_completed_ns,
        }.items()
    }
    if not (
        values["g1_spawn_requested_ns"]
        < values["parent_observed_monotonic_ns"]
        < values["g1_completed_ns"]
        and values["g1_spawn_requested_ns"]
        < values["child_observed_monotonic_ns"]
        < values["g1_completed_ns"]
    ):
        raise ContractValidationError("g1_observation_partial_order_invalid")


def validate_g1_invocation(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ContractValidationError("g1_invocation_must_be_object")
    schema = value.get("schema_version")
    if schema == G1_LIVE_INVOCATION_SCHEMA:
        if set(value) != {
            "schema_version",
            "mode",
            "execution_nonce",
            "supervisor_identity_birth_tuple",
            "g1_spawn_requested_ns",
        }:
            raise ContractValidationError("g1_live_invocation_fields_mismatch")
        if value["mode"] != "authorized_live":
            raise ContractValidationError("g1_live_invocation_mode_mismatch")
        _strict_execution_nonce(value["execution_nonce"])
        validate_process_birth_tuple(
            value["supervisor_identity_birth_tuple"],
            label="g1_invocation_supervisor_identity",
        )
        _strict_bounded_int(
            value["g1_spawn_requested_ns"],
            "g1_spawn_requested_ns",
            minimum=1,
            maximum=2**63 - 1,
        )
    elif schema == G1_SYNTHETIC_INVOCATION_SCHEMA:
        if set(value) != {"schema_version", "mode", "nonpromotion_marker"}:
            raise ContractValidationError("g1_synthetic_invocation_fields_mismatch")
        if (
            value["mode"] != "model_free_synthetic"
            or value["nonpromotion_marker"] != G1_NONPROMOTION_MARKER
        ):
            raise ContractValidationError("g1_synthetic_invocation_identity_mismatch")
    else:
        raise ContractValidationError("g1_invocation_schema_mismatch")
    return value


def _file_record(path: Path, *, display_path: str | None = None) -> dict[str, Any]:
    content = _read_regular_file_once(path, label="g1_bundle_file")
    return {
        "path": display_path if display_path is not None else path.as_posix(),
        "sha256": _sha256(content),
        "size_bytes": len(content),
        "regular_file": True,
        "symlink": False,
    }


def _validate_file_record(
    value: Any,
    *,
    expected_path: str | None = None,
    expected_sha256: str | None = None,
    expected_size: int | None = None,
    label: str,
) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != _FILE_RECORD_FIELDS:
        raise ContractValidationError(f"{label}_fields_mismatch")
    if (
        not isinstance(value["path"], str)
        or not value["path"]
        or value["regular_file"] is not True
        or value["symlink"] is not False
    ):
        raise ContractValidationError(f"{label}_type_mismatch")
    _strict_sha256(value["sha256"], f"{label}_sha256")
    _strict_positive_int(value["size_bytes"], f"{label}_size_bytes")
    if expected_path is not None and value["path"] != expected_path:
        raise ContractValidationError(f"{label}_path_mismatch")
    if expected_sha256 is not None and value["sha256"] != expected_sha256:
        raise ContractValidationError(f"{label}_sha256_mismatch")
    if expected_size is not None and value["size_bytes"] != expected_size:
        raise ContractValidationError(f"{label}_size_mismatch")
    return value


def _safe_member_name(name: str) -> str:
    path = PurePosixPath(name)
    if (
        not name
        or name.startswith("/")
        or "\\" in name
        or any(part in {"", ".", ".."} for part in path.parts)
    ):
        raise ContractValidationError(f"g1_bundle_member_path_invalid:{name}")
    return path.as_posix()


def _expected_member_names() -> list[str]:
    source_names = [relative.relative_to("src").as_posix() for relative in G1_SOURCE_FILES]
    evidence_names = [
        f"evidence_repo/{(G1_CANONICAL_RUN / relative).as_posix()}"
        for relative in G1_CANONICAL_RUN_FILES
    ]
    evidence_names.extend(
        [
            f"evidence_repo/{G1_CANONICAL_SPEC.as_posix()}",
            f"evidence_repo/{G1_CANONICAL_SOURCE.as_posix()}",
        ]
    )
    return sorted(["__main__.py", *source_names, *evidence_names])


def _zip_member(name: str, content: bytes, *, mode: int = 0o644) -> tuple[zipfile.ZipInfo, bytes]:
    normalized = _safe_member_name(name)
    info = zipfile.ZipInfo(normalized, _ZIP_TIMESTAMP)
    info.create_system = 3
    info.compress_type = zipfile.ZIP_STORED
    info.external_attr = (stat.S_IFREG | mode) << 16
    info.internal_attr = 0
    info.extra = b""
    info.comment = b""
    return info, content


def _relative_parts(path: str | Path, *, label: str) -> tuple[str, ...]:
    raw = path.as_posix() if isinstance(path, Path) else path
    lexical = PurePosixPath(raw)
    if (
        not raw
        or lexical.is_absolute()
        or "\\" in raw
        or any(part in {"", ".", ".."} for part in lexical.parts)
    ):
        raise ContractValidationError(f"{label}_invalid_relative_path")
    return lexical.parts


def _open_physical_directory(path: Path, *, label: str) -> int:
    if not path.is_absolute() or ".." in path.parts:
        raise ContractValidationError(f"{label}_must_be_normalized_absolute")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open("/", flags)
    try:
        for component in path.parts[1:]:
            next_fd = os.open(component, flags, dir_fd=fd)
            os.close(fd)
            fd = next_fd
        if not stat.S_ISDIR(os.fstat(fd).st_mode):
            raise ContractValidationError(f"{label}_not_directory")
        return fd
    except BaseException:
        os.close(fd)
        raise


def _open_directory_beneath(root_fd: int, relative: str | Path, *, label: str) -> int:
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.dup(root_fd)
    try:
        for component in _relative_parts(relative, label=label):
            next_fd = os.open(component, flags, dir_fd=fd)
            os.close(fd)
            fd = next_fd
        if not stat.S_ISDIR(os.fstat(fd).st_mode):
            raise ContractValidationError(f"{label}_not_directory")
        return fd
    except BaseException:
        os.close(fd)
        raise


def _read_fd_to_eof(fd: int, *, label: str) -> bytes:
    metadata = os.fstat(fd)
    if not stat.S_ISREG(metadata.st_mode):
        raise ContractValidationError(f"{label}_not_regular")
    chunks: list[bytes] = []
    observed = 0
    while True:
        chunk = os.read(fd, 65_536)
        if not chunk:
            break
        chunks.append(chunk)
        observed += len(chunk)
    if observed != metadata.st_size:
        raise ContractValidationError(f"{label}_size_changed_during_read")
    return b"".join(chunks)


def _read_regular_file_beneath(
    root_fd: int,
    relative: str | Path,
    *,
    label: str,
) -> bytes:
    parts = _relative_parts(relative, label=label)
    parent_fd = os.dup(root_fd)
    flags = os.O_RDONLY | os.O_CLOEXEC
    directory_flags = flags | os.O_DIRECTORY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
        directory_flags |= os.O_NOFOLLOW
    try:
        for component in parts[:-1]:
            next_fd = os.open(component, directory_flags, dir_fd=parent_fd)
            os.close(parent_fd)
            parent_fd = next_fd
        file_fd = os.open(parts[-1], flags, dir_fd=parent_fd)
        try:
            return _read_fd_to_eof(file_fd, label=label)
        finally:
            os.close(file_fd)
    finally:
        os.close(parent_fd)


def _regular_file_inventory_beneath(
    root_fd: int,
    relative_root: str | Path,
    *,
    label: str,
) -> list[str]:
    start_fd = _open_directory_beneath(root_fd, relative_root, label=label)
    files: list[str] = []

    def visit(directory_fd: int, prefix: PurePosixPath) -> None:
        for name in sorted(os.listdir(directory_fd)):
            metadata = os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
            relative = prefix / name
            if stat.S_ISLNK(metadata.st_mode):
                raise ContractValidationError(f"{label}_contains_symlink")
            if stat.S_ISREG(metadata.st_mode):
                files.append(relative.as_posix())
            elif stat.S_ISDIR(metadata.st_mode):
                flags = os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC
                if hasattr(os, "O_NOFOLLOW"):
                    flags |= os.O_NOFOLLOW
                child_fd = os.open(name, flags, dir_fd=directory_fd)
                try:
                    visit(child_fd, relative)
                finally:
                    os.close(child_fd)
            else:
                raise ContractValidationError(f"{label}_contains_special_file")

    try:
        visit(start_fd, PurePosixPath())
    finally:
        os.close(start_fd)
    return files


def _write_regular_file_no_symlinks(path: Path, content: bytes, *, label: str) -> None:
    if not path.is_absolute() or not path.name or ".." in path.parts:
        raise ContractValidationError(f"{label}_path_invalid")
    parent_fd = _open_physical_directory(path.parent, label=f"{label}_parent")
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        fd = os.open(path.name, flags, 0o644, dir_fd=parent_fd)
        try:
            _write_all(fd, content)
            os.fsync(fd)
        finally:
            os.close(fd)
        os.fsync(parent_fd)
    finally:
        os.close(parent_fd)


def write_canonical_json_file(path: Path, value: Any, *, label: str) -> None:
    _write_regular_file_no_symlinks(path, _canonical_json_bytes(value), label=label)


def write_raw_file(path: Path, content: bytes, *, label: str) -> None:
    _write_regular_file_no_symlinks(path, content, label=label)


def _archive_members(repo_root: Path, repo_fd: int) -> dict[str, bytes]:
    members: dict[str, bytes] = {}
    for relative in G1_SOURCE_FILES:
        archive_name = relative.relative_to("src").as_posix()
        members[archive_name] = _read_regular_file_beneath(
            repo_fd,
            relative,
            label="g1_bundle_source",
        )
    main_source = b"""from dynaremcp.ai_junior_pi_g1_bundle import child_main\n\nraise SystemExit(child_main())\n"""
    members["__main__.py"] = main_source
    observed_run_files = _regular_file_inventory_beneath(
        repo_fd,
        G1_CANONICAL_RUN,
        label="g1_bundle_canonical_run",
    )
    if observed_run_files != sorted(G1_CANONICAL_RUN_FILES):
        raise ContractValidationError("g1_bundle_canonical_run_inventory_mismatch")
    evidence_paths = [G1_CANONICAL_RUN / relative for relative in G1_CANONICAL_RUN_FILES]
    evidence_paths.extend((G1_CANONICAL_SPEC, G1_CANONICAL_SOURCE))
    for relative in evidence_paths:
        members[f"evidence_repo/{relative.as_posix()}"] = _read_regular_file_beneath(
            repo_fd,
            relative,
            label="g1_bundle_evidence",
        )
    if sorted(members) != _expected_member_names():
        raise ContractValidationError("g1_bundle_member_inventory_mismatch")
    return members


def _imports_from_source(source: bytes, *, source_path: str) -> list[str]:
    try:
        source_text = source.decode("utf-8")
        tree = ast.parse(source_text, filename=source_path)
    except (UnicodeDecodeError, SyntaxError) as exc:
        raise ContractValidationError("g1_bundle_source_import_parse_failed") from exc
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported.add("." * node.level + (node.module or ""))
    return sorted(imported)


def _source_import_closure(members: Mapping[str, bytes]) -> dict[str, list[str]]:
    closure: dict[str, list[str]] = {}
    bundled_modules = {
        relative.relative_to("src").with_suffix("").as_posix().replace("/", ".")
        for relative in G1_SOURCE_FILES
    }
    for relative in G1_SOURCE_FILES:
        member_name = relative.relative_to("src").as_posix()
        imported = _imports_from_source(
            members[member_name],
            source_path=relative.as_posix(),
        )
        project_imports = {
            name
            for name in imported
            if name.startswith("dynaremcp.") and name not in bundled_modules
        }
        if project_imports:
            raise ContractValidationError(
                "g1_bundle_unbundled_project_import:" + ",".join(sorted(project_imports))
            )
        closure[relative.as_posix()] = imported
    return closure


def build_g1_validator_bundle(repo_root: Path, output: Path, manifest_output: Path) -> dict[str, Any]:
    repo_fd = _open_physical_directory(repo_root, label="g1_bundle_repo_root")
    try:
        members = _archive_members(repo_root, repo_fd)
    finally:
        os.close(repo_fd)
    ordered = sorted(members)
    archive_buffer = io.BytesIO()
    with zipfile.ZipFile(
        archive_buffer,
        "w",
        compression=zipfile.ZIP_STORED,
        allowZip64=False,
    ) as archive:
        for name in ordered:
            info, content = _zip_member(name, members[name])
            archive.writestr(info, content)
    archive_bytes = archive_buffer.getvalue()
    expected_report = members[f"evidence_repo/{G1_EXPECTED_REPORT.as_posix()}"]
    source_inventory = {
        relative.as_posix(): {
            "path": relative.as_posix(),
            "sha256": _sha256(members[relative.relative_to("src").as_posix()]),
            "size_bytes": len(members[relative.relative_to("src").as_posix()]),
            "regular_file": True,
            "symlink": False,
        }
        for relative in G1_SOURCE_FILES
    }
    manifest = {
        "schema_version": G1_BUNDLE_MANIFEST_SCHEMA,
        "status": "DETERMINISTIC_SELF_CONTAINED_G1_VALIDATOR",
        "archive": {
            "path": G1_ARCHIVE_PATH.as_posix(),
            "sha256": _sha256(archive_bytes),
            "size_bytes": len(archive_bytes),
        },
        "members": [
            {
                "path": name,
                "sha256": _sha256(members[name]),
                "size_bytes": len(members[name]),
                "mode": "0644",
                "timestamp": "1980-01-01T00:00:00",
                "compression": "stored",
            }
            for name in ordered
        ],
        "source_inventory": source_inventory,
        "source_import_closure": _source_import_closure(members),
        "expected_report_sha256": _sha256(expected_report),
        "expected_report_bytes": len(expected_report),
        "recorded_repo_root": G1_RECORDED_REPO_ROOT,
        "recorded_repo_root_role": "historical_argv_reconstruction_only_not_filesystem_path",
        "builder_python": {
            "path": Path(sys.executable).resolve().as_posix(),
            "version": platform.python_version(),
        },
        "determinism": {
            "member_order": "lexicographic",
            "zip_timestamp": "1980-01-01T00:00:00",
            "compression": "stored",
            "absolute_builder_paths_embedded": False,
            "historical_absolute_path_preserved": True,
        },
        "runtime_guards": [
            "filesystem_outside_private_snapshot_forbidden",
            "filesystem_mutation_forbidden",
            "network_socket_forbidden",
            "subprocess_forbidden",
            "os_system_forbidden",
        ],
    }
    write_raw_file(output, archive_bytes, label="g1_bundle_archive_output")
    write_canonical_json_file(
        manifest_output,
        manifest,
        label="g1_bundle_manifest_output",
    )
    return manifest


def _read_regular_file_once(path: Path, *, label: str) -> bytes:
    if not path.is_absolute() or not path.name or ".." in path.parts:
        raise ContractValidationError(f"{label}_path_invalid")
    parent_fd = _open_physical_directory(path.parent, label=f"{label}_parent")
    flags = os.O_RDONLY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        fd = os.open(path.name, flags, dir_fd=parent_fd)
        try:
            return _read_fd_to_eof(fd, label=label)
        finally:
            os.close(fd)
    except OSError as exc:
        raise ContractValidationError(f"{label}_open_failed:{exc.errno}") from exc
    finally:
        os.close(parent_fd)


def _validate_manifest_identity(manifest: Mapping[str, Any]) -> None:
    expected_fields = {
        "schema_version",
        "status",
        "archive",
        "members",
        "source_inventory",
        "source_import_closure",
        "expected_report_sha256",
        "expected_report_bytes",
        "recorded_repo_root",
        "recorded_repo_root_role",
        "builder_python",
        "determinism",
        "runtime_guards",
    }
    if set(manifest) != expected_fields:
        raise ContractValidationError("g1_bundle_manifest_fields_mismatch")
    if (
        manifest["schema_version"] != G1_BUNDLE_MANIFEST_SCHEMA
        or manifest["status"] != "DETERMINISTIC_SELF_CONTAINED_G1_VALIDATOR"
        or manifest["recorded_repo_root"] != G1_RECORDED_REPO_ROOT
        or manifest["recorded_repo_root_role"]
        != "historical_argv_reconstruction_only_not_filesystem_path"
        or manifest["determinism"]
        != {
            "member_order": "lexicographic",
            "zip_timestamp": "1980-01-01T00:00:00",
            "compression": "stored",
            "absolute_builder_paths_embedded": False,
            "historical_absolute_path_preserved": True,
        }
        or manifest["runtime_guards"]
        != [
            "filesystem_outside_private_snapshot_forbidden",
            "filesystem_mutation_forbidden",
            "network_socket_forbidden",
            "subprocess_forbidden",
            "os_system_forbidden",
        ]
    ):
        raise ContractValidationError("g1_bundle_manifest_identity_mismatch")
    builder_python = manifest["builder_python"]
    if (
        not isinstance(builder_python, dict)
        or set(builder_python) != {"path", "version"}
        or not isinstance(builder_python["path"], str)
        or not builder_python["path"]
        or not isinstance(builder_python["version"], str)
        or not builder_python["version"]
    ):
        raise ContractValidationError("g1_bundle_builder_python_invalid")
    source_inventory = manifest["source_inventory"]
    expected_source_paths = {path.as_posix() for path in G1_SOURCE_FILES}
    if not isinstance(source_inventory, dict) or set(source_inventory) != expected_source_paths:
        raise ContractValidationError("g1_bundle_source_inventory_mismatch")
    for path, record in source_inventory.items():
        _validate_file_record(record, expected_path=path, label="g1_bundle_source_record")
    source_import_closure = manifest["source_import_closure"]
    if (
        not isinstance(source_import_closure, dict)
        or set(source_import_closure) != expected_source_paths
        or any(
            not isinstance(imports, list)
            or imports != sorted(set(imports))
            or any(not isinstance(name, str) or not name for name in imports)
            for imports in source_import_closure.values()
        )
    ):
        raise ContractValidationError("g1_bundle_source_import_closure_invalid")


def validate_g1_validator_bundle_bytes(
    archive_bytes: bytes,
    manifest: Mapping[str, Any],
) -> dict[str, Any]:
    if not isinstance(archive_bytes, bytes) or not archive_bytes:
        raise ContractValidationError("g1_bundle_archive_bytes_invalid")
    _validate_manifest_identity(manifest)
    archive_record = manifest["archive"]
    if (
        not isinstance(archive_record, dict)
        or set(archive_record) != {"path", "sha256", "size_bytes"}
        or archive_record.get("path") != G1_ARCHIVE_PATH.as_posix()
        or archive_record.get("sha256") != _sha256(archive_bytes)
        or archive_record.get("size_bytes") != len(archive_bytes)
    ):
        raise ContractValidationError("g1_bundle_archive_record_mismatch")
    rows = manifest["members"]
    if not isinstance(rows, list) or not rows:
        raise ContractValidationError("g1_bundle_member_manifest_invalid")
    if any(not isinstance(row, dict) or set(row) != _MEMBER_RECORD_FIELDS for row in rows):
        raise ContractValidationError("g1_bundle_member_manifest_fields_mismatch")
    expected_names = [row["path"] for row in rows]
    if expected_names != _expected_member_names():
        raise ContractValidationError("g1_bundle_member_manifest_order_invalid")
    member_contents: dict[str, bytes] = {}
    try:
        with zipfile.ZipFile(io.BytesIO(archive_bytes), "r") as archive:
            infos = archive.infolist()
            names = [info.filename for info in infos]
            if names != expected_names or len(names) != len(set(names)):
                raise ContractValidationError("g1_bundle_archive_member_set_mismatch")
            for info, row in zip(infos, rows, strict=True):
                _safe_member_name(info.filename)
                mode = (info.external_attr >> 16) & 0o177777
                if (
                    info.date_time != _ZIP_TIMESTAMP
                    or info.compress_type != zipfile.ZIP_STORED
                    or info.create_system != 3
                    or not stat.S_ISREG(mode)
                    or stat.S_IMODE(mode) != 0o644
                    or info.flag_bits != 0
                    or info.internal_attr != 0
                    or info.extra != b""
                    or info.comment != b""
                ):
                    raise ContractValidationError("g1_bundle_archive_member_metadata_mismatch")
                content = archive.read(info)
                member_contents[info.filename] = content
                expected_row = {
                    "path": info.filename,
                    "sha256": _sha256(content),
                    "size_bytes": len(content),
                    "mode": "0644",
                    "timestamp": "1980-01-01T00:00:00",
                    "compression": "stored",
                }
                if row != expected_row:
                    raise ContractValidationError("g1_bundle_archive_member_hash_mismatch")
    except ContractValidationError:
        raise
    except (OSError, EOFError, RuntimeError, zipfile.BadZipFile) as exc:
        raise ContractValidationError("g1_bundle_archive_invalid") from exc
    member_records = {row["path"]: row for row in rows}
    for source_path, source_record in manifest["source_inventory"].items():
        member_path = PurePosixPath(source_path).relative_to("src").as_posix()
        member_record = member_records[member_path]
        if (
            source_record["sha256"] != member_record["sha256"]
            or source_record["size_bytes"] != member_record["size_bytes"]
        ):
            raise ContractValidationError("g1_bundle_source_member_binding_mismatch")
        if manifest["source_import_closure"][source_path] != _imports_from_source(
            member_contents[member_path],
            source_path=source_path,
        ):
            raise ContractValidationError("g1_bundle_source_import_closure_mismatch")
    _strict_sha256(manifest["expected_report_sha256"], "g1_bundle_expected_report_sha256")
    _strict_positive_int(manifest["expected_report_bytes"], "g1_bundle_expected_report_bytes")
    expected_report_name = f"evidence_repo/{G1_EXPECTED_REPORT.as_posix()}"
    expected_report_row = next(row for row in rows if row["path"] == expected_report_name)
    if (
        expected_report_row["sha256"] != manifest["expected_report_sha256"]
        or expected_report_row["size_bytes"] != manifest["expected_report_bytes"]
    ):
        raise ContractValidationError("g1_bundle_expected_report_binding_mismatch")
    return dict(manifest)


def validate_g1_validator_bundle(archive_path: Path, manifest: Mapping[str, Any]) -> dict[str, Any]:
    archive_bytes = _read_regular_file_once(archive_path, label="g1_bundle_archive")
    return validate_g1_validator_bundle_bytes(archive_bytes, manifest)


def validate_expected_g1_report(value: Any) -> dict[str, Any]:
    expected_fields = {
        "schema_version",
        "status",
        "result_label",
        "conditions",
        "pass_count",
        "fail_count",
        "errors",
        "non_claims",
        "trust_boundary",
    }
    if not isinstance(value, dict) or set(value) != expected_fields:
        raise ContractValidationError("g1_expected_report_fields_mismatch")
    conditions = value["conditions"]
    if (
        value["schema_version"] != "ai_junior_pi_final_g1_validation.v1"
        or value["status"] != "PASS"
        or value["result_label"] != "engineering_closed_loop_pass_not_live_product_evidence"
        or value["pass_count"] != 8
        or value["fail_count"] != 0
        or value["errors"] != []
        or not isinstance(value["non_claims"], list)
        or not value["non_claims"]
        or any(not isinstance(item, str) or not item for item in value["non_claims"])
        or not isinstance(value["trust_boundary"], str)
        or not value["trust_boundary"]
        or not isinstance(conditions, list)
        or len(conditions) != 8
    ):
        raise ContractValidationError("g1_expected_report_identity_mismatch")
    if [row.get("condition_id") for row in conditions if isinstance(row, dict)] != (
        _EXPECTED_G1_CONDITION_IDS
    ):
        raise ContractValidationError("g1_expected_report_condition_order_mismatch")
    for row in conditions:
        if (
            not isinstance(row, dict)
            or set(row) != {"condition_id", "status", "evidence"}
            or row["status"] != "PASS"
            or not isinstance(row["evidence"], dict)
            or not row["evidence"]
        ):
            raise ContractValidationError("g1_expected_report_condition_invalid")
    return value


def build_candidate_binding(
    *,
    archive_path: Path,
    manifest_path: Path,
    manifest: Mapping[str, Any],
    python_executable: Path,
    expected_report: Mapping[str, Any],
) -> dict[str, Any]:
    archive_bytes = _read_regular_file_once(archive_path, label="g1_candidate_archive")
    manifest_bytes = _read_regular_file_once(manifest_path, label="g1_candidate_manifest")
    if manifest_bytes != _canonical_json_bytes(manifest):
        raise ContractValidationError("g1_candidate_manifest_bytes_not_canonical")
    validate_g1_validator_bundle_bytes(archive_bytes, manifest)
    validate_expected_g1_report(dict(expected_report))
    archive_record = {
        "path": G1_ARCHIVE_PATH.as_posix(),
        "sha256": _sha256(archive_bytes),
        "size_bytes": len(archive_bytes),
        "regular_file": True,
        "symlink": False,
    }
    manifest_record = {
        "path": G1_MANIFEST_PATH.as_posix(),
        "sha256": _sha256(manifest_bytes),
        "size_bytes": len(manifest_bytes),
        "regular_file": True,
        "symlink": False,
    }
    python_record = _file_record(python_executable.resolve())
    argv = [
        python_executable.resolve().as_posix(),
        "-I",
        "-S",
        f"/proc/self/fd/{G1_FIXED_ARCHIVE_FD}",
    ]
    return {
        "schema_version": G1_CANDIDATE_BINDING_SCHEMA,
        "status": "NON_AUTHORIZING_P4A_CANDIDATE_BINDING",
        "archive": archive_record,
        "manifest": manifest_record,
        "embedded_snapshot_inventory": [
            {"path": row["path"], "sha256": row["sha256"], "size_bytes": row["size_bytes"]}
            for row in manifest["members"]
            if str(row["path"]).startswith("evidence_repo/")
        ],
        "expected_report_sha256": manifest["expected_report_sha256"],
        "expected_report": dict(expected_report),
        "interpreter": python_record,
        "interpreter_version": platform.python_version(),
        "child_argv": argv,
        "child_argv_sha256": _sha256(_canonical_json_bytes(argv)),
        "environment": dict(G1_CHILD_ENVIRONMENT),
        "private_cwd_policy": "fresh_mode_0700_outside_repository",
        "fixed_validator_fd": G1_FIXED_ARCHIVE_FD,
        "fixed_invocation_fd": G1_FIXED_INVOCATION_FD,
        "required_seal_mask": G1_REQUIRED_SEALS,
        "close_fds": True,
        "pass_fds": [G1_FIXED_ARCHIVE_FD, G1_FIXED_INVOCATION_FD],
        "stdin": "DEVNULL",
        "stdout_limit_bytes": G1_STDOUT_LIMIT,
        "stderr_limit_bytes": G1_STDERR_LIMIT,
        "timeout_seconds": G1_TIMEOUT_SECONDS,
        "canonical_packet_written": False,
        "authorization_request_written": False,
        "authorizes_phase4b": False,
        "next_engineering_phase": "P4A-5",
        "earliest_authorization_packet_freeze": "P4A-7",
        "future_packet_status": "INCOMPLETE_PENDING_P4A5_P4A6_P4A7_ARTIFACTS",
    }


def validate_candidate_binding(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ContractValidationError("g1_candidate_binding_must_be_object")
    required = {
        "schema_version",
        "status",
        "archive",
        "manifest",
        "embedded_snapshot_inventory",
        "expected_report_sha256",
        "expected_report",
        "interpreter",
        "interpreter_version",
        "child_argv",
        "child_argv_sha256",
        "environment",
        "private_cwd_policy",
        "fixed_validator_fd",
        "fixed_invocation_fd",
        "required_seal_mask",
        "close_fds",
        "pass_fds",
        "stdin",
        "stdout_limit_bytes",
        "stderr_limit_bytes",
        "timeout_seconds",
        "canonical_packet_written",
        "authorization_request_written",
        "authorizes_phase4b",
        "next_engineering_phase",
        "earliest_authorization_packet_freeze",
        "future_packet_status",
    }
    if set(value) != required:
        raise ContractValidationError("g1_candidate_binding_fields_mismatch")
    if (
        value["schema_version"] != G1_CANDIDATE_BINDING_SCHEMA
        or value["status"] != "NON_AUTHORIZING_P4A_CANDIDATE_BINDING"
        or value["canonical_packet_written"] is not False
        or value["authorization_request_written"] is not False
        or value["authorizes_phase4b"] is not False
        or value["next_engineering_phase"] != "P4A-5"
        or value["earliest_authorization_packet_freeze"] != "P4A-7"
        or value["future_packet_status"]
        != "INCOMPLETE_PENDING_P4A5_P4A6_P4A7_ARTIFACTS"
        or value["close_fds"] is not True
        or value["pass_fds"] != [G1_FIXED_ARCHIVE_FD, G1_FIXED_INVOCATION_FD]
        or value["fixed_validator_fd"] != G1_FIXED_ARCHIVE_FD
        or value["fixed_invocation_fd"] != G1_FIXED_INVOCATION_FD
        or value["required_seal_mask"] != G1_REQUIRED_SEALS
        or value["stdin"] != "DEVNULL"
        or value["environment"] != G1_CHILD_ENVIRONMENT
        or value["private_cwd_policy"] != "fresh_mode_0700_outside_repository"
        or value["stdout_limit_bytes"] != G1_STDOUT_LIMIT
        or value["stderr_limit_bytes"] != G1_STDERR_LIMIT
        or value["timeout_seconds"] != G1_TIMEOUT_SECONDS
    ):
        raise ContractValidationError("g1_candidate_binding_boundary_mismatch")
    archive_record = _validate_file_record(
        value["archive"],
        expected_path=G1_ARCHIVE_PATH.as_posix(),
        label="g1_candidate_archive",
    )
    manifest_record = _validate_file_record(
        value["manifest"],
        expected_path=G1_MANIFEST_PATH.as_posix(),
        label="g1_candidate_manifest",
    )
    interpreter_record = _validate_file_record(
        value["interpreter"],
        label="g1_candidate_interpreter",
    )
    expected_argv = [
        interpreter_record["path"],
        "-I",
        "-S",
        f"/proc/self/fd/{G1_FIXED_ARCHIVE_FD}",
    ]
    if (
        value["child_argv"] != expected_argv
        or value["child_argv_sha256"] != _sha256(_canonical_json_bytes(expected_argv))
        or not isinstance(value["interpreter_version"], str)
        or not value["interpreter_version"]
    ):
        raise ContractValidationError("g1_candidate_interpreter_binding_mismatch")
    _strict_sha256(archive_record["sha256"], "g1_candidate_archive_sha256")
    _strict_sha256(manifest_record["sha256"], "g1_candidate_manifest_sha256")
    inventory = value["embedded_snapshot_inventory"]
    if not isinstance(inventory, list) or not inventory:
        raise ContractValidationError("g1_candidate_inventory_invalid")
    expected_inventory_paths = [
        name for name in _expected_member_names() if name.startswith("evidence_repo/")
    ]
    if [row.get("path") for row in inventory if isinstance(row, dict)] != expected_inventory_paths:
        raise ContractValidationError("g1_candidate_inventory_order_mismatch")
    for row in inventory:
        if (
            not isinstance(row, dict)
            or set(row) != {"path", "sha256", "size_bytes"}
            or _safe_member_name(row["path"]) != row["path"]
        ):
            raise ContractValidationError("g1_candidate_inventory_row_invalid")
        _strict_sha256(row["sha256"], "g1_candidate_inventory_sha256")
        _strict_positive_int(row["size_bytes"], "g1_candidate_inventory_size")
    _strict_sha256(value["expected_report_sha256"], "g1_candidate_expected_report_sha256")
    validate_expected_g1_report(value["expected_report"])
    if _sha256(_canonical_json_bytes(value["expected_report"])) != value["expected_report_sha256"]:
        raise ContractValidationError("g1_candidate_expected_report_hash_mismatch")
    return value


def packet_validator_binding(candidate: Mapping[str, Any]) -> dict[str, Any]:
    validated = validate_candidate_binding(dict(candidate))
    result = {
        key: copy_value
        for key, copy_value in validated.items()
        if key in _RUNTIME_BINDING_FIELDS
    }
    result["schema_version"] = G1_PACKET_VALIDATOR_SCHEMA
    result["status"] = "FROZEN_G1_VALIDATOR_RUNTIME_BINDING"
    return result


def validate_packet_validator_binding(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != _RUNTIME_BINDING_FIELDS:
        raise ContractValidationError("g1_packet_validator_fields_mismatch")
    if (
        value["schema_version"] != G1_PACKET_VALIDATOR_SCHEMA
        or value["status"] != "FROZEN_G1_VALIDATOR_RUNTIME_BINDING"
    ):
        raise ContractValidationError("g1_packet_validator_identity_mismatch")
    candidate_shape = {
        **value,
        "schema_version": G1_CANDIDATE_BINDING_SCHEMA,
        "status": "NON_AUTHORIZING_P4A_CANDIDATE_BINDING",
        "canonical_packet_written": False,
        "authorization_request_written": False,
        "authorizes_phase4b": False,
        "next_engineering_phase": "P4A-5",
        "earliest_authorization_packet_freeze": "P4A-7",
        "future_packet_status": "INCOMPLETE_PENDING_P4A5_P4A6_P4A7_ARTIFACTS",
    }
    validate_candidate_binding(candidate_shape)
    return value


def validate_runtime_binding(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ContractValidationError("g1_runtime_binding_must_be_object")
    if value.get("schema_version") == G1_CANDIDATE_BINDING_SCHEMA:
        return validate_candidate_binding(value)
    if value.get("schema_version") == G1_PACKET_VALIDATOR_SCHEMA:
        return validate_packet_validator_binding(value)
    raise ContractValidationError("g1_runtime_binding_schema_mismatch")


def validate_candidate_against_manifest(
    candidate: Mapping[str, Any],
    *,
    manifest: Mapping[str, Any],
    manifest_bytes: bytes,
    archive_bytes: bytes,
) -> dict[str, Any]:
    value = validate_runtime_binding(dict(candidate))
    if manifest_bytes != _canonical_json_bytes(manifest):
        raise ContractValidationError("g1_candidate_manifest_bytes_not_canonical")
    validate_g1_validator_bundle_bytes(archive_bytes, manifest)
    expected_inventory = [
        {"path": row["path"], "sha256": row["sha256"], "size_bytes": row["size_bytes"]}
        for row in manifest["members"]
        if row["path"].startswith("evidence_repo/")
    ]
    if (
        value["archive"]["sha256"] != _sha256(archive_bytes)
        or value["archive"]["size_bytes"] != len(archive_bytes)
        or value["manifest"]["sha256"] != _sha256(manifest_bytes)
        or value["manifest"]["size_bytes"] != len(manifest_bytes)
        or value["embedded_snapshot_inventory"] != expected_inventory
        or value["expected_report_sha256"] != manifest["expected_report_sha256"]
    ):
        raise ContractValidationError("g1_candidate_manifest_binding_mismatch")
    return value


def _write_all(fd: int, content: bytes) -> None:
    offset = 0
    while offset < len(content):
        written = os.write(fd, content[offset:])
        if written <= 0:
            raise ContractValidationError("g1_validator_memfd_short_write")
        offset += written


def _fd_is_open(fd: int) -> bool:
    try:
        fcntl.fcntl(fd, fcntl.F_GETFD)
        return True
    except OSError as exc:
        if exc.errno == errno.EBADF:
            return False
        raise


@contextmanager
def sealed_archive_fd_bytes(
    content: bytes,
    *,
    fixed_fd: int = G1_FIXED_ARCHIVE_FD,
) -> Iterator[int]:
    if not isinstance(content, bytes) or not content:
        raise ContractValidationError("g1_validator_archive_bytes_invalid")
    if isinstance(fixed_fd, bool) or not isinstance(fixed_fd, int) or fixed_fd < 3:
        raise ContractValidationError("g1_validator_fixed_fd_invalid")
    if _fd_is_open(fixed_fd):
        raise ContractValidationError("g1_validator_fixed_fd_collision")
    source_hash = _sha256(content)
    fd = os.memfd_create("phase4-g1-validator", os.MFD_ALLOW_SEALING)
    try:
        _write_all(fd, content)
        os.lseek(fd, 0, os.SEEK_SET)
        copied = b""
        while len(copied) < len(content):
            chunk = os.read(fd, min(65_536, len(content) - len(copied)))
            if not chunk:
                break
            copied += chunk
        if len(copied) != len(content) or _sha256(copied) != source_hash:
            raise ContractValidationError("g1_validator_memfd_copy_mismatch")
        fcntl.fcntl(fd, fcntl.F_ADD_SEALS, G1_REQUIRED_SEALS)
        if fcntl.fcntl(fd, fcntl.F_GET_SEALS) != G1_REQUIRED_SEALS:
            raise ContractValidationError("g1_validator_memfd_seals_mismatch")
        if fd != fixed_fd:
            os.dup2(fd, fixed_fd, inheritable=False)
            os.close(fd)
            fd = fixed_fd
        os.set_inheritable(fd, False)
        if fcntl.fcntl(fd, fcntl.F_GET_SEALS) != G1_REQUIRED_SEALS:
            raise ContractValidationError("g1_validator_fixed_fd_seals_mismatch")
        yield fd
    finally:
        try:
            os.close(fd)
        except OSError:
            pass


@contextmanager
def sealed_archive_fd(archive_path: Path, *, fixed_fd: int = G1_FIXED_ARCHIVE_FD) -> Iterator[int]:
    content = _read_regular_file_once(archive_path, label="g1_validator_archive")
    with sealed_archive_fd_bytes(content, fixed_fd=fixed_fd) as fd:
        yield fd


@contextmanager
def sealed_invocation_fd_bytes(content: bytes) -> Iterator[int]:
    if not isinstance(content, bytes) or not content:
        raise ContractValidationError("g1_invocation_bytes_invalid")
    with sealed_archive_fd_bytes(content, fixed_fd=G1_FIXED_INVOCATION_FD) as fd:
        yield fd


def _strict_json_object_bytes(raw: bytes, *, label: str) -> dict[str, Any]:
    def reject_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        value: dict[str, Any] = {}
        for key, item in pairs:
            if key in value:
                raise ContractValidationError(f"{label}_duplicate_member")
            value[key] = item
        return value

    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=reject_duplicates)
    except ContractValidationError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError(f"{label}_invalid_json") from exc
    if not isinstance(value, dict) or raw != _canonical_json_bytes(value):
        raise ContractValidationError(f"{label}_not_canonical_object")
    return value


def _synthetic_invocation() -> dict[str, Any]:
    return {
        "schema_version": G1_SYNTHETIC_INVOCATION_SCHEMA,
        "mode": "model_free_synthetic",
        "nonpromotion_marker": G1_NONPROMOTION_MARKER,
    }


def _validate_live_output_envelope(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != {
        "schema_version",
        "mode",
        "execution_nonce",
        "child_identity",
        "report",
    }:
        raise ContractValidationError("g1_live_output_fields_mismatch")
    if (
        value["schema_version"] != G1_LIVE_OUTPUT_SCHEMA
        or value["mode"] != "authorized_live"
    ):
        raise ContractValidationError("g1_live_output_identity_mismatch")
    _strict_execution_nonce(value["execution_nonce"])
    validate_process_observation(value["child_identity"], label="g1_child_identity")
    validate_expected_g1_report(value["report"])
    return value


def _validate_synthetic_output_envelope(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != {
        "schema_version",
        "mode",
        "nonpromotion_marker",
        "report",
    }:
        raise ContractValidationError("g1_synthetic_output_fields_mismatch")
    if (
        value["schema_version"] != G1_SYNTHETIC_OUTPUT_SCHEMA
        or value["mode"] != "model_free_synthetic"
        or value["nonpromotion_marker"] != G1_NONPROMOTION_MARKER
    ):
        raise ContractValidationError("g1_synthetic_output_identity_mismatch")
    validate_expected_g1_report(value["report"])
    return value


def _bounded_pipe_reader(pipe: Any, limit: int, result: dict[str, Any], key: str) -> None:
    content = bytearray()
    try:
        while True:
            chunk = pipe.read(16_384)
            if not chunk:
                break
            if not isinstance(chunk, bytes):
                raise ContractValidationError("g1_validator_pipe_not_bytes")
            remaining = limit + 1 - len(content)
            if remaining > 0:
                content.extend(chunk[:remaining])
            if len(content) > limit:
                result[f"{key}_limit_exceeded"] = True
                break
    except BaseException:
        result[f"{key}_read_failed"] = True
    finally:
        result[key] = bytes(content)


def _bounded_communicate(
    process: subprocess.Popen[bytes],
) -> tuple[bytes, bytes, bool, bool]:
    result: dict[str, Any] = {}
    stdout_thread = threading.Thread(
        target=_bounded_pipe_reader,
        args=(process.stdout, G1_STDOUT_LIMIT, result, "stdout"),
        daemon=True,
    )
    stderr_thread = threading.Thread(
        target=_bounded_pipe_reader,
        args=(process.stderr, G1_STDERR_LIMIT, result, "stderr"),
        daemon=True,
    )
    stdout_thread.start()
    stderr_thread.start()
    timed_out = False
    deadline = time.monotonic() + G1_TIMEOUT_SECONDS
    while process.poll() is None:
        if any(key.endswith(("_limit_exceeded", "_read_failed")) for key in result):
            process.kill()
            process.wait()
            break
        if time.monotonic() >= deadline:
            timed_out = True
            process.kill()
            process.wait()
            break
        time.sleep(0.01)
    stdout_thread.join(timeout=5)
    stderr_thread.join(timeout=5)
    capture_failed = (
        stdout_thread.is_alive()
        or stderr_thread.is_alive()
        or any(key.endswith(("_limit_exceeded", "_read_failed")) for key in result)
    )
    if stdout_thread.is_alive() or stderr_thread.is_alive():
        if process.poll() is None:
            process.kill()
            process.wait()
    return result.get("stdout", b""), result.get("stderr", b""), timed_out, capture_failed


def run_g1_validator(
    *,
    repo_root: Path,
    archive_path: Path,
    manifest_path: Path | None = None,
    manifest: Mapping[str, Any],
    candidate: Mapping[str, Any],
    packet_sha256: str | None,
    supervisor_pid: int | None,
    mode: str,
    execution_nonce: str | None = None,
    supervisor_identity: Mapping[str, Any] | None = None,
    g1_spawn_requested_ns: int | None = None,
    next_stage: Callable[[], int] | None = None,
    process_observer: Callable[[subprocess.Popen[bytes]], None] | None = None,
) -> tuple[dict[str, Any], bytes, bytes]:
    archive_bytes = _read_regular_file_once(archive_path, label="g1_validator_archive")
    retained_manifest_path = (
        repo_root / G1_MANIFEST_PATH if manifest_path is None else manifest_path
    )
    manifest_bytes = _read_regular_file_once(
        retained_manifest_path,
        label="g1_validator_manifest",
    )
    validate_candidate_against_manifest(
        candidate,
        manifest=manifest,
        manifest_bytes=manifest_bytes,
        archive_bytes=archive_bytes,
    )
    interpreter_path = Path(candidate["interpreter"]["path"])
    interpreter_bytes = _read_regular_file_once(
        interpreter_path,
        label="g1_validator_interpreter",
    )
    if (
        _sha256(interpreter_bytes) != candidate["interpreter"]["sha256"]
        or len(interpreter_bytes) != candidate["interpreter"]["size_bytes"]
        or platform.python_version() != candidate["interpreter_version"]
    ):
        raise ContractValidationError("g1_validator_interpreter_drift")
    if mode == "authorized_live":
        if (
            execution_nonce is None
            or supervisor_identity is None
            or g1_spawn_requested_ns is None
            or next_stage is None
        ):
            raise ContractValidationError("g1_live_execution_context_missing")
        _strict_execution_nonce(execution_nonce)
        validated_supervisor = validate_process_observation(
            dict(supervisor_identity),
            label="g1_supervisor_identity",
        )
        if validated_supervisor["pid"] != supervisor_pid:
            raise ContractValidationError("g1_supervisor_pid_binding_mismatch")
        _strict_bounded_int(
            g1_spawn_requested_ns,
            "g1_spawn_requested_ns",
            minimum=1,
            maximum=2**63 - 1,
        )
        if g1_spawn_requested_ns <= validated_supervisor["observed_monotonic_ns"]:
            raise ContractValidationError("g1_spawn_before_supervisor_identity")
        invocation = {
            "schema_version": G1_LIVE_INVOCATION_SCHEMA,
            "mode": "authorized_live",
            "execution_nonce": execution_nonce,
            "supervisor_identity_birth_tuple": process_birth_tuple(validated_supervisor),
            "g1_spawn_requested_ns": g1_spawn_requested_ns,
        }
    elif mode == "model_free_synthetic":
        if any(
            value is not None
            for value in (
                execution_nonce,
                supervisor_identity,
                g1_spawn_requested_ns,
                next_stage,
                packet_sha256,
                supervisor_pid,
            )
        ):
            raise ContractValidationError("g1_synthetic_execution_forbids_live_context")
        validated_supervisor = None
        invocation = _synthetic_invocation()
    else:
        raise ContractValidationError("g1_execution_mode_invalid")
    validate_g1_invocation(invocation)
    invocation_bytes = _canonical_json_bytes(invocation)
    started_at = datetime.now(timezone.utc)
    started = time.monotonic()
    process: subprocess.Popen[bytes] | None = None
    timed_out = False
    error_code: str | None = None
    stdout = b""
    stderr = b""
    private_cwd_record: dict[str, Any] | None = None
    parent_identity: dict[str, Any] | None = None
    child_identity: dict[str, Any] | None = None
    g1_completed_ns: int | None = None
    with tempfile.TemporaryDirectory(prefix="phase4-g1-cwd-", dir="/tmp") as temporary:
        cwd = Path(temporary)
        cwd.chmod(0o700)
        cwd_metadata = cwd.lstat()
        if (
            stat.S_ISLNK(cwd_metadata.st_mode)
            or not stat.S_ISDIR(cwd_metadata.st_mode)
            or stat.S_IMODE(cwd_metadata.st_mode) != 0o700
            or cwd.is_relative_to(repo_root)
        ):
            raise ContractValidationError("g1_validator_cwd_inside_repository")
        private_cwd_record = {
            "path_exposed_to_child": False,
            "mode": "0700",
            "device": cwd_metadata.st_dev,
            "inode": cwd_metadata.st_ino,
            "outside_repository": True,
        }
        with sealed_archive_fd_bytes(archive_bytes) as archive_fd:
            with sealed_invocation_fd_bytes(invocation_bytes) as invocation_fd:
                if [archive_fd, invocation_fd] != candidate["pass_fds"]:
                    raise ContractValidationError("g1_validator_descriptor_binding_mismatch")
                argv = list(candidate["child_argv"])
                try:
                    process = subprocess.Popen(
                        argv,
                        cwd=cwd,
                        env=dict(candidate["environment"]),
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        shell=False,
                        close_fds=True,
                        pass_fds=tuple(candidate["pass_fds"]),
                        start_new_session=True,
                    )
                    if process_observer is not None:
                        process_observer(process)
                    if mode == "authorized_live":
                        assert validated_supervisor is not None and next_stage is not None
                        parent_identity = observe_process_identity(
                            process.pid,
                            boot_id_sha256=validated_supervisor["boot_id_sha256"],
                            process=process,
                            monotonic_ns=next_stage,
                        )
                    stdout, stderr, timed_out, capture_failed = _bounded_communicate(process)
                    if capture_failed:
                        error_code = "phase_04_g1_validator_output_limit_exceeded"
                except BaseException:
                    error_code = "phase_04_g1_validator_launch_failed"
                    if process is not None and process.poll() is None:
                        process.kill()
                        process.wait()
                finally:
                    if mode == "authorized_live" and next_stage is not None:
                        g1_completed_ns = next_stage()
    ended_at = datetime.now(timezone.utc)
    wall_time = round(time.monotonic() - started, 6)
    output_limit = len(stdout) > G1_STDOUT_LIMIT or len(stderr) > G1_STDERR_LIMIT
    output_envelope: dict[str, Any] | None = None
    derived: dict[str, Any] | None = None
    if not output_limit and not timed_out and error_code is None:
        try:
            output_envelope = _strict_json_object_bytes(
                stdout,
                label="g1_validator_output",
            )
            if mode == "authorized_live":
                _validate_live_output_envelope(output_envelope)
                if output_envelope["execution_nonce"] != execution_nonce:
                    raise ContractValidationError("g1_child_nonce_mismatch")
                child_identity = output_envelope["child_identity"]
            else:
                _validate_synthetic_output_envelope(output_envelope)
            derived = output_envelope["report"]
        except (ContractValidationError, UnicodeDecodeError, json.JSONDecodeError, ValueError):
            error_code = "phase_04_g1_validator_output_invalid"
    expected = candidate["expected_report"]
    common_passed = (
        process is not None
        and process.returncode == 0
        and not timed_out
        and not output_limit
        and error_code is None
        and stderr == b""
        and derived == expected
        and expected.get("schema_version") == "ai_junior_pi_final_g1_validation.v1"
        and expected.get("status") == "PASS"
        and expected.get("pass_count") == 8
        and expected.get("fail_count") == 0
        and expected.get("errors") == []
    )
    derived_bytes = _canonical_json_bytes(derived) if derived is not None else b""
    common = {
        "candidate_binding_sha256": _sha256(_canonical_json_bytes(candidate)),
        "archive_sha256": _sha256(archive_bytes),
        "manifest_sha256": _sha256(manifest_bytes),
        "expected_report_sha256": candidate["expected_report_sha256"],
        "derived_report_sha256": _sha256(derived_bytes) if derived is not None else None,
        "derived_report": derived,
        "invocation_sha256": _sha256(invocation_bytes),
        "output_envelope": output_envelope,
        "argv": list(candidate["child_argv"]),
        "argv_sha256": candidate["child_argv_sha256"],
        "private_cwd": private_cwd_record,
        "environment": dict(candidate["environment"]),
        "close_fds": candidate["close_fds"],
        "pass_fds": list(candidate["pass_fds"]),
        "required_seal_mask": candidate["required_seal_mask"],
        "verified_seal_mask": candidate["required_seal_mask"],
        "started_at": started_at.isoformat(),
        "ended_at": ended_at.isoformat(),
        "wall_time_seconds": wall_time,
        "timeout_seconds": candidate["timeout_seconds"],
        "timed_out": timed_out,
        "returncode": process.returncode if process is not None else None,
        "stdout_sha256": _sha256(stdout),
        "stdout_bytes": len(stdout),
        "stdout_limit_bytes": candidate["stdout_limit_bytes"],
        "stderr_sha256": _sha256(stderr),
        "stderr_bytes": len(stderr),
        "stderr_limit_bytes": candidate["stderr_limit_bytes"],
        "output_limit_exceeded": output_limit,
        "error_code": error_code,
    }
    if mode == "authorized_live":
        live_passed = False
        if (
            common_passed
            and parent_identity is not None
            and child_identity is not None
            and g1_completed_ns is not None
            and validated_supervisor is not None
            and g1_spawn_requested_ns is not None
        ):
            try:
                validate_g1_observation_partial_order(
                    g1_spawn_requested_ns=g1_spawn_requested_ns,
                    parent_observed_monotonic_ns=parent_identity["observed_monotonic_ns"],
                    child_observed_monotonic_ns=child_identity["observed_monotonic_ns"],
                    g1_completed_ns=g1_completed_ns,
                )
                live_passed = (
                    process_birth_tuple(parent_identity) == process_birth_tuple(child_identity)
                    and parent_identity["boot_id_sha256"]
                    == validated_supervisor["boot_id_sha256"]
                )
            except ContractValidationError:
                live_passed = False
        record = {
            "schema_version": G1_REGRESSION_SCHEMA,
            "status": "PASS" if live_passed else "FAIL",
            "mode": mode,
            "packet_sha256": packet_sha256,
            "execution_nonce": execution_nonce,
            "supervisor_identity": validated_supervisor,
            "parent_identity": parent_identity,
            "child_identity": child_identity,
            "g1_spawn_requested_ns": g1_spawn_requested_ns,
            "g1_completed_ns": g1_completed_ns,
            **common,
        }
    else:
        expected_envelope = {
            "schema_version": G1_SYNTHETIC_OUTPUT_SCHEMA,
            "mode": "model_free_synthetic",
            "nonpromotion_marker": G1_NONPROMOTION_MARKER,
            "report": expected,
        }
        synthetic_passed = common_passed and output_envelope == expected_envelope
        record = {
            "schema_version": G1_SYNTHETIC_REGRESSION_SCHEMA,
            "status": "PASS" if synthetic_passed else "FAIL",
            "mode": mode,
            "nonpromotion_marker": G1_NONPROMOTION_MARKER,
            **common,
        }
    return record, stdout, stderr


def validate_g1_regression_record(
    value: Any,
    *,
    stdout: bytes,
    stderr: bytes,
    candidate: Mapping[str, Any],
    transport_mode: str,
    transport_packet_sha256: str | None,
    live_supervisor_pid: int | None,
    execution_nonce: str | None = None,
    supervisor_identity: Mapping[str, Any] | None = None,
) -> bool:
    if not isinstance(value, dict) or not isinstance(candidate, Mapping):
        return False
    expected_fields = {
        "schema_version",
        "status",
        "mode",
        "packet_sha256",
        "candidate_binding_sha256",
        "archive_sha256",
        "manifest_sha256",
        "expected_report_sha256",
        "derived_report_sha256",
        "derived_report",
        "argv",
        "argv_sha256",
        "private_cwd",
        "environment",
        "close_fds",
        "pass_fds",
        "required_seal_mask",
        "verified_seal_mask",
        "execution_nonce",
        "supervisor_identity",
        "parent_identity",
        "child_identity",
        "g1_spawn_requested_ns",
        "g1_completed_ns",
        "invocation_sha256",
        "output_envelope",
        "started_at",
        "ended_at",
        "wall_time_seconds",
        "timeout_seconds",
        "timed_out",
        "returncode",
        "stdout_sha256",
        "stdout_bytes",
        "stdout_limit_bytes",
        "stderr_sha256",
        "stderr_bytes",
        "stderr_limit_bytes",
        "output_limit_exceeded",
        "error_code",
    }
    if set(value) != expected_fields:
        return False
    try:
        validate_runtime_binding(dict(candidate))
        expected = candidate["expected_report"]
        envelope = _strict_json_object_bytes(stdout, label="g1_validator_output")
        _validate_live_output_envelope(envelope)
        derived = envelope["report"]
        started = datetime.fromisoformat(value["started_at"])
        ended = datetime.fromisoformat(value["ended_at"])
        wall_time = value["wall_time_seconds"]
        private_cwd = value["private_cwd"]
        return (
            value["schema_version"] == G1_REGRESSION_SCHEMA
            and value["status"] == "PASS"
            and value["mode"] == "authorized_live"
            and transport_mode == "authorized_live"
            and value["packet_sha256"] == transport_packet_sha256
            and execution_nonce is not None
            and value["execution_nonce"] == execution_nonce
            and envelope["execution_nonce"] == execution_nonce
            and supervisor_identity is not None
            and value["supervisor_identity"] == dict(supervisor_identity)
            and value["supervisor_identity"]["pid"] == live_supervisor_pid
            and validate_process_observation(
                value["supervisor_identity"], label="g1_record_supervisor_identity"
            )
            and validate_process_observation(
                value["parent_identity"], label="g1_record_parent_identity"
            )
            and validate_process_observation(
                value["child_identity"], label="g1_record_child_identity"
            )
            and value["child_identity"] == envelope["child_identity"]
            and process_birth_tuple(value["parent_identity"])
            == process_birth_tuple(value["child_identity"])
            and value["parent_identity"]["boot_id_sha256"]
            == value["supervisor_identity"]["boot_id_sha256"]
            and value["candidate_binding_sha256"] == _sha256(_canonical_json_bytes(candidate))
            and value["archive_sha256"] == candidate["archive"]["sha256"]
            and value["manifest_sha256"] == candidate["manifest"]["sha256"]
            and value["expected_report_sha256"] == candidate["expected_report_sha256"]
            and value["derived_report_sha256"] == _sha256(_canonical_json_bytes(derived))
            and value["derived_report"] == derived == expected
            and value["output_envelope"] == envelope
            and value["invocation_sha256"]
            == _sha256(
                _canonical_json_bytes(
                    {
                        "schema_version": G1_LIVE_INVOCATION_SCHEMA,
                        "mode": "authorized_live",
                        "execution_nonce": execution_nonce,
                        "supervisor_identity_birth_tuple": process_birth_tuple(
                            value["supervisor_identity"]
                        ),
                        "g1_spawn_requested_ns": value["g1_spawn_requested_ns"],
                    }
                )
            )
            and stderr == b""
            and value["stdout_sha256"] == _sha256(stdout)
            and value["stdout_bytes"] == len(stdout) <= G1_STDOUT_LIMIT
            and value["stderr_sha256"] == _sha256(stderr)
            and value["stderr_bytes"] == 0
            and value["stderr_limit_bytes"] == candidate["stderr_limit_bytes"]
            and value["stdout_limit_bytes"] == candidate["stdout_limit_bytes"]
            and value["timeout_seconds"] == candidate["timeout_seconds"]
            and value["returncode"] == 0
            and value["timed_out"] is False
            and value["output_limit_exceeded"] is False
            and value["error_code"] is None
            and isinstance(private_cwd, dict)
            and set(private_cwd)
            == {"path_exposed_to_child", "mode", "device", "inode", "outside_repository"}
            and private_cwd["path_exposed_to_child"] is False
            and private_cwd["mode"] == "0700"
            and isinstance(private_cwd["device"], int)
            and not isinstance(private_cwd["device"], bool)
            and private_cwd["device"] >= 0
            and isinstance(private_cwd["inode"], int)
            and not isinstance(private_cwd["inode"], bool)
            and private_cwd["inode"] > 0
            and private_cwd["outside_repository"] is True
            and value["environment"] == candidate["environment"]
            and value["argv"] == candidate["child_argv"]
            and value["argv_sha256"] == candidate["child_argv_sha256"]
            and value["close_fds"] is candidate["close_fds"] is True
            and value["pass_fds"]
            == candidate["pass_fds"]
            == [G1_FIXED_ARCHIVE_FD, G1_FIXED_INVOCATION_FD]
            and value["required_seal_mask"]
            == value["verified_seal_mask"]
            == candidate["required_seal_mask"]
            == G1_REQUIRED_SEALS
            and started.tzinfo is not None
            and ended.tzinfo is not None
            and ended >= started
            and isinstance(wall_time, (int, float))
            and not isinstance(wall_time, bool)
            and wall_time >= 0
            and abs((ended - started).total_seconds() - wall_time) <= 0.25
            and not validate_g1_observation_partial_order(
                g1_spawn_requested_ns=value["g1_spawn_requested_ns"],
                parent_observed_monotonic_ns=value["parent_identity"][
                    "observed_monotonic_ns"
                ],
                child_observed_monotonic_ns=value["child_identity"][
                    "observed_monotonic_ns"
                ],
                g1_completed_ns=value["g1_completed_ns"],
            )
        )
    except (KeyError, TypeError, ValueError, UnicodeDecodeError, json.JSONDecodeError, ContractValidationError):
        return False


def _read_fd_bytes(fd: int) -> bytes:
    metadata = os.fstat(fd)
    if not stat.S_ISREG(metadata.st_mode) or metadata.st_size <= 0:
        raise ContractValidationError("g1_child_archive_fd_not_regular")
    content = bytearray()
    offset = 0
    while offset < metadata.st_size:
        chunk = os.pread(fd, min(65_536, metadata.st_size - offset), offset)
        if not chunk:
            break
        content.extend(chunk)
        offset += len(chunk)
    if len(content) != metadata.st_size:
        raise ContractValidationError("g1_child_archive_fd_short_read")
    return bytes(content)


def _extract_evidence(archive_bytes: bytes, destination: Path) -> None:
    with zipfile.ZipFile(io.BytesIO(archive_bytes), "r") as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        if names != _expected_member_names() or len(names) != len(set(names)):
            raise ContractValidationError("g1_child_archive_member_set_mismatch")
        for info in infos:
            name = _safe_member_name(info.filename)
            mode = (info.external_attr >> 16) & 0o177777
            if (
                info.date_time != _ZIP_TIMESTAMP
                or info.compress_type != zipfile.ZIP_STORED
                or info.create_system != 3
                or not stat.S_ISREG(mode)
                or stat.S_IMODE(mode) != 0o644
                or info.flag_bits != 0
                or info.internal_attr != 0
                or info.extra != b""
                or info.comment != b""
            ):
                raise ContractValidationError("g1_child_archive_member_metadata_mismatch")
            if not name.startswith("evidence_repo/"):
                continue
            relative = PurePosixPath(name).relative_to("evidence_repo")
            target = destination.joinpath(*relative.parts)
            target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            target.write_bytes(archive.read(info))
            target.chmod(0o600)


def _descriptor_target(
    fd: int,
    *,
    original_readlink: Any,
    original_lstat: Any,
    require_directory: bool,
) -> Path | None:
    if isinstance(fd, bool) or not isinstance(fd, int) or fd < 0:
        return None
    try:
        descriptor_metadata = os.fstat(fd)
        target = original_readlink(f"/proc/self/fd/{fd}")
    except OSError:
        return None
    if not isinstance(target, str) or not target.startswith("/") or target.endswith(" (deleted)"):
        return None
    if require_directory and not stat.S_ISDIR(descriptor_metadata.st_mode):
        return None
    try:
        path_metadata = original_lstat(target)
    except OSError:
        return None
    if stat.S_ISLNK(path_metadata.st_mode):
        return None
    if (path_metadata.st_dev, path_metadata.st_ino) != (
        descriptor_metadata.st_dev,
        descriptor_metadata.st_ino,
    ):
        return None
    return Path(target)


def _normalized_path(candidate: Path) -> Path:
    if candidate.is_absolute():
        return Path(os.path.normpath(os.fspath(candidate)))
    return Path(os.path.normpath(os.fspath(Path.cwd() / candidate)))


def _normalized_beneath(candidate: Path, root: Path, *, original_lstat: Any) -> bool:
    try:
        normalized = _normalized_path(candidate)
        relative = normalized.relative_to(root)
    except (TypeError, ValueError):
        return False
    current = root
    try:
        root_metadata = original_lstat(root)
    except OSError:
        return False
    if stat.S_ISLNK(root_metadata.st_mode) or not stat.S_ISDIR(root_metadata.st_mode):
        return False
    for index, component in enumerate(relative.parts):
        current = current / component
        try:
            metadata = original_lstat(current)
        except FileNotFoundError:
            return True
        except OSError:
            return False
        if stat.S_ISLNK(metadata.st_mode):
            return False
        if index < len(relative.parts) - 1 and not stat.S_ISDIR(metadata.st_mode):
            return False
    return True


def _path_beneath(
    path: Any,
    root: Path,
    *,
    dir_fd: int | None = None,
    original_readlink: Any = os.readlink,
    original_lstat: Any = os.lstat,
) -> bool:
    if isinstance(path, int):
        target = _descriptor_target(
            path,
            original_readlink=original_readlink,
            original_lstat=original_lstat,
            require_directory=True,
        )
        return target is not None and _normalized_beneath(
            target,
            root,
            original_lstat=original_lstat,
        )
    try:
        candidate = Path(os.fspath(path))
    except TypeError:
        return False
    if dir_fd is not None:
        base = _descriptor_target(
            dir_fd,
            original_readlink=original_readlink,
            original_lstat=original_lstat,
            require_directory=True,
        )
        if base is None or not _normalized_beneath(
            base,
            root,
            original_lstat=original_lstat,
        ):
            return False
        if candidate.is_absolute():
            return False
        candidate = base / candidate
    elif not candidate.is_absolute():
        candidate = Path.cwd() / candidate
    return _normalized_beneath(candidate, root, original_lstat=original_lstat)


@contextmanager
def _derivation_guards(private_root: Path) -> Iterator[None]:
    original_open = builtins.open
    original_io_open = io.open
    original_os_open = os.open
    original_stat = os.stat
    original_lstat = os.lstat
    original_access = os.access
    original_readlink = os.readlink
    original_listdir = os.listdir
    original_scandir = os.scandir
    original_walk = os.walk
    original_realpath = os.path.realpath
    original_path_glob = Path.glob
    original_path_rglob = Path.rglob
    original_path_iterdir = Path.iterdir
    original_path_unlink = Path.unlink
    original_path_rename = Path.rename
    original_path_replace = Path.replace
    original_path_mkdir = Path.mkdir
    original_path_chmod = Path.chmod
    original_os_remove = os.remove
    original_os_unlink = os.unlink
    original_os_rename = os.rename
    original_os_replace = os.replace
    original_os_mkdir = os.mkdir
    original_os_makedirs = os.makedirs
    original_os_rmdir = os.rmdir
    original_os_chmod = os.chmod
    original_os_truncate = os.truncate
    original_os_link = os.link
    original_os_symlink = os.symlink
    original_os_write = os.write
    original_os_pwrite = os.pwrite
    original_os_ftruncate = os.ftruncate
    original_os_fchmod = os.fchmod
    original_socket = socket.socket
    original_create_connection = socket.create_connection
    original_create_server = socket.create_server
    original_socketpair = socket.socketpair
    original_fromfd = socket.fromfd
    original_popen = subprocess.Popen
    original_run = subprocess.run
    original_call = subprocess.call
    original_check_call = subprocess.check_call
    original_check_output = subprocess.check_output
    original_os_popen = os.popen
    original_system = os.system
    original_fork = getattr(os, "fork", None)
    original_posix_spawn = getattr(os, "posix_spawn", None)
    original_posix_spawnp = getattr(os, "posix_spawnp", None)
    original_exec_functions = {
        name: getattr(os, name)
        for name in ("execl", "execle", "execlp", "execlpe", "execv", "execve", "execvp", "execvpe")
        if hasattr(os, name)
    }

    def check(path: Any, *, dir_fd: int | None = None) -> None:
        if not _path_beneath(
            path,
            private_root,
            dir_fd=dir_fd,
            original_readlink=original_readlink,
            original_lstat=original_lstat,
        ):
            raise ContractValidationError("g1_child_filesystem_outside_private_snapshot")

    def guarded_open(path: Any, *args: Any, **kwargs: Any) -> Any:
        check(path)
        mode = args[0] if args else kwargs.get("mode", "r")
        if not isinstance(mode, str) or any(flag in mode for flag in "wax+"):
            raise ContractValidationError("g1_child_filesystem_mutation_forbidden")
        return original_open(path, *args, **kwargs)

    def guarded_io_open(path: Any, *args: Any, **kwargs: Any) -> Any:
        check(path)
        mode = args[0] if args else kwargs.get("mode", "r")
        if not isinstance(mode, str) or any(flag in mode for flag in "wax+"):
            raise ContractValidationError("g1_child_filesystem_mutation_forbidden")
        return original_io_open(path, *args, **kwargs)

    def guarded_os_open(path: Any, *args: Any, **kwargs: Any) -> int:
        check(path, dir_fd=kwargs.get("dir_fd"))
        flags = args[0] if args else kwargs.get("flags")
        forbidden_flags = (
            os.O_WRONLY
            | os.O_RDWR
            | os.O_CREAT
            | os.O_TRUNC
            | os.O_APPEND
        )
        tmpfile_flag = getattr(os, "O_TMPFILE", 0)
        if (
            not isinstance(flags, int)
            or flags & forbidden_flags
            or (tmpfile_flag and flags & tmpfile_flag == tmpfile_flag)
        ):
            raise ContractValidationError("g1_child_filesystem_mutation_forbidden")
        return original_os_open(path, *args, **kwargs)

    def wrap_path(function: Any) -> Any:
        def guarded(path: Any, *args: Any, **kwargs: Any) -> Any:
            check(path, dir_fd=kwargs.get("dir_fd"))
            return function(path, *args, **kwargs)
        return guarded

    def guarded_realpath(path: Any, *, strict: bool = False) -> str | bytes:
        check(path)
        normalized = _normalized_path(Path(os.fsdecode(path))).as_posix()
        return os.fsencode(normalized) if isinstance(path, bytes) else normalized

    def guarded_glob(path: Path, pattern: str) -> Iterator[Path]:
        check(path)
        for item in original_path_glob(path, pattern):
            check(item)
            yield item

    def guarded_rglob(path: Path, pattern: str) -> Iterator[Path]:
        check(path)
        for item in original_path_rglob(path, pattern):
            check(item)
            yield item

    def guarded_iterdir(path: Path) -> Iterator[Path]:
        check(path)
        for item in original_path_iterdir(path):
            check(item)
            yield item

    def forbidden_path_method(path: Path, *args: Any, **kwargs: Any) -> Any:
        raise ContractValidationError("g1_child_filesystem_mutation_forbidden")

    def forbidden_os_mutation(*args: Any, **kwargs: Any) -> Any:
        raise ContractValidationError("g1_child_filesystem_mutation_forbidden")

    def forbidden(*args: Any, **kwargs: Any) -> Any:
        raise ContractValidationError("g1_child_external_action_forbidden")

    builtins.open = guarded_open
    io.open = guarded_io_open
    os.open = guarded_os_open
    os.stat = wrap_path(original_stat)
    os.lstat = wrap_path(original_lstat)
    os.access = wrap_path(original_access)
    os.readlink = wrap_path(original_readlink)
    os.listdir = wrap_path(original_listdir)
    os.scandir = wrap_path(original_scandir)
    os.walk = wrap_path(original_walk)
    os.path.realpath = guarded_realpath
    Path.glob = guarded_glob
    Path.rglob = guarded_rglob
    Path.iterdir = guarded_iterdir
    Path.unlink = forbidden_path_method
    Path.rename = forbidden_path_method
    Path.replace = forbidden_path_method
    Path.mkdir = forbidden_path_method
    Path.chmod = forbidden_path_method
    os.remove = forbidden_os_mutation
    os.unlink = forbidden_os_mutation
    os.rename = forbidden_os_mutation
    os.replace = forbidden_os_mutation
    os.mkdir = forbidden_os_mutation
    os.makedirs = forbidden_os_mutation
    os.rmdir = forbidden_os_mutation
    os.chmod = forbidden_os_mutation
    os.truncate = forbidden_os_mutation
    os.link = forbidden_os_mutation
    os.symlink = forbidden_os_mutation
    os.write = forbidden_os_mutation
    os.pwrite = forbidden_os_mutation
    os.ftruncate = forbidden_os_mutation
    os.fchmod = forbidden_os_mutation
    socket.socket = forbidden  # type: ignore[assignment]
    socket.create_connection = forbidden
    socket.create_server = forbidden
    socket.socketpair = forbidden
    socket.fromfd = forbidden
    subprocess.Popen = forbidden  # type: ignore[assignment]
    subprocess.run = forbidden  # type: ignore[assignment]
    subprocess.call = forbidden
    subprocess.check_call = forbidden
    subprocess.check_output = forbidden
    os.popen = forbidden
    os.system = forbidden
    if original_fork is not None:
        os.fork = forbidden
    if original_posix_spawn is not None:
        os.posix_spawn = forbidden
    if original_posix_spawnp is not None:
        os.posix_spawnp = forbidden
    for name in original_exec_functions:
        setattr(os, name, forbidden)
    try:
        yield
    finally:
        builtins.open = original_open
        io.open = original_io_open
        os.open = original_os_open
        os.stat = original_stat
        os.lstat = original_lstat
        os.access = original_access
        os.readlink = original_readlink
        os.listdir = original_listdir
        os.scandir = original_scandir
        os.walk = original_walk
        os.path.realpath = original_realpath
        Path.glob = original_path_glob
        Path.rglob = original_path_rglob
        Path.iterdir = original_path_iterdir
        Path.unlink = original_path_unlink
        Path.rename = original_path_rename
        Path.replace = original_path_replace
        Path.mkdir = original_path_mkdir
        Path.chmod = original_path_chmod
        os.remove = original_os_remove
        os.unlink = original_os_unlink
        os.rename = original_os_rename
        os.replace = original_os_replace
        os.mkdir = original_os_mkdir
        os.makedirs = original_os_makedirs
        os.rmdir = original_os_rmdir
        os.chmod = original_os_chmod
        os.truncate = original_os_truncate
        os.link = original_os_link
        os.symlink = original_os_symlink
        os.write = original_os_write
        os.pwrite = original_os_pwrite
        os.ftruncate = original_os_ftruncate
        os.fchmod = original_os_fchmod
        socket.socket = original_socket  # type: ignore[assignment]
        socket.create_connection = original_create_connection
        socket.create_server = original_create_server
        socket.socketpair = original_socketpair
        socket.fromfd = original_fromfd
        subprocess.Popen = original_popen  # type: ignore[assignment]
        subprocess.run = original_run  # type: ignore[assignment]
        subprocess.call = original_call
        subprocess.check_call = original_check_call
        subprocess.check_output = original_check_output
        os.popen = original_os_popen
        os.system = original_system
        if original_fork is not None:
            os.fork = original_fork
        if original_posix_spawn is not None:
            os.posix_spawn = original_posix_spawn
        if original_posix_spawnp is not None:
            os.posix_spawnp = original_posix_spawnp
        for name, function in original_exec_functions.items():
            setattr(os, name, function)


def _open_descriptor_set() -> set[int]:
    try:
        names = os.listdir("/proc/self/fd")
    except OSError as exc:
        raise ContractValidationError("g1_child_descriptor_inventory_unavailable") from exc
    descriptors: set[int] = set()
    for name in names:
        if not name.isdecimal():
            raise ContractValidationError("g1_child_descriptor_inventory_invalid")
        fd = int(name)
        try:
            fcntl.fcntl(fd, fcntl.F_GETFD)
        except OSError as exc:
            if exc.errno == errno.EBADF:
                continue
            raise
        descriptors.add(fd)
    return descriptors


def _child_preflight() -> tuple[bytes, dict[str, Any]]:
    if list(sys.orig_argv) != [
        sys.executable,
        "-I",
        "-S",
        f"/proc/self/fd/{G1_FIXED_ARCHIVE_FD}",
    ]:
        raise ContractValidationError("g1_child_argv_mismatch")
    if sys.flags.isolated != 1 or sys.flags.no_site != 1:
        raise ContractValidationError("g1_child_python_flags_mismatch")
    if dict(os.environ) != G1_CHILD_ENVIRONMENT:
        raise ContractValidationError("g1_child_environment_mismatch")
    if _open_descriptor_set() != {
        0,
        1,
        2,
        G1_FIXED_ARCHIVE_FD,
        G1_FIXED_INVOCATION_FD,
    }:
        raise ContractValidationError("g1_child_descriptor_set_mismatch")
    if fcntl.fcntl(G1_FIXED_ARCHIVE_FD, fcntl.F_GET_SEALS) != G1_REQUIRED_SEALS:
        raise ContractValidationError("g1_child_archive_seals_mismatch")
    if fcntl.fcntl(G1_FIXED_INVOCATION_FD, fcntl.F_GET_SEALS) != G1_REQUIRED_SEALS:
        raise ContractValidationError("g1_child_invocation_seals_mismatch")
    cwd = Path.cwd()
    cwd_text = cwd.as_posix()
    cwd_metadata = cwd.lstat()
    if (
        not cwd.is_absolute()
        or cwd_text == G1_RECORDED_REPO_ROOT
        or cwd_text.startswith(G1_RECORDED_REPO_ROOT + "/")
        or not cwd_text.startswith("/tmp/phase4-g1-cwd-")
        or stat.S_ISLNK(cwd_metadata.st_mode)
        or not stat.S_ISDIR(cwd_metadata.st_mode)
        or stat.S_IMODE(cwd_metadata.st_mode) != 0o700
    ):
        raise ContractValidationError("g1_child_private_cwd_mismatch")
    archive_bytes = _read_fd_bytes(G1_FIXED_ARCHIVE_FD)
    invocation = _strict_json_object_bytes(
        _read_fd_bytes(G1_FIXED_INVOCATION_FD),
        label="g1_child_invocation",
    )
    validate_g1_invocation(invocation)
    return archive_bytes, invocation


def child_main() -> int:
    try:
        archive_bytes, invocation = _child_preflight()
        child_identity: dict[str, Any] | None = None
        if invocation["mode"] == "authorized_live":
            child_identity = observe_process_identity(
                os.getpid(),
                boot_id_sha256=read_boot_id_sha256(),
                require_self=True,
            )
            if (
                child_identity["boot_id_sha256"]
                != invocation["supervisor_identity_birth_tuple"]["boot_id_sha256"]
                or child_identity["observed_monotonic_ns"]
                <= invocation["g1_spawn_requested_ns"]
            ):
                raise ContractValidationError("g1_child_invocation_identity_mismatch")
        with tempfile.TemporaryDirectory(prefix="g1-evidence-", dir="/tmp") as temporary:
            private_root = Path(temporary)
            private_root.chmod(0o700)
            _extract_evidence(archive_bytes, private_root)
            from dynaremcp.ai_junior_pi_restart import validate_stored_final_g1

            run_root = private_root / G1_CANONICAL_RUN
            with _derivation_guards(private_root):
                report = validate_stored_final_g1(
                    run_root,
                    repo_root=private_root,
                    recorded_repo_root=G1_RECORDED_REPO_ROOT,
                )
            validate_expected_g1_report(report)
            if invocation["mode"] == "authorized_live":
                assert child_identity is not None
                envelope = {
                    "schema_version": G1_LIVE_OUTPUT_SCHEMA,
                    "mode": "authorized_live",
                    "execution_nonce": invocation["execution_nonce"],
                    "child_identity": child_identity,
                    "report": report,
                }
            else:
                envelope = {
                    "schema_version": G1_SYNTHETIC_OUTPUT_SCHEMA,
                    "mode": "model_free_synthetic",
                    "nonpromotion_marker": G1_NONPROMOTION_MARKER,
                    "report": report,
                }
            sys.stdout.buffer.write(_canonical_json_bytes(envelope))
            sys.stdout.buffer.flush()
            return 0
    except BaseException:
        return 65
