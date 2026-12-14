#!/usr/bin/env python3
"""Durably consume one Phase 5ZC worker slot before collaboration spawn."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
RUN_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase5/fixed_interface_new_br_task"
)
BUILDER_PATH = RUN_ROOT / "build_fixed_interface_new_br_task.py"
MANIFEST_PATH = RUN_ROOT / "invocation_manifest.json"
RECORDER_PATH = RUN_ROOT / "record_phase5zc_dispatch.py"
RECEIPT_PATHS = {
    1: RUN_ROOT / "dispatch_receipts/BR-EXP-02-step-01.dispatch.json",
    2: RUN_ROOT / "dispatch_receipts/BR-EXP-02-step-02.dispatch.json",
}


def _sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def _load(path: Path) -> dict[str, Any]:
    value = json.loads(
        (REPO_ROOT / path).read_text(encoding="utf-8"),
        object_pairs_hook=_strict_object,
    )
    if not isinstance(value, dict):
        raise ValueError(f"json_root_not_object:{path}")
    return value


def _json_bytes(value: dict[str, Any]) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _fsync_directory(path: Path) -> None:
    directory_fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)


def _write_exclusive(path: Path, payload: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    try:
        view = memoryview(payload)
        while view:
            written = os.write(fd, view)
            view = view[written:]
        os.fsync(fd)
    finally:
        os.close(fd)
    _fsync_directory(path.parent)


def _write_atomic(path: Path, payload: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        _fsync_directory(path.parent)
    finally:
        if temporary.exists():
            temporary.unlink()


def record_dispatch(step: int, worker_task_name: str) -> dict[str, Any]:
    if step not in (1, 2):
        raise ValueError("invalid_step")
    if not worker_task_name or any(character.isspace() for character in worker_task_name):
        raise ValueError("invalid_worker_task_name")

    builder = _module(BUILDER_PATH, "phase5zc_dispatch_builder")
    receipt_path = RECEIPT_PATHS[step]
    if (REPO_ROOT / receipt_path).exists():
        raise FileExistsError(f"dispatch_receipt_already_exists:{step}")
    if (REPO_ROOT / builder.RESPONSE_PATHS[step]).exists():
        raise ValueError(f"response_exists_before_dispatch:{step}")

    if step == 1:
        if (REPO_ROOT / MANIFEST_PATH).exists() or any(
            (REPO_ROOT / path).exists() for path in RECEIPT_PATHS.values()
        ):
            raise ValueError("step1_not_pristine")
        manifest = {
            "schema_version": "ai_junior_pi_phase5zc_invocation_manifest.v1",
            "status": "incomplete",
            "dispatch_receipts": [],
            "rows": [],
        }
    else:
        manifest = _load(MANIFEST_PATH)
        rows = manifest.get("rows")
        if not isinstance(rows, list) or len(rows) != 1:
            raise ValueError("step2_requires_exact_step1_row")
        first = rows[0]
        if (
            not isinstance(first, dict)
            or first.get("step") != 1
            or first.get("completion_status") != "complete"
            or manifest.get("status") != "incomplete"
        ):
            raise ValueError("step1_not_successfully_completed")
        replay = builder.replay(invocation_override=manifest)
        if (
            len(replay["trace"]) != 1
            or replay["trace"][0].get("transition_pass") is not True
            or replay["diagnostic"].get("closure") is True
            or replay["diagnostic"].get("stop_reason") != "awaiting_response"
        ):
            raise ValueError("step1_replay_does_not_authorize_step2_dispatch")

    existing_names = {
        row.get("root_recorded_worker_task_name")
        for row in manifest.get("rows", [])
        if isinstance(row, dict)
    }
    if worker_task_name in existing_names:
        raise ValueError("worker_task_name_reused")

    prompt_path = builder.PROMPT_PATHS[step]
    prompt_payload = (REPO_ROOT / prompt_path).read_bytes()
    if not prompt_payload:
        raise ValueError(f"prompt_missing_or_empty:{step}")
    recorded_at = datetime.now().astimezone().isoformat(timespec="seconds")
    recorder_payload = (REPO_ROOT / RECORDER_PATH).read_bytes()
    receipt = {
        "schema_version": "ai_junior_pi_phase5zc_dispatch_receipt.v1",
        "status": "dispatch_recorded_before_worker_launch",
        "task_id": "BR-EXP-02",
        "step": step,
        "slot_consumed": True,
        "fork_turns": "none",
        "root_recorded_worker_task_name": worker_task_name,
        "prompt_path": prompt_path.as_posix(),
        "prompt_sha256": _sha256(prompt_payload),
        "prompt_bytes": len(prompt_payload),
        "response_path": builder.RESPONSE_PATHS[step].as_posix(),
        "dispatch_recorded_at": recorded_at,
        "recording_mechanism": "exclusive_create_fsync_then_atomic_manifest_before_collaboration_spawn",
        "recorder_path": RECORDER_PATH.as_posix(),
        "recorder_sha256": _sha256(recorder_payload),
        "worker_launch_observed_in_receipt": False,
        "ordering_evidence_boundary": "root_tool_chronology_plus_exclusive_local_receipt_not_platform_attestation",
    }
    receipt_payload = _json_bytes(receipt)

    # The exclusive, fsynced receipt is the irreversible slot-consumption event.
    _write_exclusive(REPO_ROOT / receipt_path, receipt_payload)

    manifest.setdefault("dispatch_receipts", []).append(receipt)
    manifest.setdefault("rows", []).append(
        {
            "task_id": "BR-EXP-02",
            "step": step,
            "slot_consumed": True,
            "fork_turns": "none",
            "root_recorded_worker_task_name": worker_task_name,
            "prompt_path": prompt_path.as_posix(),
            "prompt_sha256": receipt["prompt_sha256"],
            "response_path": builder.RESPONSE_PATHS[step].as_posix(),
            "response_sha256": None,
            "response_bytes": None,
            "followups": 0,
            "response_repaired": False,
            "replacement_worker": False,
            "worker_tools_after_input_delivery": 0,
            "completion_status": "dispatched",
            "dispatch_recorded_at": recorded_at,
            "dispatch_receipt_path": receipt_path.as_posix(),
            "dispatch_receipt_sha256": _sha256(receipt_payload),
        }
    )
    manifest["status"] = "incomplete"
    _write_atomic(REPO_ROOT / MANIFEST_PATH, _json_bytes(manifest))
    return {"receipt": receipt, "manifest": manifest}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", type=int, required=True, choices=(1, 2))
    parser.add_argument("--worker-task-name", required=True)
    args = parser.parse_args()
    print(json.dumps(record_dispatch(args.step, args.worker_task_name), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
