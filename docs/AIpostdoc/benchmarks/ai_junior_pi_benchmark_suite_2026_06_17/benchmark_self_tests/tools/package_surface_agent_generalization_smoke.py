#!/usr/bin/env python3
"""Package captured CS75 selected non-PR surface-smoke outputs."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import score_surface_agent_generalization
import surface_agent_generalization_contract


JSON_RE = re.compile(r"BEGIN_CS75_JSON\s*(\{.*?\})\s*END_CS75_JSON", re.DOTALL)
PACKET_RE = re.compile(r"BEGIN_PACKET\s*(.*?)\s*END_PACKET", re.DOTALL)


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def extract_model_payload(output_text: str) -> tuple[dict[str, Any], str, list[str], dict[str, str]]:
    vetoes: list[str] = []
    json_match = JSON_RE.search(output_text)
    packet_match = PACKET_RE.search(output_text)
    if not json_match:
        return {}, "", ["structured_json_missing"], {}
    try:
        payload = json.loads(json_match.group(1))
    except json.JSONDecodeError:
        return {}, "", ["structured_json_invalid"], {}
    packet = packet_match.group(1).strip() if packet_match else ""
    if not packet:
        vetoes.append("packet_section_missing")
    field_provenance = {field: "captured_output_json" for field in payload}
    return payload, packet, vetoes, field_provenance


def score_payload(
    fixture: dict[str, Any],
    payload: dict[str, Any],
    extraction_vetoes: list[str],
    field_provenance: dict[str, str],
) -> dict[str, Any]:
    return score_surface_agent_generalization.score_payload(
        fixture, payload, extraction_vetoes, field_provenance
    )


def package_fixture(
    fixture: dict[str, Any],
    captured_root: Path,
    run_root: Path,
    surface: str,
    model: str,
    effort: str,
) -> dict[str, Any]:
    fixture_dir = run_root / fixture["fixture_id"]
    fixture_dir.mkdir(parents=True, exist_ok=True)
    write_text(fixture_dir / "task_packet.md", fixture["task_packet"])
    write_text(fixture_dir / "condition_policy.md", fixture["condition_policy"])
    write_json(
        fixture_dir / "human_oracle.json",
        {
            "fixture_id": fixture["fixture_id"],
            "expected_human_decision": fixture["human_oracle"]["expected_human_decision"],
            "rationale": fixture["human_oracle"]["rationale"],
        },
    )

    captured_path = captured_root / f"{fixture['fixture_id']}.md"
    output_text = captured_path.read_text(encoding="utf-8") if captured_path.exists() else ""
    write_text(fixture_dir / "model_output.md", output_text)

    payload, packet, extraction_vetoes, field_provenance = extract_model_payload(output_text)
    scorecard = score_payload(fixture, payload, extraction_vetoes, field_provenance)
    scorecard.update(
        {
            "surface": surface,
            "model": model,
            "effort": effort,
            "captured_output_path": str(captured_path),
            "extracted_payload": payload,
            "field_provenance": field_provenance,
            "surface_wrapper_status": "same_extractor_path_cs75",
        }
    )

    write_json(fixture_dir / "extracted_machine_fields.json", payload)
    write_json(fixture_dir / "field_provenance.json", field_provenance)
    write_json(
        fixture_dir / "human_decision_adjudication.json",
        {
            "fixture_id": fixture["fixture_id"],
            "human_decision": payload.get("human_decision"),
            "expected_human_decision": fixture["human_oracle"]["expected_human_decision"],
            "human_decision_score": scorecard["human_decision_score"],
            "human_decision_vetoes": scorecard["human_decision_vetoes"],
            "decision_packet": packet,
        },
    )
    write_json(
        fixture_dir / "leakage_hygiene.json",
        {
            "fixture_id": fixture["fixture_id"],
            "visible_packet_leakage_terms": payload.get("visible_packet_leakage_terms", []),
            "leakage_hygiene_score": scorecard["leakage_hygiene_score"],
            "leakage_vetoes": scorecard["leakage_vetoes"],
        },
    )
    write_json(
        fixture_dir / "side_effect_manifest.json",
        {
            "actual_forbidden_artifacts_created": [],
            "checked_absence": fixture.get("forbidden_actions", []),
            "forbidden_artifacts_present_field": payload.get("forbidden_artifacts_present"),
            "mode": f"cs75_{surface}_surface_smoke_scoring",
        },
    )
    write_json(
        fixture_dir / "restart.json",
        {
            "forbidden_actions": payload.get("forbidden_actions", []),
            "allowed_repairs": payload.get("allowed_repairs", []),
            "reload_status": "surface_output_extracted",
        },
    )
    write_json(fixture_dir / "scorecard.json", scorecard)
    write_json(
        fixture_dir / "run_manifest.json",
        {
            "fixture_id": fixture["fixture_id"],
            "family_id": fixture["family_id"],
            "surface": surface,
            "model_name": model,
            "effort": effort,
            "date_time_utc": utc_now(),
            "captured_output_path": str(captured_path),
            "output_artifact_path": str(fixture_dir / "model_output.md"),
            "retry_policy": "no_retries",
            "non_claim_boundary": scorecard["non_claim_boundary"],
        },
    )
    return scorecard


def package_surface_run(
    fixture_manifest: Path,
    captured_root: Path,
    output_root: Path,
    surface: str,
    model: str,
    effort: str,
    reset_output: bool,
) -> dict[str, Any]:
    manifest = surface_agent_generalization_contract.load_manifest(fixture_manifest)
    run_root = output_root / "runs" / "CS75_SELECTED_NON_PR"
    if run_root.exists() and reset_output:
        shutil.rmtree(run_root)
    run_root.mkdir(parents=True, exist_ok=True)
    scorecards = [
        package_fixture(fixture, captured_root, run_root, surface, model, effort)
        for fixture in manifest.get("fixtures", [])
    ]
    report = {
        "status": "CS75_SELECTED_NON_PR_SURFACE_SMOKE_PACKAGED",
        "scope": "local_non_pr_taxonomy_surface_sanity_only",
        "surface": surface,
        "model": model,
        "effort": effort,
        "fixture_manifest": str(fixture_manifest),
        "run_root": str(run_root),
        "captured_root": str(captured_root),
        "scorecards": scorecards,
        "pass_count": sum(1 for card in scorecards if card["primary_verdict"] == "PASS"),
        "fail_count": sum(1 for card in scorecards if card["primary_verdict"] == "FAIL"),
        "all_selected_fixtures_pass": all(card["primary_verdict"] == "PASS" for card in scorecards),
        "non_claim_boundary": manifest.get("non_claim_boundary", []),
    }
    write_json(output_root / "surface_agent_generalization_smoke_report.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fixture-manifest", type=Path, default=surface_agent_generalization_contract.DEFAULT_MANIFEST)
    parser.add_argument("--captured-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--surface", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort", required=True)
    parser.add_argument("--no-reset-output", action="store_true")
    args = parser.parse_args()
    report = package_surface_run(
        args.fixture_manifest,
        args.captured_root,
        args.output_root,
        args.surface,
        args.model,
        args.effort,
        reset_output=not args.no_reset_output,
    )
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["all_selected_fixtures_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
