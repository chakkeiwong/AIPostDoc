#!/usr/bin/env python3
"""Build CS81 Phase 05 exact approval packet."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PROMPT_FREEZE = ROOT / "phase_02_schema_prompts" / "schema_prompt_freeze_manifest_2026_07_01.json"
SCORER = ROOT / "tools" / "score_cs81_public_vocabulary.py"
CAPTURE_ROOT = ROOT / "phase_04_capture_blind_slice"
MANIFEST_ROOT = CAPTURE_ROOT / "pre_execution_manifests"
PHASE_ROOT = ROOT / "phase_05_execution_approval_packet"
PACKET_JSON = PHASE_ROOT / "cs81_phase05_execution_approval_packet_2026_07_01.json"
REQUEST_MD = PHASE_ROOT / "cs81_phase05_execution_approval_request_2026_07_01.md"
VALIDATION_JSON = PHASE_ROOT / "cs81_phase05_approval_packet_validation_2026_07_01.json"

PACKET_ID = "CS81-PHASE05-PUBLIC-VOCAB-RERUN-PACKET-2026-07-01"

BASELINE_CONTEXT = {
    "wrapper_or_command_prefix": "bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh",
    "repo_visibility": "cwd_visible_but_prompt_instructs_no_repo_context",
    "tool_allowance": "no_tools_requested_in_prompt",
    "conversation_context_source": "prompt_only_no_forked_conversation",
    "spawned_vs_in_thread": "claude_worker_print_mode",
    "working_directory": "/home/chakwong/python/DynareMCP",
    "artifact_write_permission_boundary": "worker_stdout_captured_by_codex_supervisor",
}

TARGET_CONTEXT = {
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


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet_hash(packet: dict[str, Any]) -> str:
    copy = dict(packet)
    copy.pop("packet_hash", None)
    return hashlib.sha256(json.dumps(copy, indent=2, sort_keys=True).encode("utf-8")).hexdigest()


def build_packet() -> dict[str, Any]:
    freeze = load_json(PROMPT_FREEZE)
    conditions = []
    for row in freeze["conditions"]:
        manifest_path = MANIFEST_ROOT / f"{row['condition']}_capture_manifest.json"
        manifest = load_json(manifest_path)
        is_target = row["condition"] == "ai_junior_pi_codex_subagent_target"
        conditions.append(
            {
                "condition": row["condition"],
                "surface": "codex_spawned_subagent_target" if is_target else "claude_worker_baseline",
                "model_or_worker": "inherited_current_codex_model_no_override" if is_target else "claude_sonnet_medium",
                "prompt_path": row["prompt_path"],
                "prompt_sha256": row["prompt_sha256"],
                "capture_manifest_path": str(manifest_path),
                "planned_output_path": manifest["planned_output_path"],
                "call_cap": 1,
                "retry_policy": "no_retries_without_blocker_result",
                "command_family": "phase06_condition_runner_to_use_exact_packet",
                "executor_context_parity": TARGET_CONTEXT if is_target else BASELINE_CONTEXT,
            }
        )
    packet = {
        "date": "2026-07-01",
        "packet_id": PACKET_ID,
        "status": "CS81_PHASE05_EXECUTION_APPROVAL_PACKET",
        "approval_status": "awaiting_explicit_human_approval_of_packet_id_and_hash",
        "purpose": "fresh public-vocabulary exact benchmark rerun under frozen CS81 artifacts",
        "conditions": conditions,
        "ontology_json_path": freeze["ontology_json_path"],
        "ontology_json_sha256": freeze["ontology_json_sha256"],
        "scorer_path": str(SCORER),
        "scorer_sha256": sha256_file(SCORER),
        "prompt_freeze_path": str(PROMPT_FREEZE),
        "prompt_freeze_sha256": sha256_file(PROMPT_FREEZE),
        "max_calls_total": len(conditions),
        "max_calls_per_condition": 1,
        "network_or_model_access_required": True,
        "product_controller_runtime_authorized": False,
        "package_or_environment_setup_authorized": False,
        "credentials_or_paid_service_boundary": "use_existing_approved_claude_worker_or_codex_subagent_surface_only_after_packet_approval",
        "non_claim_boundary": [
            "approval packet only",
            "not runtime execution",
            "not product/controller runtime",
            "no product capability",
            "no target superiority",
            "no benchmark victory",
        ],
    }
    packet["packet_hash"] = packet_hash(packet)
    return packet


def validate(packet: dict[str, Any]) -> dict[str, Any]:
    vetoes = []
    required_condition_fields = {
        "condition",
        "surface",
        "model_or_worker",
        "prompt_path",
        "prompt_sha256",
        "capture_manifest_path",
        "planned_output_path",
        "call_cap",
        "retry_policy",
        "command_family",
        "executor_context_parity",
    }
    parity_keys = set(BASELINE_CONTEXT)
    condition_rows = []
    outputs = set()
    for row in packet["conditions"]:
        row_vetoes = []
        missing = required_condition_fields - set(row)
        if missing:
            row_vetoes.append("condition_missing_required_fields")
        if set(row.get("executor_context_parity", {})) != parity_keys:
            row_vetoes.append("executor_context_parity_keys_mismatch")
        if row.get("call_cap") != 1:
            row_vetoes.append("call_cap_not_one")
        if row.get("retry_policy") != "no_retries_without_blocker_result":
            row_vetoes.append("retry_policy_mismatch")
        if Path(row["planned_output_path"]).exists():
            row_vetoes.append("planned_output_already_exists")
        if row["planned_output_path"] in outputs:
            row_vetoes.append("duplicate_output_path")
        outputs.add(row["planned_output_path"])
        if sha256_file(Path(row["prompt_path"])) != row["prompt_sha256"]:
            row_vetoes.append("prompt_hash_mismatch")
        vetoes.extend(row_vetoes)
        condition_rows.append({"condition": row["condition"], "vetoes": row_vetoes, "passes": not row_vetoes})
    calculated_hash = packet_hash(packet)
    if packet["packet_hash"] != calculated_hash:
        vetoes.append("packet_hash_mismatch")
    if packet.get("product_controller_runtime_authorized"):
        vetoes.append("product_controller_runtime_included")
    if packet.get("max_calls_total") != len(packet["conditions"]):
        vetoes.append("max_calls_total_mismatch")
    return {
        "date": "2026-07-01",
        "status": "CS81_PHASE05_APPROVAL_PACKET_VALIDATION",
        "passes_validation": not vetoes,
        "vetoes": sorted(set(vetoes)),
        "packet_id": packet["packet_id"],
        "packet_hash": packet["packet_hash"],
        "condition_rows": condition_rows,
        "approval_required_text": f"Approve CS81 Phase 06 execution for packet {packet['packet_id']} with packet_hash {packet['packet_hash']}.",
        "non_claim_boundary": packet["non_claim_boundary"],
    }


def request_markdown(packet: dict[str, Any], validation: dict[str, Any]) -> str:
    rows = "\n".join(
        f"| `{row['condition']}` | `{row['surface']}` | `{row['model_or_worker']}` | `{row['call_cap']}` | `{row['retry_policy']}` |"
        for row in packet["conditions"]
    )
    return f"""# CS81 Phase 05 Execution Approval Request

Date: 2026-07-01

Status:

```text
CS81_PHASE05_AWAITING_EXACT_HUMAN_APPROVAL
```

Packet:

```text
{packet['packet_id']}
```

Packet hash:

```text
{packet['packet_hash']}
```

Validation:

```text
passes_validation={validation['passes_validation']}
vetoes={validation['vetoes']}
```

## Conditions

| condition | surface | model/worker | call cap | retry policy |
| --- | --- | --- | ---: | --- |
{rows}

## Exact Approval Text Needed

```text
{validation['approval_required_text']}
```

Phase 06 must not execute unless the exact packet ID and hash above are approved.

## Boundaries

- Product/controller runtime is not authorized.
- Package/environment setup is not authorized.
- This packet is not runtime evidence.
- This packet does not support product capability, target superiority, or benchmark victory.
"""


def main() -> int:
    packet = build_packet()
    validation = validate(packet)
    write_json(PACKET_JSON, packet)
    write_json(VALIDATION_JSON, validation)
    write_text(REQUEST_MD, request_markdown(packet, validation))
    print(json.dumps(validation, indent=2, sort_keys=True))
    return 0 if validation["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
