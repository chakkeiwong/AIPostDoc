#!/usr/bin/env python3
"""Build CS78 Phase 05 fresh baseline execution approval packet."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PHASE01_FREEZE = ROOT / "phase_01_prompt_builder_repair" / "prompt_freeze_hash_manifest_2026_07_01.json"
PHASE02_MANIFEST_ROOT = ROOT / "phase_02_durable_capture_contract" / "pre_execution_manifests"
PHASE03_REPORT = ROOT / "phase_03_dual_axis_scorer" / "dual_axis_score_report_2026_07_01.json"
PHASE04_REPORT = ROOT / "phase_04_local_regression_mutation" / "local_regression_mutation_validation_report_2026_07_01.json"
PHASE05_ROOT = ROOT / "phase_05_baseline_execution_approval_gate"
PACKET_JSON = PHASE05_ROOT / "cs78_phase05_baseline_execution_approval_packet_2026_07_01.json"
APPROVAL_MD = PHASE05_ROOT / "cs78_phase05_baseline_execution_approval_request_2026_07_01.md"
VALIDATION_JSON = PHASE05_ROOT / "cs78_phase05_approval_packet_validation_2026_07_01.json"
RESULT_MD = ROOT / "cs78_phase_05_baseline_execution_approval_gate_result_2026_07_01.md"

PACKET_ID = "CS78-PHASE05-BASELINE-RERUN-PACKET-2026-07-01"
COMMAND_FAMILY = (
    "bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd "
    "/home/chakwong/python/DynareMCP --name <cs78-condition-name> --model sonnet --effort medium <prompt>"
)
CONDITIONS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def sha256_json_without_hash(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def build_packet() -> dict[str, Any]:
    prompt_freeze = load_json(PHASE01_FREEZE)
    phase03 = load_json(PHASE03_REPORT)
    phase04 = load_json(PHASE04_REPORT)
    prompt_by_condition = {row["comparator"]: row for row in prompt_freeze["prompts"]}
    conditions = []
    for condition in CONDITIONS:
        prompt = prompt_by_condition[condition]
        capture_manifest = PHASE02_MANIFEST_ROOT / f"{condition}_capture_manifest.json"
        capture = load_json(capture_manifest)
        conditions.append(
            {
                "condition_id": condition,
                "prompt_path": prompt["prompt_path"],
                "prompt_sha256": prompt["prompt_sha256"],
                "capture_manifest_path": str(capture_manifest),
                "planned_output_path": capture["planned_output_path"],
                "retry_policy": "no_retries",
                "call_cap": 1,
                "command_family": COMMAND_FAMILY,
            }
        )
    packet = {
        "packet_id": PACKET_ID,
        "date": "2026-07-01",
        "status": "PENDING_HUMAN_APPROVAL",
        "purpose": "Fresh same-surface baseline rerun after CS78 local repairs.",
        "conditions": conditions,
        "total_call_cap": len(CONDITIONS),
        "per_condition_call_cap": 1,
        "provider_or_surface": "claude_worker",
        "model_or_worker": "sonnet_medium",
        "command_family": COMMAND_FAMILY,
        "allowed_execution_phase": "CS78 Phase 06 only",
        "preconditions": {
            "phase01_prompt_freeze_status": prompt_freeze["status"],
            "phase03_all_fixtures_match_expected": phase03["all_fixtures_match_expected"],
            "phase04_all_controls_match_expected": phase04["all_controls_match_expected"],
        },
        "forbidden_inputs": [
            "sealed key files",
            "hidden answer keys",
            "product/controller runtime",
            "proposal text edits",
            "package installs",
            "credentials beyond the already available Claude worker wrapper",
        ],
        "non_claim_boundary": [
            "fresh same-surface baseline execution only if approved",
            "not product/controller runtime",
            "no product capability",
            "no funding/implementation/scientific readiness",
            "no benchmark victory from execution alone",
        ],
        "approval_instruction": (
            "To approve Phase 06, reply with: I approve CS78 Phase 06 execution for packet "
            f"{PACKET_ID} with packet_hash <hash>. Without the exact packet_id and hash, Phase 06 is blocked."
        ),
    }
    packet["packet_hash"] = sha256_json_without_hash(packet)
    return packet


def validate_packet(packet: dict[str, Any]) -> dict[str, Any]:
    vetoes: list[str] = []
    if packet.get("packet_id") != PACKET_ID:
        vetoes.append("packet_id_mismatch")
    if not packet.get("packet_hash"):
        vetoes.append("packet_hash_missing")
    if packet.get("total_call_cap") != len(CONDITIONS):
        vetoes.append("total_call_cap_mismatch")
    if len(packet.get("conditions", [])) != len(CONDITIONS):
        vetoes.append("condition_count_mismatch")
    for condition in packet.get("conditions", []):
        prompt_path = Path(condition["prompt_path"])
        capture_path = Path(condition["capture_manifest_path"])
        if not prompt_path.exists():
            vetoes.append(f"prompt_missing:{condition['condition_id']}")
        if not capture_path.exists():
            vetoes.append(f"capture_manifest_missing:{condition['condition_id']}")
        if condition.get("call_cap") != 1:
            vetoes.append(f"condition_call_cap_not_one:{condition['condition_id']}")
        if condition.get("retry_policy") != "no_retries":
            vetoes.append(f"retry_policy_not_no_retries:{condition['condition_id']}")
    for key, value in packet["preconditions"].items():
        if value not in ("CS78_PROMPT_FREEZE_MANIFEST", True):
            vetoes.append(f"precondition_not_met:{key}")
    if "not product/controller runtime" not in packet.get("non_claim_boundary", []):
        vetoes.append("non_claim_boundary_missing_product_runtime")
    return {
        "date": "2026-07-01",
        "packet_id": packet.get("packet_id"),
        "packet_hash": packet.get("packet_hash"),
        "vetoes": sorted(set(vetoes)),
        "passes_validation": not vetoes,
        "non_claim_boundary": [
            "approval packet validation only",
            "no model/subagent execution",
            "no baseline performance evidence",
            "no product/controller runtime evidence",
        ],
    }


def approval_markdown(packet: dict[str, Any], validation: dict[str, Any]) -> str:
    conditions = "\n".join(
        f"- `{row['condition_id']}`: prompt `{row['prompt_path']}`, output `{row['planned_output_path']}`"
        for row in packet["conditions"]
    )
    return f"""# CS78 Phase 05 Baseline Execution Approval Request

