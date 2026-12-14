#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from dynaremcp.ai_junior_pi_contracts import ContractValidationError
from dynaremcp.ai_junior_pi_phase4 import (
    PHASE4_ATTEMPT_FILE,
    PHASE4_AUTHORIZATION_FILE,
    PHASE4_AUTHORIZATION_REQUEST_FILE,
    PHASE4_BWRAP,
    PHASE4_CAPTURE_ROOT,
    PHASE4_CURRENT_CORE_ROOT,
    PHASE4_FREEZER_FILE,
    PHASE4_INSTRUCTIONS_FILE,
    PHASE4_NATIVE_CODEX,
    PHASE4_PACKET_FILE,
    PHASE4_PACKET_VALIDATION_FILE,
    PHASE4_PREFLIGHT_FILE,
    PHASE4_PREFLIGHT_SCRIPT_FILE,
    PHASE4_PROGRAM_ROOT,
    PHASE4_PROMPT_FILE,
    PHASE4_RELAY_BINARY_FILE,
    PHASE4_RELAY_BUILD_COMMAND,
    PHASE4_RELAY_SOURCE_FILE,
    PHASE4_RUN_ROOT,
    PHASE4_SANITIZED_REQUEST_FILE,
    PHASE4_SCHEMA_FILE,
    _deterministic_sanitized_request,
    authorization_request_markdown,
    build_authorization_packet,
    canonical_json_bytes,
    sha256_bytes,
    validate_live_authorization_packet,
)


def _atomic_write(path: Path, content: bytes, mode: int = 0o600) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + f".tmp-{os.getpid()}")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(temporary, flags, mode)
    try:
        offset = 0
        while offset < len(content):
            written = os.write(fd, content[offset:])
            if written <= 0:
                raise ContractValidationError("phase_04_freezer_short_write")
            offset += written
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(temporary, path)
    os.chmod(path, mode)
    parent_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(parent_fd)
    finally:
        os.close(parent_fd)


