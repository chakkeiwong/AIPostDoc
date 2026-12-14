#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from dynaremcp.ai_junior_pi_contracts import ContractValidationError
from dynaremcp.ai_junior_pi_phase4 import (
    PHASE4_ATTEMPT_FILE,
    PHASE4_BLOCKER_FILE,
    PHASE4_CAPTURE_ROOT,
    PHASE4_LAUNCHER_FILE,
    PHASE4_SUPERVISOR_PYTHON,
    canonical_json_bytes,
    execute_authorized_phase4_treatment,
    phase4_public_error_code,
    sha256_bytes,
)


def _record_consumed_attempt_blocker(repo_root: Path, error: BaseException) -> None:
    attempt = repo_root / PHASE4_ATTEMPT_FILE
    if not attempt.is_file() or attempt.is_symlink():
        return
    capture = repo_root / PHASE4_CAPTURE_ROOT
    if capture.is_symlink():
        return
    capture.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not capture.is_dir():
        return
    blocker = repo_root / PHASE4_BLOCKER_FILE
    if blocker.exists():
        return
    attempt_bytes = attempt.read_bytes()
    payload = {
        "schema_version": "ai_junior_pi_phase_04_blocker_result.v1",
        "status": "BLOCKED_ATTEMPT_CONSUMED_NO_RETRY",
        "recorded_at": datetime.now(timezone.utc).isoformat(),
        "attempt_path": PHASE4_ATTEMPT_FILE.as_posix(),
        "attempt_sha256": sha256_bytes(attempt_bytes),
        "error_code": phase4_public_error_code(error),
        "retry_allowed": False,
        "provider_contact_state": "see_capture_manifest_or_unknown_if_crash_preceded_capture",
        "non_claims": [
            "not_g2",
            "not_model_behavior_evidence_without_valid_response",
            "not_product_readiness",
            "not_scientific_correctness",
        ],
    }
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(blocker, flags, 0o600)
    try:
        content = canonical_json_bytes(payload)
        offset = 0
        while offset < len(content):
            offset += os.write(fd, content[offset:])
        os.fsync(fd)
    finally:
        os.close(fd)
    parent_fd = os.open(blocker.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(parent_fd)
    finally:
        os.close(parent_fd)


def main() -> int:
    repo_root = REPO_ROOT
    if Path(__file__).is_symlink() or not (repo_root / PHASE4_LAUNCHER_FILE).samefile(__file__):
        raise ContractValidationError("phase_04_launcher_must_run_from_canonical_real_file")
    expected_argv = [
        PHASE4_SUPERVISOR_PYTHON.as_posix(),
        "-I",
        PHASE4_LAUNCHER_FILE.as_posix(),
    ]
    if list(sys.orig_argv) != expected_argv or sys.flags.isolated != 1:
        raise ContractValidationError("phase_04_launcher_invocation_not_exact_fixed_command")
    if Path.cwd().resolve() != repo_root:
        raise ContractValidationError("phase_04_launcher_cwd_mismatch")
    os.environ.clear()
    os.environ.update({"LANG": "C.UTF-8", "PATH": "/usr/bin:/bin", "TZ": "UTC"})
    try:
        result = execute_authorized_phase4_treatment(repo_root)
    except (ContractValidationError, OSError) as exc:
        _record_consumed_attempt_blocker(repo_root, exc)
        print(
            json.dumps(
                {"status": "FAIL", "errors": [phase4_public_error_code(exc)]},
                indent=2,
                sort_keys=True,
            )
        )
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
