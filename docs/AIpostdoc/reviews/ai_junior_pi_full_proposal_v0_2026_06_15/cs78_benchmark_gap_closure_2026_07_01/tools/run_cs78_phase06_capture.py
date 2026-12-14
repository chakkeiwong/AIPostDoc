#!/usr/bin/env python3
"""Run one approved CS78 Phase 06 condition and update durable capture manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "phase_05_baseline_execution_approval_gate" / "cs78_phase05_baseline_execution_approval_packet_2026_07_01.json"
RUN_ROOT = ROOT / "phase_06_clean_baseline_rerun" / "runs"

APPROVED_PACKET_ID = "CS78-PHASE05-BASELINE-RERUN-PACKET-2026-07-01"
APPROVED_PACKET_HASH = "642b7bc89f2612b8d02ea88f6c39d744b29388293bc59a9d5cb5b00ced47cd14"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet_hash(packet: dict[str, Any]) -> str:
    copy = dict(packet)
    copy.pop("packet_hash")
    return hashlib.sha256(json.dumps(copy, indent=2, sort_keys=True).encode("utf-8")).hexdigest()


def condition_row(packet: dict[str, Any], condition_id: str) -> dict[str, Any]:
    for row in packet["conditions"]:
        if row["condition_id"] == condition_id:
            return row
    raise ValueError(f"condition not in approved packet: {condition_id}")


def run_condition(condition_id: str) -> dict[str, Any]:
    packet = load_json(PACKET_PATH)
    calculated = packet_hash(packet)
    if packet["packet_id"] != APPROVED_PACKET_ID or calculated != APPROVED_PACKET_HASH:
        raise RuntimeError("approved packet identity/hash mismatch")
    row = condition_row(packet, condition_id)
    prompt_path = Path(row["prompt_path"])
    capture_manifest_path = Path(row["capture_manifest_path"])
    output_path = Path(row["planned_output_path"])
    if output_path.exists():
        raise RuntimeError(f"planned output already exists: {output_path}")
    if row["call_cap"] != 1 or row["retry_policy"] != "no_retries":
        raise RuntimeError(f"condition violates approved call policy: {condition_id}")
    if row["prompt_sha256"] != sha256_file(prompt_path):
        raise RuntimeError(f"prompt hash mismatch: {condition_id}")

    prompt = prompt_path.read_text(encoding="utf-8")
    command = [
        "bash",
        "/home/chakwong/python/claudecodex/scripts/claude_worker.sh",
        "--cwd",
        "/home/chakwong/python/DynareMCP",
        "--name",
        f"cs78-phase06-{condition_id}",
        "--model",
        "sonnet",
        "--effort",
        "medium",
        prompt,
    ]

    start = time.time()
    completed = subprocess.run(command, text=True, capture_output=True, check=False)
    end = time.time()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(completed.stdout, encoding="utf-8")

    run_dir = RUN_ROOT / condition_id
    run_dir.mkdir(parents=True, exist_ok=True)
    stderr_path = run_dir / "stderr.txt"
    command_path = run_dir / "command_manifest.json"
    stderr_path.write_text(completed.stderr, encoding="utf-8")

    output_hash = sha256_file(output_path)
    command_manifest = {
        "condition_id": condition_id,
        "packet_id": APPROVED_PACKET_ID,
        "packet_hash": APPROVED_PACKET_HASH,
        "command_family": row["command_family"],
        "actual_command_prefix": command[:9],
        "returncode": completed.returncode,
        "started_at_epoch": start,
        "ended_at_epoch": end,
        "wall_time_seconds": round(end - start, 3),
        "prompt_path": str(prompt_path),
        "prompt_sha256": row["prompt_sha256"],
        "output_path": str(output_path),
        "output_sha256": output_hash,
        "stderr_path": str(stderr_path),
        "non_claim_boundary": [
            "CS78 Phase 06 same-surface baseline condition only",
            "not product/controller runtime",
            "no product capability",
            "no funding/implementation/scientific readiness",
        ],
    }
    write_json(command_path, command_manifest)

    capture = load_json(capture_manifest_path)
    capture.update(
        {
            "execution_status": "completed" if completed.returncode == 0 else "command_failed",
            "approval_status": "approved_exact_packet_id_hash",
            "provider_or_surface": "claude_worker",
            "model_or_worker": "sonnet_medium",
            "command_family": row["command_family"],
            "output_capture_status": "captured",
            "output_sha256": output_hash,
            "retry_policy": row["retry_policy"],
            "call_cap": row["call_cap"],
            "completed_at": "2026-07-01",
            "packet_id": APPROVED_PACKET_ID,
            "packet_hash": APPROVED_PACKET_HASH,
            "returncode": completed.returncode,
            "command_manifest_path": str(command_path),
        }
    )
    write_json(capture_manifest_path, capture)
    result = {
        "condition_id": condition_id,
        "returncode": completed.returncode,
        "output_path": str(output_path),
        "output_sha256": output_hash,
        "stderr_path": str(stderr_path),
        "command_manifest_path": str(command_path),
        "wall_time_seconds": round(end - start, 3),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("condition_id")
    args = parser.parse_args()
    result = run_condition(args.condition_id)
    return 0 if result["returncode"] == 0 else result["returncode"]


if __name__ == "__main__":
    raise SystemExit(main())

