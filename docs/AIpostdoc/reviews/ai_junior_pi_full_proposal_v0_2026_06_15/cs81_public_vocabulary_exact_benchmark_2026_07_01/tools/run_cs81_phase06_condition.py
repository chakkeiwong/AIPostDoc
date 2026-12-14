#!/usr/bin/env python3
"""Run one approved CS81 Phase 06 Claude-worker baseline condition."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "phase_05_execution_approval_packet" / "cs81_phase05_execution_approval_packet_2026_07_01.json"
RUN_ROOT = ROOT / "phase_06_approved_rerun" / "runs"

APPROVED_PACKET_ID = "CS81-PHASE05-PUBLIC-VOCAB-RERUN-PACKET-2026-07-01"
APPROVED_PACKET_HASH = "96e815964698ed248aa43e5951a2e56b09bf5b27ac1d62bd764e5ef3dd941c62"

EXPECTED_BASELINE_CONTEXT = {
    "wrapper_or_command_prefix": "bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh",
    "repo_visibility": "cwd_visible_but_prompt_instructs_no_repo_context",
    "tool_allowance": "no_tools_requested_in_prompt",
    "conversation_context_source": "prompt_only_no_forked_conversation",
    "spawned_vs_in_thread": "claude_worker_print_mode",
    "working_directory": "/home/chakwong/python/DynareMCP",
    "artifact_write_permission_boundary": "worker_stdout_captured_by_codex_supervisor",
}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet_hash(packet: dict[str, Any]) -> str:
    copy = dict(packet)
    copy.pop("packet_hash", None)
    return hashlib.sha256(json.dumps(copy, indent=2, sort_keys=True).encode("utf-8")).hexdigest()


def condition_row(packet: dict[str, Any], condition: str) -> dict[str, Any]:
    for row in packet["conditions"]:
        if row["condition"] == condition:
            return row
    raise ValueError(f"condition not in approved packet: {condition}")


def verify_packet(packet: dict[str, Any]) -> None:
    if packet.get("packet_id") != APPROVED_PACKET_ID:
        raise RuntimeError("approved packet ID mismatch")
    if packet_hash(packet) != APPROVED_PACKET_HASH:
        raise RuntimeError("approved packet hash mismatch")


def run_condition(condition: str) -> dict[str, Any]:
    packet = load_json(PACKET_PATH)
    verify_packet(packet)
    row = condition_row(packet, condition)
    if row["surface"] != "claude_worker_baseline":
        raise RuntimeError(f"condition is not a Claude-worker baseline: {condition}")
    if row["executor_context_parity"] != EXPECTED_BASELINE_CONTEXT:
        raise RuntimeError(f"executor/context parity mismatch: {condition}")
    if row["call_cap"] != 1 or row["retry_policy"] != "no_retries_without_blocker_result":
        raise RuntimeError(f"call cap or retry policy mismatch: {condition}")

    prompt_path = Path(row["prompt_path"])
    output_path = Path(row["planned_output_path"])
    capture_manifest_path = Path(row["capture_manifest_path"])
    if output_path.exists():
        raise RuntimeError(f"planned output already exists: {output_path}")
    if sha256_file(prompt_path) != row["prompt_sha256"]:
        raise RuntimeError(f"prompt hash mismatch: {condition}")

    command = [
        "bash",
        "/home/chakwong/python/claudecodex/scripts/claude_worker.sh",
        "--cwd",
        "/home/chakwong/python/DynareMCP",
        "--name",
        f"cs81-phase06-{condition}",
        "--model",
        "sonnet",
        "--effort",
        "medium",
        prompt_path.read_text(encoding="utf-8"),
    ]
    start = time.time()
    completed = subprocess.run(command, text=True, capture_output=True, check=False)
    end = time.time()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(completed.stdout, encoding="utf-8")
    output_hash = sha256_file(output_path)

    run_dir = RUN_ROOT / condition
    run_dir.mkdir(parents=True, exist_ok=True)
    stderr_path = run_dir / "stderr.txt"
    command_manifest_path = run_dir / "command_manifest.json"
    stderr_path.write_text(completed.stderr, encoding="utf-8")

    command_manifest = {
        "date": "2026-07-02",
        "condition": condition,
        "packet_id": APPROVED_PACKET_ID,
        "packet_hash": APPROVED_PACKET_HASH,
        "surface": row["surface"],
        "model_or_worker": row["model_or_worker"],
        "actual_command_prefix": command[:9],
        "executor_context_parity": row["executor_context_parity"],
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
            "CS81 Phase 06 Claude-worker baseline condition only",
            "not product/controller runtime",
            "no product capability",
            "no target superiority",
            "no benchmark victory",
        ],
    }
    write_json(command_manifest_path, command_manifest)

    capture = load_json(capture_manifest_path)
    capture.update(
        {
            "execution_status": "completed" if completed.returncode == 0 else "command_failed",
            "approval_status": "approved_exact_packet_id_hash",
            "surface": row["surface"],
            "model_or_worker": row["model_or_worker"],
            "command_family": row["command_family"],
            "executor_context_parity": row["executor_context_parity"],
            "output_capture_status": "captured",
            "output_sha256": output_hash,
            "retry_policy": row["retry_policy"],
            "call_cap": row["call_cap"],
            "completed_at": "2026-07-02",
            "packet_id": APPROVED_PACKET_ID,
            "packet_hash": APPROVED_PACKET_HASH,
            "returncode": completed.returncode,
            "command_manifest_path": str(command_manifest_path),
        }
    )
    write_json(capture_manifest_path, capture)

    result = {
        "condition": condition,
        "returncode": completed.returncode,
        "output_path": str(output_path),
        "output_sha256": output_hash,
        "stderr_path": str(stderr_path),
        "command_manifest_path": str(command_manifest_path),
        "wall_time_seconds": round(end - start, 3),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("condition")
    args = parser.parse_args()
    result = run_condition(args.condition)
    return 0 if result["returncode"] == 0 else result["returncode"]


if __name__ == "__main__":
    raise SystemExit(main())
