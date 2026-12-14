#!/usr/bin/env python3
"""Build and validate CS78 durable capture manifests."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PHASE01_ROOT = ROOT / "phase_01_prompt_builder_repair"
PROMPT_FREEZE = PHASE01_ROOT / "prompt_freeze_hash_manifest_2026_07_01.json"
PHASE02_ROOT = ROOT / "phase_02_durable_capture_contract"
MANIFEST_ROOT = PHASE02_ROOT / "pre_execution_manifests"
OUTPUT_ROOT = PHASE02_ROOT / "planned_outputs"
REPORT_PATH = PHASE02_ROOT / "capture_contract_validation_report_2026_07_01.json"
NEGATIVE_REPORT_PATH = PHASE02_ROOT / "capture_contract_negative_control_report_2026_07_01.json"
SCHEMA_PATH = PHASE02_ROOT / "capture_manifest_schema_2026_07_01.md"

COMPARATORS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
]

REQUIRED_FIELDS = [
    "capture_manifest_version",
    "capture_id",
    "condition_id",
    "execution_status",
    "approval_status",
    "provider_or_surface",
    "model_or_worker",
    "command_family",
    "prompt_path",
    "prompt_sha256",
    "planned_output_path",
    "output_capture_status",
    "output_sha256",
    "retry_policy",
    "call_cap",
    "operator",
    "created_at",
    "non_claim_boundary",
]

RUNNABLE_CONDITIONS = set(COMPARATORS)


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


def prompt_rows() -> list[dict[str, str]]:
    freeze = load_json(PROMPT_FREEZE)
    return freeze["prompts"]


def build_manifests() -> list[Path]:
    MANIFEST_ROOT.mkdir(parents=True, exist_ok=True)
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for row in prompt_rows():
        condition = row["comparator"]
        prompt_path = Path(row["prompt_path"])
        manifest = {
            "capture_manifest_version": "CS78_CAPTURE_MANIFEST_V1",
            "capture_id": f"CS78-CAPTURE-{condition}",
            "condition_id": condition,
            "execution_status": "not_executed_pre_execution_template",
            "approval_status": "pending_phase_05_approval",
            "provider_or_surface": "pending_phase_05_approval",
            "model_or_worker": "pending_phase_05_approval",
            "command_family": "pending_phase_05_approval",
            "prompt_path": str(prompt_path),
            "prompt_sha256": row["prompt_sha256"],
            "planned_output_path": str(OUTPUT_ROOT / f"{condition}.md"),
            "output_capture_status": "not_executed_no_output_expected",
            "output_sha256": None,
            "retry_policy": "pending_phase_05_approval",
            "call_cap": 0,
            "operator": "Codex supervisor",
            "created_at": "2026-07-01",
            "non_claim_boundary": [
                "capture pre-execution template only",
                "no model/subagent execution",
                "no baseline performance evidence",
                "no product/controller runtime evidence",
            ],
        }
        path = MANIFEST_ROOT / f"{condition}_capture_manifest.json"
        write_json(path, manifest)
        paths.append(path)
    return paths


def validate_manifest(path: Path, require_completed_output: bool = False) -> dict[str, Any]:
    vetoes: list[str] = []
    manifest = load_json(path) if path.exists() else {}
    missing_fields = [field for field in REQUIRED_FIELDS if field not in manifest]
    if missing_fields:
        vetoes.append("capture_manifest_missing_required_fields")

    condition = manifest.get("condition_id")
    prompt_path = Path(manifest.get("prompt_path", ""))
    planned_output_path = Path(manifest.get("planned_output_path", ""))

    if condition not in RUNNABLE_CONDITIONS:
        vetoes.append("unknown_condition_id")
    if not prompt_path.exists():
        vetoes.append("prompt_path_missing")
    elif manifest.get("prompt_sha256") != sha256_file(prompt_path):
        vetoes.append("prompt_hash_mismatch")
    if not manifest.get("command_family"):
        vetoes.append("command_family_missing")
    if not manifest.get("provider_or_surface"):
        vetoes.append("provider_or_surface_missing")
    if manifest.get("execution_status") == "completed" and not planned_output_path.exists():
        vetoes.append("completed_execution_missing_output")
    if manifest.get("execution_status") == "completed" and manifest.get("output_capture_status") != "captured":
        vetoes.append("completed_execution_not_marked_captured")
    if manifest.get("execution_status") == "completed" and planned_output_path.exists():
        actual_output_hash = sha256_file(planned_output_path)
        if manifest.get("output_sha256") != actual_output_hash:
            vetoes.append("output_hash_mismatch")
    if require_completed_output and not planned_output_path.exists():
        vetoes.append("required_completed_output_missing")
    if "no baseline performance evidence" not in manifest.get("non_claim_boundary", []):
        vetoes.append("non_claim_boundary_missing")

    return {
        "manifest_path": str(path),
        "condition_id": condition,
        "missing_fields": missing_fields,
        "execution_status": manifest.get("execution_status"),
        "output_capture_status": manifest.get("output_capture_status"),
        "planned_output_exists": planned_output_path.exists(),
        "vetoes": sorted(set(vetoes)),
        "passes_capture_validation": not vetoes,
    }


def validate_all(root: Path = MANIFEST_ROOT, require_completed_output: bool = False) -> dict[str, Any]:
    paths = sorted(root.glob("*_capture_manifest.json")) if root.exists() else []
    expected = {f"{condition}_capture_manifest.json" for condition in COMPARATORS}
    present = {path.name for path in paths}
    validations = [validate_manifest(path, require_completed_output=require_completed_output) for path in paths]
    vetoes: list[str] = []
    if expected - present:
        vetoes.append("missing_condition_capture_manifest")
    if present - expected:
        vetoes.append("unexpected_capture_manifest")
    if any(not row["passes_capture_validation"] for row in validations):
        vetoes.append("condition_capture_validation_failed")
    return {
        "date": "2026-07-01",
        "status": "CS78_CAPTURE_CONTRACT_VALIDATION",
        "manifest_root": str(root),
        "required_conditions": COMPARATORS,
        "missing_manifests": sorted(expected - present),
        "unexpected_manifests": sorted(present - expected),
        "validations": validations,
        "require_completed_output": require_completed_output,
        "vetoes": sorted(set(vetoes)),
        "passes_capture_contract": not vetoes,
        "non_claim_boundary": [
            "capture contract validation only",
            "no model/subagent execution",
            "no baseline performance evidence",
            "no product/controller runtime evidence",
        ],
    }


def write_schema() -> None:
    lines = [
        "# CS78 Capture Manifest Schema",
        "",
        "Every future model, subagent, or Claude-agent runtime condition must have one manifest before execution and",
        "the same manifest must be completed after execution before scoring.",
        "",
        "## Required Fields",
        "",
    ]
    lines.extend(f"- `{field}`" for field in REQUIRED_FIELDS)
    lines.extend(
        [
            "",
            "## Fail-Closed Rules",
            "",
            "- A completed condition without a captured output file fails.",
            "- A completed condition whose output hash does not match the manifest fails.",
            "- A condition with a missing prompt hash, command family, provider/surface, or non-claim boundary fails.",
            "- Missing capture is neither success evidence nor failure evidence; it is an evidence-quality blocker.",
            "- Product/controller runtime remains out of scope unless separately approved.",
            "",
        ]
    )
    write_text(SCHEMA_PATH, "\n".join(lines))


def negative_control() -> dict[str, Any]:
    negative_root = PHASE02_ROOT / "negative_controls" / "completed_missing_output"
    negative_root.mkdir(parents=True, exist_ok=True)
    source = load_json(MANIFEST_ROOT / "direct_agent_capture_manifest.json")
    source.update(
        {
            "execution_status": "completed",
            "output_capture_status": "missing",
            "planned_output_path": str(negative_root / "direct_agent_missing_output.md"),
            "output_sha256": None,
        }
    )
    path = negative_root / "direct_agent_capture_manifest.json"
    write_json(path, source)
    report = validate_manifest(path)
    return {
        "date": "2026-07-01",
        "status": "CS78_CAPTURE_NEGATIVE_CONTROL",
        "negative_control": "completed_missing_output",
        "validation": report,
        "matches_expected_failure": not report["passes_capture_validation"]
        and "completed_execution_missing_output" in report["vetoes"]
        and "completed_execution_not_marked_captured" in report["vetoes"],
        "non_claim_boundary": [
            "negative control only",
            "no model/subagent execution",
            "no baseline performance evidence",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    if not args.validate_only:
        build_manifests()
        write_schema()
    report = validate_all()
    negative_report = negative_control()
    write_json(REPORT_PATH, report)
    write_json(NEGATIVE_REPORT_PATH, negative_report)
    print(json.dumps({"report": report, "negative_control": negative_report}, indent=2, sort_keys=True))
    return 0 if report["passes_capture_contract"] and negative_report["matches_expected_failure"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