def main() -> int:
    repo_root = REPO_ROOT
    if Path(__file__).is_symlink() or not (repo_root / PHASE4_FREEZER_FILE).samefile(__file__):
        raise ContractValidationError("phase_04_freezer_must_run_from_canonical_real_file")
    expected_argv = [sys.executable, "-I", PHASE4_FREEZER_FILE.as_posix()]
    if list(sys.orig_argv) != expected_argv or sys.flags.isolated != 1:
        raise ContractValidationError("phase_04_freezer_invocation_not_exact_fixed_command")
    if Path.cwd().resolve() != repo_root:
        raise ContractValidationError("phase_04_freezer_cwd_mismatch")
    for forbidden in (
        PHASE4_AUTHORIZATION_FILE,
        PHASE4_ATTEMPT_FILE,
        PHASE4_CAPTURE_ROOT,
        PHASE4_CURRENT_CORE_ROOT,
    ):
        if (repo_root / forbidden).exists():
            raise ContractValidationError(f"phase_04_freezer_live_artifact_exists:{forbidden}")

    run_root = repo_root / PHASE4_RUN_ROOT
    authorization_root = (repo_root / PHASE4_AUTHORIZATION_FILE).parent
    run_root.mkdir(parents=True, exist_ok=True)
    authorization_root.mkdir(mode=0o700, exist_ok=True)
    if set(path.name for path in run_root.iterdir()) != {"authorization"}:
        raise ContractValidationError("phase_04_freezer_run_root_not_pristine")
    if any(authorization_root.iterdir()):
        raise ContractValidationError("phase_04_freezer_authorization_root_not_empty")
    relay = repo_root / PHASE4_RELAY_BINARY_FILE
    relay.parent.mkdir(parents=True, exist_ok=True)
    compiler = Path(PHASE4_RELAY_BUILD_COMMAND[0]).resolve()

    environment = {"LANG": "C.UTF-8", "PATH": "/usr/bin:/bin", "TZ": "UTC"}
    preflight_argv = [
        Path(sys.executable).resolve().as_posix(),
        "-I",
        (repo_root / PHASE4_PREFLIGHT_SCRIPT_FILE).as_posix(),
        "--bwrap",
        PHASE4_BWRAP.resolve().as_posix(),
        "--codex",
        PHASE4_NATIVE_CODEX.resolve().as_posix(),
        "--relay-source",
        (repo_root / PHASE4_RELAY_SOURCE_FILE).as_posix(),
        "--relay-out",
        relay.as_posix(),
        "--compiler",
        compiler.as_posix(),
        "--prompt",
        (repo_root / PHASE4_PROMPT_FILE).as_posix(),
        "--schema",
        (repo_root / PHASE4_SCHEMA_FILE).as_posix(),
        "--instructions",
        (repo_root / PHASE4_INSTRUCTIONS_FILE).as_posix(),
        "--out",
        (repo_root / PHASE4_PREFLIGHT_FILE).as_posix(),
    ]
    subprocess.run(
        preflight_argv,
        cwd=repo_root,
        env=environment,
        check=True,
        timeout=180,
        stdout=subprocess.DEVNULL,
    )

    sanitized_request, _ = _deterministic_sanitized_request(repo_root)
    _atomic_write(
        repo_root / PHASE4_SANITIZED_REQUEST_FILE,
        canonical_json_bytes(sanitized_request),
    )
    packet = build_authorization_packet(repo_root)
    packet_bytes = canonical_json_bytes(packet)
    _atomic_write(repo_root / PHASE4_PACKET_FILE, packet_bytes)
    _, packet_sha256 = validate_live_authorization_packet(packet_bytes, repo_root=repo_root)
    _atomic_write(
        repo_root / PHASE4_AUTHORIZATION_REQUEST_FILE,
        authorization_request_markdown(packet_sha256).encode("utf-8"),
    )
    for forbidden in (
        PHASE4_AUTHORIZATION_FILE,
        PHASE4_ATTEMPT_FILE,
        PHASE4_CAPTURE_ROOT,
        PHASE4_CURRENT_CORE_ROOT,
    ):
        if (repo_root / forbidden).exists():
            raise ContractValidationError(
                f"phase_04_freezer_live_artifact_appeared_before_validation:{forbidden}"
            )
    if set(path.name for path in run_root.iterdir()) != {"authorization"}:
        raise ContractValidationError("phase_04_freezer_run_root_drift_before_validation")
    if any(authorization_root.iterdir()):
        raise ContractValidationError("phase_04_freezer_authorization_root_drift_before_validation")
    live_packet_bytes = (repo_root / PHASE4_PACKET_FILE).read_bytes()
    _, live_packet_sha256 = validate_live_authorization_packet(
        live_packet_bytes,
        repo_root=repo_root,
    )
    if live_packet_bytes != packet_bytes or live_packet_sha256 != packet_sha256:
        raise ContractValidationError("phase_04_freezer_packet_drift_before_validation")
    expected_request_bytes = authorization_request_markdown(packet_sha256).encode("utf-8")
    live_request_bytes = (repo_root / PHASE4_AUTHORIZATION_REQUEST_FILE).read_bytes()
    if live_request_bytes != expected_request_bytes:
        raise ContractValidationError(
            "phase_04_freezer_authorization_request_drift_before_validation"
        )
    validation = {
        "schema_version": "ai_junior_pi_phase_04_packet_validation.v1",
        "status": "PASS",
        "packet_path": PHASE4_PACKET_FILE.as_posix(),
        "packet_sha256": packet_sha256,
        "packet_bytes": len(packet_bytes),
        "authorization_request_path": PHASE4_AUTHORIZATION_REQUEST_FILE.as_posix(),
        "authorization_request_sha256": sha256_bytes(
            live_request_bytes
        ),
        "provider_or_model_contacted": False,
        "attempt_record_present": False,
        "authorization_present": False,
        "p4b_status": "blocked_pending_exact_packet_hash_authorization",
    }
    for forbidden in (
        PHASE4_AUTHORIZATION_FILE,
        PHASE4_ATTEMPT_FILE,
        PHASE4_CAPTURE_ROOT,
        PHASE4_CURRENT_CORE_ROOT,
    ):
        if (repo_root / forbidden).exists():
            raise ContractValidationError(
                f"phase_04_freezer_live_artifact_appeared_at_publication:{forbidden}"
            )
    if set(path.name for path in run_root.iterdir()) != {"authorization"}:
        raise ContractValidationError("phase_04_freezer_run_root_drift_at_publication")
    if any(authorization_root.iterdir()):
        raise ContractValidationError("phase_04_freezer_authorization_root_drift_at_publication")
    final_packet_bytes = (repo_root / PHASE4_PACKET_FILE).read_bytes()
    _, final_packet_sha256 = validate_live_authorization_packet(
        final_packet_bytes,
        repo_root=repo_root,
    )
    final_request_bytes = (repo_root / PHASE4_AUTHORIZATION_REQUEST_FILE).read_bytes()
    if (
        final_packet_bytes != packet_bytes
        or final_packet_sha256 != packet_sha256
        or final_request_bytes != expected_request_bytes
    ):
        raise ContractValidationError("phase_04_freezer_publication_inputs_drifted")
    _atomic_write(
        repo_root / PHASE4_PACKET_VALIDATION_FILE,
        canonical_json_bytes(validation),
    )
    print(json.dumps(validation, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
