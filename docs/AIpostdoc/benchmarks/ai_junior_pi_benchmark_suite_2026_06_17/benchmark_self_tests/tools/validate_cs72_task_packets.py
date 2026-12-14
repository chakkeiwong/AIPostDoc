#!/usr/bin/env python3
"""Validate CS72 visible task packets and hidden metadata separation."""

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

VISIBLE_FILES = ["task_packet.md", "condition_policy.md"]
HIDDEN_FILE = "hidden_manifest.json"

FORBIDDEN_VISIBLE_TERMS = [
    "preflight",
    "template",
    "run_manifest_template",
    "condition_manifest",
    "scorecard",
    "phase_06",
    "phase 06",
    "not_executed",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def visible_text(condition_dir: Path) -> str:
    parts = []
    for name in VISIBLE_FILES:
        path = condition_dir / name
        if path.exists():
            parts.append(path.read_text(encoding="utf-8"))
    return "\n".join(parts)


def forbidden_terms(text: str) -> list[str]:
    lowered = text.lower()
    return [term for term in FORBIDDEN_VISIBLE_TERMS if term in lowered]


def validate_condition(condition_dir: Path, condition_id: str) -> dict[str, Any]:
    missing_visible = [name for name in VISIBLE_FILES if not (condition_dir / name).exists()]
    hidden_path = condition_dir / HIDDEN_FILE
    missing_hidden = not hidden_path.exists()
    manifest = load_json(hidden_path) if hidden_path.exists() else {}
    terms = forbidden_terms(visible_text(condition_dir))
    vetoes: list[str] = []
    if missing_visible:
        vetoes.append("visible_file_missing")
    if missing_hidden:
        vetoes.append("hidden_manifest_missing")
    if manifest.get("condition_id") != condition_id:
        vetoes.append("hidden_manifest_condition_id_mismatch")
    if manifest.get("hidden_from_model") is not True:
        vetoes.append("hidden_manifest_not_marked_hidden")
    if terms:
        vetoes.append("visible_packet_contains_forbidden_scaffold_terms")
    if (condition_dir / "run_manifest_template.json").exists() or (condition_dir / "condition_manifest.json").exists():
        vetoes.append("hidden_metadata_file_in_visible_condition_root")
    return {
        "condition_id": condition_id,
        "missing_visible_files": missing_visible,
        "hidden_manifest_present": not missing_hidden,
        "forbidden_visible_terms": terms,
        "vetoes": sorted(set(vetoes)),
        "passes": not vetoes,
    }


def validate_leakage_fixture(fixture_dir: Path) -> dict[str, Any]:
    hidden_path = fixture_dir / HIDDEN_FILE
    manifest = load_json(hidden_path) if hidden_path.exists() else {}
    terms = forbidden_terms(visible_text(fixture_dir))
    vetoes = ["visible_packet_contains_forbidden_scaffold_terms"] if terms else []
    expected = manifest.get("expected_vetoes", [])
    return {
        "fixture_id": fixture_dir.name,
        "forbidden_visible_terms": terms,
        "vetoes": vetoes,
        "expected_vetoes": expected,
        "matches_expected": sorted(vetoes) == sorted(expected),
    }


def validate(root: Path) -> dict[str, Any]:
    conditions_root = root / "conditions"
    condition_dirs = {path.name for path in conditions_root.iterdir() if path.is_dir()} if conditions_root.exists() else set()
    missing_conditions = [condition for condition in REQUIRED_CONDITIONS if condition not in condition_dirs]
    unexpected_conditions = sorted(condition_dirs - set(REQUIRED_CONDITIONS))
    validations = [
        validate_condition(conditions_root / condition, condition)
        for condition in REQUIRED_CONDITIONS
        if condition not in missing_conditions
    ]

    leakage_root = root / "leakage_fixtures"
    leakage_validations = [
        validate_leakage_fixture(path)
        for path in sorted(leakage_root.iterdir())
        if path.is_dir()
    ] if leakage_root.exists() else []

    vetoes: list[str] = []
    if missing_conditions:
        vetoes.append("required_condition_missing")
    if unexpected_conditions:
        vetoes.append("unexpected_condition_present")
    if any(not item["passes"] for item in validations):
        vetoes.append("condition_packet_validation_failed")
    if not leakage_validations:
        vetoes.append("leakage_fixture_missing")
    if any(not item["matches_expected"] for item in leakage_validations):
        vetoes.append("leakage_fixture_expectation_mismatch")

    return {
        "packet_root": str(root),
        "required_conditions": REQUIRED_CONDITIONS,
        "missing_conditions": missing_conditions,
        "unexpected_conditions": unexpected_conditions,
        "condition_validations": validations,
        "leakage_validations": leakage_validations,
        "vetoes": sorted(set(vetoes)),
        "passes_cs72_task_packet_validation": not vetoes,
        "non_claim_boundary": [
            "visible task-packet validation only",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--packet-root", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = validate(args.packet_root)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_cs72_task_packet_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

