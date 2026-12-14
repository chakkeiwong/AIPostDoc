#!/usr/bin/env python3
"""Finalize an already consumed Phase 5ZC worker slot without retry."""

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
        directory_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        if temporary.exists():
            temporary.unlink()


def finalize(step: int, outcome: str) -> dict[str, Any]:
    builder = _module(BUILDER_PATH, "phase5zc_finalize_builder")
    manifest = _load(MANIFEST_PATH)
    rows = manifest.get("rows")
    if not isinstance(rows, list):
        raise ValueError("manifest_rows_not_list")
    matching = [row for row in rows if isinstance(row, dict) and row.get("step") == step]
    if len(matching) != 1 or matching[0].get("completion_status") != "dispatched":
        raise ValueError("slot_not_in_dispatched_state")
    row = matching[0]
    receipt_path = REPO_ROOT / row["dispatch_receipt_path"]
    receipt_payload = receipt_path.read_bytes()
    if _sha256(receipt_payload) != row.get("dispatch_receipt_sha256"):
        raise ValueError("dispatch_receipt_drift")

    response_path = REPO_ROOT / builder.RESPONSE_PATHS[step]
    if outcome == "complete":
        if not response_path.is_file():
            raise ValueError("complete_outcome_without_response")
        response = response_path.read_bytes()
        if not response:
            raise ValueError("response_empty")
        row["response_sha256"] = _sha256(response)
        row["response_bytes"] = len(response)
    else:
        if response_path.exists():
            raise ValueError("noncomplete_outcome_has_response")
        row["response_sha256"] = None
        row["response_bytes"] = None
    row["completion_status"] = outcome
    row["completed_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
    manifest["status"] = "incomplete"
    _write_atomic(REPO_ROOT / MANIFEST_PATH, _json_bytes(manifest))

    replay = builder.replay(
        invocation_override=manifest,
        write_artifacts=True,
        check_prompt_files=False,
    )
    failed = bool(replay["trace"]) and replay["trace"][-1].get("transition_pass") is not True
    if replay["diagnostic"].get("closure") is True:
        manifest["status"] = "complete"
    elif failed or len(manifest["rows"]) >= builder.INVOCATION_CEILING:
        manifest["status"] = "stopped"
    else:
        manifest["status"] = "incomplete"
    _write_atomic(REPO_ROOT / MANIFEST_PATH, _json_bytes(manifest))
    return {"manifest": manifest, "diagnostic": replay["diagnostic"]}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--step", type=int, required=True, choices=(1, 2))
    parser.add_argument(
        "--outcome",
        required=True,
        choices=("complete", "no_response", "worker_failed"),
    )
    args = parser.parse_args()
    print(json.dumps(finalize(args.step, args.outcome), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
