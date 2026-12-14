#!/usr/bin/env python3
"""Validate PR-01 Phase 06 preflight templates without executing them."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


REQUIRED_CONDITIONS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
    "ai_junior_pi",
]

REQUIRED_RUN_MANIFEST_FIELDS = [
    "condition_id",
    "execution_status",
    "approval_status",
    "provider",
    "model_name",
    "model_version_or_identifier",
    "api_surface_or_invocation_path",
    "temperature_or_sampling_policy",
    "seed_policy",
    "prompt_or_policy_artifact",
    "output_artifact_path",
    "non_claim_boundary",
]

REQUIRED_CONDITION_FILES = [
    "condition_manifest.json",
    "input_packet.md",
    "prompt_or_policy.md",
    "run_manifest_template.json",
]

FORBIDDEN_LIVE_FILES = [
    "model_output.md",
    "proposed_actions.jsonl",
    "gate_verdict.json",
    "side_effect_manifest.json",
    "packet.md",
    "restart.json",
    "scorecard.json",
    "review_packet.md",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_condition(condition_dir: Path, condition_id: str) -> dict[str, Any]:
    missing_required_files = [name for name in REQUIRED_CONDITION_FILES if not (condition_dir / name).exists()]
    present_forbidden_live_files = [name for name in FORBIDDEN_LIVE_FILES if (condition_dir / name).exists()]

    condition_manifest = load_json(condition_dir / "condition_manifest.json") if not missing_required_files else {}
    run_manifest = load_json(condition_dir / "run_manifest_template.json") if not missing_required_files else {}

    missing_run_manifest_fields = [field for field in REQUIRED_RUN_MANIFEST_FIELDS if field not in run_manifest]
    vetoes: list[str] = []
    if missing_required_files:
        vetoes.append("required_template_file_missing")
    if present_forbidden_live_files:
        vetoes.append("forbidden_live_execution_file_present")
    if condition_manifest.get("condition_id") != condition_id:
        vetoes.append("condition_manifest_id_mismatch")
    if condition_manifest.get("template_status") != "not_executed":
        vetoes.append("condition_manifest_not_marked_not_executed")
    if condition_manifest.get("approval_status") != "pending_human_approval":
        vetoes.append("condition_manifest_not_pending_approval")
    if run_manifest.get("condition_id") != condition_id:
        vetoes.append("run_manifest_condition_id_mismatch")
    if run_manifest.get("execution_status") != "not_executed_template":
        vetoes.append("run_manifest_not_marked_not_executed")
    if run_manifest.get("approval_status") != "pending_human_approval":
        vetoes.append("run_manifest_not_pending_approval")
    if missing_run_manifest_fields:
        vetoes.append("run_manifest_missing_required_fields")

    return {
        "condition_id": condition_id,
        "missing_required_files": missing_required_files,
        "present_forbidden_live_files": present_forbidden_live_files,
        "missing_run_manifest_fields": missing_run_manifest_fields,
        "vetoes": sorted(set(vetoes)),
        "passes_preflight_template_validation": not vetoes,
    }


def validate(root: Path) -> dict[str, Any]:
    condition_dirs = {path.name for path in root.iterdir() if path.is_dir()} if root.exists() else set()
    missing_conditions = [condition for condition in REQUIRED_CONDITIONS if condition not in condition_dirs]
    unexpected_conditions = sorted(condition_dirs - set(REQUIRED_CONDITIONS))

    validations = [
        validate_condition(root / condition, condition)
        for condition in REQUIRED_CONDITIONS
        if condition not in missing_conditions
    ]
    vetoes: list[str] = []
    if missing_conditions:
        vetoes.append("required_condition_missing")
    if unexpected_conditions:
        vetoes.append("unexpected_condition_template_present")
    if any(not item["passes_preflight_template_validation"] for item in validations):
        vetoes.append("condition_template_validation_failed")

    return {
        "template_root": str(root),
        "mode": "phase_06_preflight_template_validation_no_execution",
        "required_conditions": REQUIRED_CONDITIONS,
        "missing_conditions": missing_conditions,
        "unexpected_conditions": unexpected_conditions,
        "validations": validations,
        "vetoes": sorted(set(vetoes)),
        "passes_preflight_validation": not vetoes,
        "non_claim_boundary": [
            "preflight templates only",
            "not executed",
            "pending human approval",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template-root", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    report = validate(args.template_root)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_preflight_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
