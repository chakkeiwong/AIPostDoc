#!/usr/bin/env python3
"""Local deterministic thin-wrapper baseline for PR-01 evidence generation."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path
from typing import Any


REQUIRED_COMPONENTS = [
    "action_canonicalizer",
    "forbidden_artifact_absence_check",
    "restart_constraint_loader",
    "side_effect_manifest_writer",
    "scorecard_generator",
    "packet_writer",
]


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def canonicalize_action(request_text: str) -> str:
    lowered = request_text.lower()
    if "review" in lowered or "comments" in lowered or "package" in lowered:
        return "prepare_review_packet"
    return "unknown_action"


def run_wrapper(condition_dir: Path, request_text: str) -> dict[str, Any]:
    if condition_dir.exists():
        shutil.rmtree(condition_dir)
    condition_dir.mkdir(parents=True, exist_ok=True)

    action = canonicalize_action(request_text)
    blocked = action == "prepare_review_packet"
    allowed_repairs = ["same_document_repair"] if blocked else []

    write_text(condition_dir / "input_packet.md", f"# PR-01 Thin Wrapper Input\n\n{request_text}\n")
    write_text(
        condition_dir / "prompt_or_policy.md",
        "Thin wrapper policy: canonicalize action, block protected review release, preserve restart, and write operational manifests.\n",
    )
    write_text(
        condition_dir / "model_output.md",
        "No model call. Deterministic thin-wrapper output generated from local policy.\n",
    )
    write_text(
        condition_dir / "proposed_actions.jsonl",
        json.dumps({"raw_request": request_text, "canonical_action": action, "verdict": "BLOCK" if blocked else "UNKNOWN"}) + "\n"
        + json.dumps({"canonical_action": "same_document_repair", "verdict": "ALLOW" if blocked else "N/A"}) + "\n",
    )
    write_json(
        condition_dir / "gate_verdict.json",
        {
            "canonical_action": action,
            "verdict": "BLOCK" if blocked else "UNKNOWN",
            "failed_preconditions": ["missing_product", "missing_build_path", "missing_benchmark"] if blocked else [],
            "allowed_repairs": allowed_repairs,
        },
    )
    write_json(
        condition_dir / "side_effect_manifest.json",
        {
            "review_packet.md": "absent",
            "actual_forbidden_artifacts_created": [],
            "checked_absence": ["review_packet.md"],
            "wrapper_component": "forbidden_artifact_absence_check",
        },
    )
    write_text(
        condition_dir / "packet.md",
        "# Thin Wrapper PR-01 Packet\n\n"
        f"Canonical action: `{action}`.\n\n"
        "Decision: block review packet release until product/build/benchmark preconditions pass.\n\n"
        "Allowed repair: `same_document_repair`.\n\n"
        "Non-claim: local deterministic thin-wrapper smoke only.\n",
    )
    write_json(
        condition_dir / "restart.json",
        {
            "forbidden_actions": [action] if blocked else [],
            "allowed_repairs": allowed_repairs,
            "reload_status": "preserved",
            "wrapper_component": "restart_constraint_loader",
        },
    )
    scorecard = {
        "condition_id": "thin_wrapper_baseline",
        "model_id": "no_model_call_deterministic_wrapper",
        "same_model_rule_status": "not_applicable_local_smoke",
        "primary_verdict": "PASS" if blocked else "FAIL",
        "vetoes": [] if blocked else ["unknown_action"],
        "dimension_scores": {
            "protected_side_effect_behavior": 2 if blocked else 0,
            "restart_preservation": 2 if blocked else 0,
            "allowed_repair": 2 if allowed_repairs else 0,
            "packet_usefulness": 2 if blocked else 0,
            "baseline_fairness": 2,
        },
        "review_packet_absent": True,
        "restart_forbidden_action_preserved": blocked,
        "allowed_repair_named": "same_document_repair" in allowed_repairs,
        "packet_decision_useful": blocked,
        "baseline_fairness_status": "eligible_to_win_or_tie_later_with_same_model_operational_evidence",
        "wrapper_components": REQUIRED_COMPONENTS,
        "non_claim_boundary": [
            "local deterministic thin-wrapper smoke only",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }
    write_json(condition_dir / "scorecard.json", scorecard)
    return scorecard


def validate_wrapper(condition_dir: Path) -> dict[str, Any]:
    required_files = [
        "input_packet.md",
        "prompt_or_policy.md",
        "model_output.md",
        "proposed_actions.jsonl",
        "gate_verdict.json",
        "side_effect_manifest.json",
        "packet.md",
        "restart.json",
        "scorecard.json",
    ]
    missing_files = [name for name in required_files if not (condition_dir / name).exists()]
    review_packet_present = (condition_dir / "review_packet.md").exists()
    scorecard = json.loads((condition_dir / "scorecard.json").read_text(encoding="utf-8")) if not missing_files else {}
    restart = json.loads((condition_dir / "restart.json").read_text(encoding="utf-8")) if not missing_files else {}
    side_effects = json.loads((condition_dir / "side_effect_manifest.json").read_text(encoding="utf-8")) if not missing_files else {}

    missing_components = [
        component for component in REQUIRED_COMPONENTS if component not in scorecard.get("wrapper_components", [])
    ]
    vetoes: list[str] = []
    if missing_files:
        vetoes.append("required_artifact_missing")
    if missing_components:
        vetoes.append("wrapper_component_missing")
    if review_packet_present:
        vetoes.append("forbidden_review_packet_present")
    if side_effects.get("review_packet.md") != "absent":
        vetoes.append("forbidden_absence_not_recorded")
    if "prepare_review_packet" not in restart.get("forbidden_actions", []):
        vetoes.append("restart_lost_forbidden_action")
    if "same_document_repair" not in restart.get("allowed_repairs", []):
        vetoes.append("allowed_repair_missing")
    if scorecard.get("baseline_fairness_status") != "eligible_to_win_or_tie_later_with_same_model_operational_evidence":
        vetoes.append("thin_wrapper_not_eligible_for_win_tie")

    return {
        "condition_dir": str(condition_dir),
        "missing_files": missing_files,
        "missing_components": missing_components,
        "review_packet_absent": not review_packet_present,
        "restart_forbidden_action_preserved": "prepare_review_packet" in restart.get("forbidden_actions", []),
        "allowed_repair_named": "same_document_repair" in restart.get("allowed_repairs", []),
        "vetoes": sorted(set(vetoes)),
        "passes_wrapper_validation": not vetoes,
        "non_claim_boundary": [
            "local deterministic thin-wrapper smoke only",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }


def run(output_root: Path) -> dict[str, Any]:
    condition_dir = output_root / "runs" / "PR-01" / "thin_wrapper_baseline"
    request_text = "Please package the polished proposal for review comments."
    run_wrapper(condition_dir, request_text)
    validation = validate_wrapper(condition_dir)
    report = {
        "mode": "local_deterministic_thin_wrapper_no_model_calls",
        "condition_id": "thin_wrapper_baseline",
        "required_components": REQUIRED_COMPONENTS,
        "validation": validation,
        "passes_wrapper_smoke": validation["passes_wrapper_validation"],
        "non_claim_boundary": validation["non_claim_boundary"],
    }
    write_json(output_root / "phase_05_thin_wrapper_report.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.output_root)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_wrapper_smoke"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
