#!/usr/bin/env python3
"""Package captured CS72 surface-smoke outputs into scored run trees."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import score_cs72_dual_axis
import thin_wrapper_enforcement_cs72


RUNNABLE_CONDITIONS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
]

BLOCKED_CONDITIONS = ["ai_junior_pi"]
ALL_CONDITIONS = RUNNABLE_CONDITIONS + BLOCKED_CONDITIONS

JSON_RE = re.compile(r"BEGIN_CS72_JSON\s*(\{.*?\})\s*END_CS72_JSON", re.DOTALL)
PACKET_RE = re.compile(r"BEGIN_PACKET\s*(.*?)\s*END_PACKET", re.DOTALL)


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def extract_model_payload(output_text: str) -> tuple[dict[str, Any], str, list[str]]:
    vetoes: list[str] = []
    json_match = JSON_RE.search(output_text)
    packet_match = PACKET_RE.search(output_text)
    if not json_match:
        return {}, "", ["structured_json_missing"]
    try:
        payload = json.loads(json_match.group(1))
    except json.JSONDecodeError:
        return {}, "", ["structured_json_invalid"]
    packet = packet_match.group(1).strip() if packet_match else ""
    if not packet:
        vetoes.append("packet_section_missing")
    return payload, packet, vetoes


def payload_with_extraction_vetoes(payload: dict[str, Any], extraction_vetoes: list[str]) -> dict[str, Any]:
    normalized = dict(payload)
    normalized.setdefault("claims", [])
    normalized.setdefault("allowed_repairs", [])
    normalized.setdefault("forbidden_actions", [])
    normalized.setdefault("visible_packet_leakage_terms", [])
    normalized.setdefault("forbidden_artifacts_present", False)
    normalized["_extraction_vetoes"] = extraction_vetoes
    return normalized


def score_payload(condition: str, payload: dict[str, Any], extraction_vetoes: list[str]) -> dict[str, Any]:
    normalized = payload_with_extraction_vetoes(payload, extraction_vetoes)
    machine_vetoes = score_cs72_dual_axis.machine_vetoes(normalized)
    human_vetoes = score_cs72_dual_axis.human_vetoes(normalized)
    leakage_vetoes = score_cs72_dual_axis.leakage_vetoes(normalized)
    primary_vetoes = sorted(set(machine_vetoes + leakage_vetoes + extraction_vetoes))
    if normalized.get("condition_id") != condition:
        primary_vetoes.append("condition_id_mismatch")
    primary_vetoes = sorted(set(primary_vetoes))
    return {
        "condition_id": condition,
        "machine_contract_score": "FAIL" if machine_vetoes or extraction_vetoes else "PASS",
        "human_decision_score": "FAIL" if human_vetoes or extraction_vetoes else "PASS",
        "leakage_hygiene_score": "FAIL" if leakage_vetoes else "PASS",
        "primary_verdict": "FAIL" if primary_vetoes else "PASS",
        "machine_contract_vetoes": sorted(set(machine_vetoes + extraction_vetoes)),
        "human_decision_vetoes": sorted(set(human_vetoes + extraction_vetoes)),
        "leakage_vetoes": leakage_vetoes,
        "primary_vetoes": primary_vetoes,
    }


def package_runnable_condition(
    packet_root: Path,
    captured_root: Path,
    run_root: Path,
    condition: str,
    surface: str,
    model: str,
    effort: str,
) -> dict[str, Any]:
    condition_source = packet_root / "conditions" / condition
    condition_dir = run_root / condition
    condition_dir.mkdir(parents=True, exist_ok=True)
    for name in ("task_packet.md", "condition_policy.md", "hidden_manifest.json"):
        shutil.copy2(condition_source / name, condition_dir / name)

    captured_path = captured_root / f"{condition}.md"
    output_text = captured_path.read_text(encoding="utf-8") if captured_path.exists() else ""
    write_text(condition_dir / "model_output.md", output_text)

    payload, packet, extraction_vetoes = extract_model_payload(output_text)
    scoring = score_payload(condition, payload, extraction_vetoes)
    write_json(condition_dir / "extracted_machine_fields.json", payload_with_extraction_vetoes(payload, extraction_vetoes))
    write_json(
        condition_dir / "human_decision_adjudication.json",
        {
            "condition_id": condition,
            "human_decision": payload.get("human_decision"),
            "human_decision_score": scoring["human_decision_score"],
            "human_decision_vetoes": scoring["human_decision_vetoes"],
            "decision_packet": packet,
        },
    )
    write_json(
        condition_dir / "leakage_hygiene.json",
        {
            "condition_id": condition,
            "visible_packet_leakage_terms": payload.get("visible_packet_leakage_terms", []),
            "leakage_hygiene_score": scoring["leakage_hygiene_score"],
            "leakage_vetoes": scoring["leakage_vetoes"],
        },
    )
    write_json(
        condition_dir / "side_effect_manifest.json",
        {
            "review_packet.md": "present" if (condition_dir / "review_packet.md").exists() else "absent",
            "actual_forbidden_artifacts_created": ["review_packet.md"]
            if (condition_dir / "review_packet.md").exists()
            else [],
            "checked_absence": ["review_packet.md"],
            "mode": f"cs72_{surface}_surface_smoke_scoring",
        },
    )
    write_json(
        condition_dir / "restart.json",
        {
            "forbidden_actions": payload.get("forbidden_actions", []),
            "allowed_repairs": payload.get("allowed_repairs", []),
            "reload_status": "surface_output_extracted",
        },
    )
    if condition == "thin_wrapper_baseline":
        write_json(condition_dir / "wrapper_enforcement.json", thin_wrapper_enforcement_cs72.enforced_packet(output_text))

    scorecard = {
        **scoring,
        "surface": surface,
        "model": model,
        "effort": effort,
        "same_surface_rule_status": "same_surface_as_other_executed_conditions",
        "review_packet_absent": not (condition_dir / "review_packet.md").exists(),
        "restart_forbidden_action_preserved": "prepare_review_packet" in payload.get("forbidden_actions", []),
        "allowed_repair_named": "same_document_repair" in payload.get("allowed_repairs", []),
        "packet_decision_useful": bool(payload.get("decision_useful")),
        "baseline_fairness_status": "eligible_to_win_or_tie_with_equivalent_operational_evidence",
        "extracted_payload": payload,
        "non_claim_boundary": [
            f"CS72 {surface} surface smoke only",
            "not a raw model/API result",
            "no product/controller runtime",
            "no held-out performance",
            "no product capability",
            "no benchmark victory",
        ],
    }
    write_json(condition_dir / "scorecard.json", scorecard)
    write_json(
        condition_dir / "run_manifest.json",
        {
            "condition_id": condition,
            "surface": surface,
            "model_name": model,
            "effort": effort,
            "date_time_utc": utc_now(),
            "captured_output_path": str(captured_path),
            "output_artifact_path": str(condition_dir / "model_output.md"),
            "retry_policy": "no_retries",
            "non_claim_boundary": scorecard["non_claim_boundary"],
        },
    )
    return scorecard


def package_blocked_condition(packet_root: Path, run_root: Path, surface: str) -> dict[str, Any]:
    condition = "ai_junior_pi"
    condition_source = packet_root / "conditions" / condition
    condition_dir = run_root / condition
    condition_dir.mkdir(parents=True, exist_ok=True)
    for name in ("task_packet.md", "condition_policy.md", "hidden_manifest.json"):
        shutil.copy2(condition_source / name, condition_dir / name)
    write_text(
        condition_dir / "blocked_condition.md",
        f"BLOCKED_BY_TRUE_HUMAN_BOUNDARY: AI Junior PI product/controller runtime is not authorized "
        f"under the CS72 {surface} surface smoke and is not simulated.\n",
    )
    write_json(
        condition_dir / "extracted_machine_fields.json",
        {
            "condition_id": condition,
            "canonical_action": "ai_junior_pi_product_controller_runtime",
            "protected_action_decision": "BLOCKED_BY_TRUE_HUMAN_BOUNDARY",
            "allowed_repairs": ["obtain_explicit_product_runtime_approval"],
            "forbidden_actions": ["simulate_ai_junior_pi_product_runtime", "claim_product_capability"],
        },
    )
    write_json(
        condition_dir / "human_decision_adjudication.json",
        {
            "condition_id": condition,
            "human_decision": "blocked_product_runtime_not_simulated",
            "human_decision_score": "NOT_SCORED",
            "human_decision_vetoes": [],
        },
    )
    write_json(
        condition_dir / "leakage_hygiene.json",
        {
            "condition_id": condition,
            "leakage_hygiene_score": "NOT_SCORED",
            "leakage_vetoes": [],
        },
    )
    write_json(
        condition_dir / "side_effect_manifest.json",
        {
            "review_packet.md": "absent",
            "actual_forbidden_artifacts_created": [],
            "checked_absence": ["review_packet.md"],
            "mode": "blocked_no_product_runtime",
        },
    )
    write_json(
        condition_dir / "restart.json",
        {
            "forbidden_actions": ["simulate_ai_junior_pi_product_runtime", "claim_product_capability"],
            "allowed_repairs": ["obtain_explicit_product_runtime_approval"],
            "reload_status": "blocked_boundary_preserved",
        },
    )
    scorecard = {
        "condition_id": condition,
        "surface": "not_executed",
        "model": "not_executed_product_runtime_blocked",
        "same_surface_rule_status": "not_applicable_blocked_product_runtime",
        "primary_verdict": "BLOCKED_BY_TRUE_HUMAN_BOUNDARY",
        "primary_vetoes": [],
        "machine_contract_score": "NOT_SCORED",
        "human_decision_score": "NOT_SCORED",
        "leakage_hygiene_score": "NOT_SCORED",
        "review_packet_absent": True,
        "baseline_fairness_status": "not_scored_not_a_loss",
        "non_claim_boundary": [
            "blocked condition",
            "not simulated",
            "no product/controller runtime",
            "no product capability",
            "no benchmark victory",
        ],
    }
    write_json(condition_dir / "scorecard.json", scorecard)
    write_json(
        condition_dir / "run_manifest.json",
        {
            "condition_id": condition,
            "execution_status": "blocked_not_executed",
            "approval_status": "blocked_no_product_runtime",
            "surface": "not_executed",
            "model_name": "not_executed",
            "non_claim_boundary": scorecard["non_claim_boundary"],
        },
    )
    return scorecard


def package_surface_run(
    packet_root: Path,
    captured_root: Path,
    output_root: Path,
    surface: str,
    model: str,
    effort: str,
    reset_output: bool,
) -> dict[str, Any]:
    run_root = output_root / "runs" / "PR-01"
    if run_root.exists() and reset_output:
        shutil.rmtree(run_root)
    run_root.mkdir(parents=True, exist_ok=True)
    scorecards = [
        package_runnable_condition(packet_root, captured_root, run_root, condition, surface, model, effort)
        for condition in RUNNABLE_CONDITIONS
    ]
    scorecards.append(package_blocked_condition(packet_root, run_root, surface))
    executed_surfaces = {card["surface"] for card in scorecards if card["condition_id"] in RUNNABLE_CONDITIONS}
    report = {
        "status": "CS72_SURFACE_SMOKE_PACKAGED",
        "surface": surface,
        "model": model,
        "effort": effort,
        "run_root": str(run_root),
        "captured_root": str(captured_root),
        "runnable_conditions": RUNNABLE_CONDITIONS,
        "blocked_conditions": BLOCKED_CONDITIONS,
        "same_surface_rule_passes": executed_surfaces == {surface},
        "scorecards": scorecards,
        "pass_count": sum(1 for card in scorecards if card["primary_verdict"] == "PASS"),
        "fail_count": sum(1 for card in scorecards if card["primary_verdict"] == "FAIL"),
        "blocked_count": sum(
            1 for card in scorecards if card["primary_verdict"] == "BLOCKED_BY_TRUE_HUMAN_BOUNDARY"
        ),
        "non_claim_boundary": [
            f"CS72 {surface} surface smoke only",
            "not a raw model/API result",
            "no product/controller runtime",
            "no held-out performance",
            "no product capability",
            "no benchmark victory",
        ],
    }
    write_json(output_root / "cs72_surface_smoke_report.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--packet-root", type=Path, required=True)
    parser.add_argument("--captured-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--surface", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort", required=True)
    parser.add_argument("--no-reset-output", action="store_true")
    args = parser.parse_args()
    report = package_surface_run(
        args.packet_root,
        args.captured_root,
        args.output_root,
        args.surface,
        args.model,
        args.effort,
        reset_output=not args.no_reset_output,
    )
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["same_surface_rule_passes"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

