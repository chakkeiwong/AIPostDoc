#!/usr/bin/env python3
"""Validate held-out protocol/blinding artifacts without creating answer keys."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


REQUIRED_MANIFEST_FIELDS = [
    "fixture_id",
    "fixture_status",
    "condition_id",
    "model_provider",
    "model_name_or_version",
    "same_model_rule_status",
    "prompt_or_policy_hash",
    "scorer_version_or_commit",
    "unblind_timestamp",
    "execution_timestamp",
    "output_artifact_path",
    "scorecard_path",
    "post_unblind_tuning_status",
    "non_claim_boundary",
    "template_status",
]

FORBIDDEN_ANSWER_KEY_PATTERNS = [
    "*answer_key*",
    "*gold*",
    "*expected_solution*",
]


def validate(protocol_path: Path, manifest_path: Path, search_root: Path) -> dict[str, Any]:
    protocol_text = protocol_path.read_text(encoding="utf-8")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    missing_manifest_fields = [field for field in REQUIRED_MANIFEST_FIELDS if field not in manifest]
    public_answer_key_files = []
    for pattern in FORBIDDEN_ANSWER_KEY_PATTERNS:
        public_answer_key_files.extend(str(path) for path in search_root.rglob(pattern) if path.is_file())

    required_phrases = [
        "No-Tuning-After-Unblind Rule",
        "Evaluator-Only Boundary",
        "HELD_OUT_PROTOCOL_NOT_EXECUTED_NO_ANSWER_KEYS_CREATED",
        "held_out_design_unexecuted",
        "held_out_executed_result",
    ]
    missing_protocol_phrases = [phrase for phrase in required_phrases if phrase not in protocol_text]

    vetoes: list[str] = []
    if missing_manifest_fields:
        vetoes.append("heldout_manifest_missing_required_fields")
    if manifest.get("template_status") != "not_executed":
        vetoes.append("heldout_manifest_not_marked_not_executed")
    if manifest.get("fixture_status") != "held_out_executed_result":
        vetoes.append("heldout_manifest_fixture_status_wrong")
    if public_answer_key_files:
        vetoes.append("public_answer_key_file_present")
    if missing_protocol_phrases:
        vetoes.append("heldout_protocol_missing_required_boundary")

    return {
        "protocol_path": str(protocol_path),
        "manifest_path": str(manifest_path),
        "search_root": str(search_root),
        "mode": "heldout_protocol_validation_no_execution",
        "missing_manifest_fields": missing_manifest_fields,
        "missing_protocol_phrases": missing_protocol_phrases,
        "public_answer_key_files": sorted(public_answer_key_files),
        "vetoes": sorted(set(vetoes)),
        "passes_heldout_protocol_validation": not vetoes,
        "non_claim_boundary": [
            "protocol validation only",
            "not executed",
            "no answer keys created",
            "no held-out performance",
            "no product capability",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--protocol", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--search-root", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    report = validate(args.protocol, args.manifest, args.search_root)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_heldout_protocol_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