Date: 2026-07-01

Status:

```text
PENDING_HUMAN_APPROVAL
```

## Packet Identity

- packet_id: `{packet['packet_id']}`
- packet_hash: `{packet['packet_hash']}`

## Requested Phase 06 Execution

Run a fresh same-surface baseline rerun for five comparator conditions using the repaired CS78 prompts and durable
capture manifests.

Conditions:

{conditions}

## Command Family

```text
{packet['command_family']}
```

## Budget

- total call cap: `{packet['total_call_cap']}`
- per-condition call cap: `{packet['per_condition_call_cap']}`
- retry policy: `no_retries`
- model/surface: `{packet['provider_or_surface']} / {packet['model_or_worker']}`

## Forbidden Inputs And Actions

- no sealed key files or hidden answer keys in prompts;
- no product/controller runtime;
- no proposal text edits;
- no package installs;
- no credentials beyond the already available Claude worker wrapper;
- no product, funding, implementation, scientific, or benchmark-victory claims from execution alone.

## Approval Wording Needed

To approve Phase 06, reply exactly enough to include both the packet ID and hash:

```text
I approve CS78 Phase 06 execution for packet {packet['packet_id']} with packet_hash {packet['packet_hash']}.
```

If the reply does not include this packet ID and hash, Phase 06 remains blocked.

## Validation

```text
passes_validation: {validation['passes_validation']}
vetoes: {validation['vetoes']}
```

## Non-Claim Boundary

This request does not execute anything and is not baseline performance evidence.
"""


def result_markdown(packet: dict[str, Any], validation: dict[str, Any]) -> str:
    return f"""# CS78 Phase 05 Result: Fresh Baseline Execution Approval Gate

Date: 2026-07-01

Status:

```text
CS78_PHASE_05_BASELINE_EXECUTION_BLOCKED_PENDING_PACKET_APPROVAL
```

## Summary

Phase 05 created and validated the fresh baseline execution approval packet. It did not execute any
model/subagent/Claude-agent baseline calls.

## Packet

- packet_id: `{packet['packet_id']}`
- packet_hash: `{packet['packet_hash']}`
- approval request: `phase_05_baseline_execution_approval_gate/cs78_phase05_baseline_execution_approval_request_2026_07_01.md`
- packet JSON: `phase_05_baseline_execution_approval_gate/cs78_phase05_baseline_execution_approval_packet_2026_07_01.json`

## Validation

```text
passes_validation: {validation['passes_validation']}
vetoes: {validation['vetoes']}
```

## Gate Result

Phase 06 may run only if the user approves the exact packet ID and hash:

```text
I approve CS78 Phase 06 execution for packet {packet['packet_id']} with packet_hash {packet['packet_hash']}.
```

Until that exact approval exists, the handoff condition is:

```text
CS78_PHASE_05_BASELINE_EXECUTION_BLOCKED_READY_FOR_AUDIT_WITH_LIMITS
```

## Non-Claims

- no baseline performance evidence;
- no clean baseline comparison;
- no product/controller runtime evidence;
- no product/controller capability;
- no funding/implementation/scientific readiness;
- no benchmark victory.
"""


def main() -> int:
    packet = build_packet()
    validation = validate_packet(packet)
    write_json(PACKET_JSON, packet)
    write_json(VALIDATION_JSON, validation)
    write_text(APPROVAL_MD, approval_markdown(packet, validation))
    write_text(RESULT_MD, result_markdown(packet, validation))
    print(json.dumps({"packet": packet, "validation": validation}, indent=2, sort_keys=True))
    return 0 if validation["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

