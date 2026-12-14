#!/usr/bin/env python3
"""Capture an existing CS81 Phase 06 output file into manifests."""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "phase_05_execution_approval_packet" / "cs81_phase05_execution_approval_packet_2026_07_01.json"
RUN_ROOT = ROOT / "phase_06_approved_rerun" / "runs"

APPROVED_PACKET_ID = "CS81-PHASE05-PUBLIC-VOCAB-RERUN-PACKET-2026-07-01"
APPROVED_PACKET_HASH = "96e815964698ed248aa43e5951a2e56b09bf5b27ac1d62bd764e5ef3dd941c62"

EXPECTED_TARGET_CONTEXT = {
    "wrapper_or_command_prefix": "multi_agent_v1.spawn_agent",
    "repo_visibility": "no_repo_context_in_prompt_no_fork_context",
    "tool_allowance": "prompt_forbids_tools_and_artifacts",
    "conversation_context_source": "prompt_only_fork_context_false",
    "spawned_vs_in_thread": "codex_spawned_subagent",
    "working_directory": "/home/chakwong/python/DynareMCP",
    "artifact_write_permission_boundary": "subagent_final_message_captured_by_codex_supervisor",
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


def capture(condition: str, source_note: str) -> dict[str, Any]:
    packet = load_json(PACKET_PATH)
    if packet.get("packet_id") != APPROVED_PACKET_ID or packet_hash(packet) != APPROVED_PACKET_HASH:
        raise RuntimeError("approved packet identity/hash mismatch")
    row = condition_row(packet, condition)
    if row["surface"] != "codex_spawned_subagent_target":
        raise RuntimeError(f"condition is not the Codex target: {condition}")
    if row["executor_context_parity"] != EXPECTED_TARGET_CONTEXT:
        raise RuntimeError("target executor/context parity mismatch")

    output_path = Path(row["planned_output_path"])
    prompt_path = Path(row["prompt_path"])
    capture_manifest_path = Path(row["capture_manifest_path"])
    if not output_path.exists():
        raise RuntimeError(f"target output missing: {output_path}")
    if sha256_file(prompt_path) != row["prompt_sha256"]:
        raise RuntimeError("prompt hash mismatch")
    output_hash = sha256_file(output_path)

    run_dir = RUN_ROOT / condition
    run_dir.mkdir(parents=True, exist_ok=True)
    command_manifest_path = run_dir / "command_manifest.json"
    command_manifest = {
        "date": "2026-07-02",
        "condition": condition,
        "packet_id": APPROVED_PACKET_ID,
        "packet_hash": APPROVED_PACKET_HASH,
        "surface": row["surface"],
        "model_or_worker": row["model_or_worker"],
        "executor_context_parity": row["executor_context_parity"],
        "source_note": source_note,
        "returncode": 0,
        "captured_at_epoch": time.time(),
        "prompt_path": str(prompt_path),
        "prompt_sha256": row["prompt_sha256"],
        "output_path": str(output_path),
        "output_sha256": output_hash,
        "non_claim_boundary": [
            "CS81 Phase 06 Codex spawned-subagent target condition only",
            "not product/controller runtime",
            "no product capability",
            "no benchmark victory",
        ],
    }
    write_json(command_manifest_path, command_manifest)

    manifest = load_json(capture_manifest_path)
    manifest.update(
        {
            "execution_status": "completed",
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
            "returncode": 0,
            "command_manifest_path": str(command_manifest_path),
        }
    )
    write_json(capture_manifest_path, manifest)
    result = {
        "condition": condition,
        "output_path": str(output_path),
        "output_sha256": output_hash,
        "command_manifest_path": str(command_manifest_path),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("condition")
    parser.add_argument("--source-note", required=True)
    args = parser.parse_args()
    capture(args.condition, args.source_note)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
