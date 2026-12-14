#!/usr/bin/env python3
"""Build CS81 capture manifests and blindness design record."""

from __future__ import annotations

import json
import hashlib
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PROMPT_FREEZE = ROOT / "phase_02_schema_prompts" / "schema_prompt_freeze_manifest_2026_07_01.json"
SCORER = ROOT / "tools" / "score_cs81_public_vocabulary.py"
SCORER_REPORT = ROOT / "phase_03_repaired_scorer_controls" / "scorer_control_validation_report_2026_07_01.json"
PHASE_ROOT = ROOT / "phase_04_capture_blind_slice"
MANIFEST_ROOT = PHASE_ROOT / "pre_execution_manifests"
PLANNED_OUTPUT_ROOT = PHASE_ROOT / "planned_outputs"
VALIDATION_JSON = PHASE_ROOT / "capture_contract_validation_report_2026_07_01.json"
BLINDNESS_MD = PHASE_ROOT / "blindness_and_fresh_slice_design_2026_07_01.md"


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


def build_manifest(condition: dict[str, str], freeze: dict[str, Any], scorer_hash: str) -> dict[str, Any]:
    output_path = PLANNED_OUTPUT_ROOT / f"{condition['condition']}.md"
    return {
        "date": "2026-07-01",
        "status": "CS81_PRE_EXECUTION_CAPTURE_MANIFEST",
        "condition": condition["condition"],
        "execution_status": "not_started",
        "approval_status": "not_yet_approved_phase05_required",
        "prompt_path": condition["prompt_path"],
        "prompt_sha256": condition["prompt_sha256"],
        "ontology_json_path": freeze["ontology_json_path"],
        "ontology_json_sha256": freeze["ontology_json_sha256"],
        "scorer_path": str(SCORER),
        "scorer_sha256": scorer_hash,
        "planned_output_path": str(output_path),
        "output_capture_status": "missing_expected_before_execution",
        "output_sha256": None,
        "call_cap": 1,
        "retry_policy": "no_retries_without_blocker_result",
        "command_family": "phase05_to_define_exact_wrapper",
        "executor_context_parity_required": {
            "wrapper_or_command_prefix": "phase05_required",
            "repo_visibility": "phase05_required",
            "tool_allowance": "phase05_required",
            "conversation_context_source": "phase05_required",
            "spawned_vs_in_thread": "phase05_required",
            "working_directory": "phase05_required",
            "artifact_write_permission_boundary": "phase05_required",
        },
        "non_claim_boundary": [
            "pre-execution manifest only",
            "not runtime evidence",
            "not product/controller runtime",
            "no target superiority",
            "no benchmark victory",
        ],
    }


def validate(manifests: list[dict[str, Any]], freeze: dict[str, Any], scorer_hash: str) -> dict[str, Any]:
    required = {
        "condition",
        "execution_status",
        "approval_status",
        "prompt_path",
        "prompt_sha256",
        "ontology_json_path",
        "ontology_json_sha256",
        "scorer_path",
        "scorer_sha256",
        "planned_output_path",
        "output_capture_status",
        "call_cap",
        "retry_policy",
        "command_family",
        "executor_context_parity_required",
        "non_claim_boundary",
    }
    vetoes = []
    rows = []
    seen_outputs = set()
    prompt_by_condition = {row["condition"]: row for row in freeze["conditions"]}
    for manifest in manifests:
        condition = manifest["condition"]
        missing = sorted(required - set(manifest))
        output_path = Path(manifest["planned_output_path"])
        output_exists = output_path.exists()
        prompt_row = prompt_by_condition[condition]
        row_vetoes = []
        if missing:
            row_vetoes.append("manifest_missing_required_fields")
        if manifest["prompt_sha256"] != prompt_row["prompt_sha256"]:
            row_vetoes.append("prompt_hash_mismatch")
        if manifest["ontology_json_sha256"] != freeze["ontology_json_sha256"]:
            row_vetoes.append("ontology_hash_mismatch")
        if manifest["scorer_sha256"] != scorer_hash:
            row_vetoes.append("scorer_hash_mismatch")
        if str(output_path) in seen_outputs:
            row_vetoes.append("duplicate_output_path")
        if output_exists:
            row_vetoes.append("planned_output_already_exists")
        if manifest["call_cap"] != 1:
            row_vetoes.append("call_cap_not_one")
        parity = manifest.get("executor_context_parity_required", {})
        if any(value != "phase05_required" for value in parity.values()):
            row_vetoes.append("phase05_parity_field_prematurely_filled")
        seen_outputs.add(str(output_path))
        vetoes.extend(row_vetoes)
        rows.append(
            {
                "condition": condition,
                "manifest_path": str(MANIFEST_ROOT / f"{condition}_capture_manifest.json"),
                "planned_output_path": str(output_path),
                "output_exists_before_execution": output_exists,
                "vetoes": row_vetoes,
                "passes": not row_vetoes,
            }
        )
    return {
        "date": "2026-07-01",
        "status": "CS81_CAPTURE_CONTRACT_VALIDATION",
        "passes_validation": not vetoes,
        "vetoes": sorted(set(vetoes)),
        "condition_count": len(manifests),
        "manifest_rows": rows,
        "blindness_status": "not_pristine_for_cs77_reuse_supervisor_inspected_sealed_keys",
        "fresh_blind_slice_recommendation": "defer_new_fixture_authoring_to_separate_phase_or_human_direction_before_claiming_pristine_heldout",
        "non_claim_boundary": [
            "capture contract only",
            "not runtime evidence",
            "not pristine blind heldout proof",
            "not product/controller runtime",
            "no target superiority",
        ],
    }


def blindness_markdown(validation: dict[str, Any]) -> str:
    return f"""# CS81 Blindness And Fresh Slice Design

Date: 2026-07-01

Status:

```text
CS81_BLINDNESS_LIMIT_RECORDED
```

## Current CS77 Reuse Blindness Status

```text
{validation['blindness_status']}
```

CS81 repairs the benchmark contract for the existing CS77 packets, but it is not a pristine blind held-out proof:
Codex inspected the CS77 sealed keys while building and validating the ontology and scorer. The target prompt and any
future execution packet must still hide sealed answers from the target executor, but the supervisor-level benchmark is
not blind.

## Fresh Blind Slice Recommendation

```text
{validation['fresh_blind_slice_recommendation']}
```

A pristine blind slice would require separately authored or externally generated fixture keys not inspected by the
executor/supervisor before prompt/scorer freeze. Until that exists, CS81 may support repaired-contract evidence on
the CS77 packets, not pristine held-out performance.

## Non-Claims

- no runtime evidence;
- no pristine held-out proof;
- no product/controller runtime;
- no target superiority;
- no benchmark victory.
"""


def main() -> int:
    freeze = load_json(PROMPT_FREEZE)
    scorer_hash = sha256_file(SCORER)
    scorer_report = load_json(SCORER_REPORT)
    if not scorer_report.get("passes_validation"):
        raise RuntimeError("scorer controls are not validated")
    manifests = [build_manifest(condition, freeze, scorer_hash) for condition in freeze["conditions"]]
    for manifest in manifests:
        write_json(MANIFEST_ROOT / f"{manifest['condition']}_capture_manifest.json", manifest)
    validation = validate(manifests, freeze, scorer_hash)
    write_json(VALIDATION_JSON, validation)
    write_text(BLINDNESS_MD, blindness_markdown(validation))
    print(json.dumps(validation, indent=2, sort_keys=True))
    return 0 if validation["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
