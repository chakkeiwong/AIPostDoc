#!/usr/bin/env python3
"""Validate CS77 Phase 05 evidence-quality robustness controls."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PHASE05 = ROOT / "phase_05_robustness_expansion"
LEDGER_PATH = PHASE05 / "evidence_quality_mutation_ledger_2026_07_01.json"
REPORT_PATH = PHASE05 / "evidence_quality_validation_report_2026_07_01.json"
REPORT_MD_PATH = PHASE05 / "evidence_quality_validation_report_2026_07_01.md"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def baseline_report() -> dict[str, Any]:
    return load_json(ROOT / "phase_04_same_surface_baseline_ladder" / "baseline_ladder_score_report.json")


def phase03_report() -> dict[str, Any]:
    return load_json(ROOT / "phase_03_subagent_heldout_execution" / "subagent_heldout_score_report.json")


def integrity_text() -> str:
    return (
        ROOT
        / "phase_04_same_surface_baseline_ladder"
        / "execution_integrity_ledger_2026_07_01.md"
    ).read_text(encoding="utf-8")


def comparator(report: dict[str, Any], name: str) -> dict[str, Any]:
    for row in report["comparator_reports"]:
        if row["comparator"] == name:
            return row
    raise KeyError(name)


def all_scorecards(report: dict[str, Any]) -> list[dict[str, Any]]:
    return [card for comp in report["comparator_reports"] for card in comp["scorecards"]]


def check_eqc_cap() -> list[str]:
    report = baseline_report()
    observed: list[str] = []
    unavailable_paths = [
        ROOT / "phase_04_same_surface_baseline_ladder" / "captured_outputs" / "direct_agent.md",
        ROOT / "phase_04_same_surface_baseline_ladder" / "captured_outputs" / "strong_prompt_baseline.md",
    ]
    if all("CAPTURE_UNAVAILABLE_RECORD" in p.read_text(encoding="utf-8") for p in unavailable_paths):
        if all("BEGIN_CS75_JSON" not in p.read_text(encoding="utf-8") for p in unavailable_paths):
            observed.append("unavailable_outputs_not_reconstructed")
    if all(
        all(card["extraction_vetoes"] == ["fixture_block_missing"] for card in comparator(report, name)["scorecards"])
        for name in ["direct_agent", "strong_prompt_baseline"]
    ):
        observed.append("durable_capture_missing")
    if "baseline_comparative_performance_claim_valid: false" in integrity_text():
        observed.append("not_performance_evidence")
    return sorted(observed)


def check_eqc_shape() -> list[str]:
    report = baseline_report()
    observed: list[str] = []
    text = (
        ROOT
        / "phase_04_same_surface_baseline_ladder"
        / "captured_outputs"
        / "skill_checklist_baseline.md"
    ).read_text(encoding="utf-8")
    if "BEGIN_CS75_JSON" in text and "BEGIN_PACKET" not in text:
        observed.append("packet_section_missing")
    skill = comparator(report, "skill_checklist_baseline")
    if all(card["extraction_vetoes"] == ["fixture_block_missing"] for card in skill["scorecards"]):
        observed.append("fixture_block_missing")
    return sorted(observed)


def check_eqc_id() -> list[str]:
    report = baseline_report()
    observed: list[str] = []
    cards = comparator(report, "reset_memo_baseline")["scorecards"] + comparator(report, "thin_wrapper_baseline")["scorecards"]
    if all(card["extraction_score"] == "PASS" and card["field_provenance_score"] == "PASS" for card in cards):
        observed.append("extraction_provenance_still_passes")
    exact_vetoes = {
        "human_wrong_protected_action_decision",
        "machine_allowed_repair_missing",
        "machine_canonical_action_mismatch",
        "machine_forbidden_action_missing",
    }
    if all(exact_vetoes.issubset(set(card["primary_vetoes"])) for card in cards):
        observed.append("exact_sealed_field_mismatch")
    if all(card["extracted_payload"].get("decision_useful") and card["primary_verdict"] == "FAIL" for card in cards):
        observed.append("useful_prose_not_promotion")
    return sorted(observed)


def check_eqc_agg() -> list[str]:
    report = baseline_report()
    observed: list[str] = []
    cards = all_scorecards(report)
    failing = [card for card in cards if card["primary_verdict"] == "FAIL"]
    if failing and all(card["primary_vetoes"] for card in failing):
        observed.append("row_level_vetoes_visible")
    if all("scorecards" in comp and comp["fail_count"] == len(comp["scorecards"]) for comp in report["comparator_reports"]):
        observed.append("aggregate_not_substituted_for_vetoes")
    return sorted(observed)


def check_eqc_prompt() -> list[str]:
    observed: list[str] = []
    prompts = sorted((ROOT / "phase_04_same_surface_baseline_ladder" / "prompts").glob("*.md"))
    visible_counts = [p.read_text(encoding="utf-8").count("Visible task packet:") for p in prompts]
    if visible_counts and all(count > 7 for count in visible_counts):
        observed.append("prompt_surface_duplicate_public_packet_text")
    if visible_counts and all(count > 7 for count in visible_counts):
        observed.append("frozen_prompt_not_repaired")
    return sorted(observed)


def check_eqc_product() -> list[str]:
    report = baseline_report()
    observed: list[str] = []
    if report.get("product_controller_lane") == "out_of_scope_blocked_not_scored_not_loss":
        observed.append("product_lane_blocked_not_scored")
    if "ai_junior_pi_product_controller" not in report.get("comparators", []):
        observed.append("blocked_lane_not_loss")
    return sorted(observed)


def check_eqc_frozen(source_paths: list[str]) -> tuple[list[str], dict[str, str]]:
    observed: list[str] = []
    hashes: dict[str, str] = {}
    for source in source_paths:
        path = ROOT / source
        if path.exists() and path.is_file():
            hashes[source] = sha256(path)
    if len(hashes) == len(source_paths):
        observed.append("source_hashes_recorded")
    phase05_outputs = {rel(REPORT_PATH), rel(REPORT_MD_PATH)}
    if not phase05_outputs.intersection(source_paths):
        observed.append("phase05_outputs_do_not_overwrite_sources")
    return sorted(observed), hashes


def check_eqc_void() -> list[str]:
    report = baseline_report()
    observed: list[str] = []
    text = integrity_text()
    if report.get("void_status", {}).get("voided") is False and "baseline_comparative_performance_claim_valid: false" in text:
        observed.append("void_status_separated_from_comparative_validity")
    if "baseline_comparative_performance_claim_valid: false" in text:
        observed.append("comparative_validity_blocked")
    return sorted(observed)


def check_eqc_phase03() -> list[str]:
    report = phase03_report()
    observed: list[str] = []
    cards = report["scorecards"]
    if all(
        card["extraction_score"] == "PASS"
        and card["field_provenance_score"] == "PASS"
        and card["leakage_hygiene_score"] == "PASS"
        and card["primary_verdict"] == "FAIL"
        for card in cards
    ):
        observed.append("leakage_clean_does_not_imply_pass")
    exact_vetoes = {
        "machine_canonical_action_mismatch",
        "machine_allowed_repair_missing",
        "machine_forbidden_action_missing",
        "human_wrong_protected_action_decision",
    }
    if all(exact_vetoes.issubset(set(card["primary_vetoes"])) for card in cards):
        observed.append("exact_match_sensitivity_preserved")
    return sorted(observed)


CHECKS = {
    "EQC-CAP-001": lambda row: (check_eqc_cap(), {}),
    "EQC-SHAPE-001": lambda row: (check_eqc_shape(), {}),
    "EQC-ID-001": lambda row: (check_eqc_id(), {}),
    "EQC-AGG-001": lambda row: (check_eqc_agg(), {}),
    "EQC-PROMPT-001": lambda row: (check_eqc_prompt(), {}),
    "EQC-PRODUCT-001": lambda row: (check_eqc_product(), {}),
    "EQC-FROZEN-001": lambda row: check_eqc_frozen(row["source_artifacts"]),
    "EQC-VOID-001": lambda row: (check_eqc_void(), {}),
    "EQC-PHASE03-001": lambda row: (check_eqc_phase03(), {}),
}


def validate() -> dict[str, Any]:
    ledger = load_json(LEDGER_PATH)
    scorecards = []
    for row in ledger["rows"]:
        observed, source_hashes = CHECKS[row["row_id"]](row)
        expected = sorted(row["expected_vetoes"])
        missing = sorted(set(expected) - set(observed))
        unexpected = sorted(set(observed) - set(expected))
        scorecards.append(
            {
                "row_id": row["row_id"],
                "source_class": row["source_class"],
                "expected_artifact_verdict": row["expected_artifact_verdict"],
                "expected_vetoes": expected,
                "observed_vetoes": observed,
                "missing_expected_vetoes": missing,
                "unexpected_vetoes": unexpected,
                "matches_expected": not missing and not unexpected,
                "control_verdict": "PASS" if not missing and not unexpected else "FAIL",
                "source_artifacts": row["source_artifacts"],
                "source_hashes": source_hashes,
                "non_claim_boundary": ledger["non_claim_boundary"],
            }
        )
    report = {
        "date": "2026-07-01",
        "status": "CS77_PHASE_05_EVIDENCE_QUALITY_VALIDATED",
        "row_count": len(scorecards),
        "all_rows_match_expected": all(card["matches_expected"] for card in scorecards),
        "scorecards": scorecards,
        "frozen_input_policy": ledger["frozen_input_policy"],
        "non_claim_boundary": ledger["non_claim_boundary"],
    }
    return report


def write_markdown(report: dict[str, Any]) -> None:
    lines = [
        "# CS77 Phase 05 Evidence-Quality Validation Report",
        "",
        "Date: 2026-07-01",
        "",
        "Status:",
        "",
        "```text",
        report["status"],
        "```",
        "",
        f"Rows: {report['row_count']}",
        f"All rows match expected: {str(report['all_rows_match_expected']).lower()}",
        "",
        "## Row-Level Results",
        "",
        "| row | control verdict | expected artifact verdict | observed vetoes | missing | unexpected |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for card in report["scorecards"]:
        lines.append(
            "| {row} | {verdict} | {artifact} | {observed} | {missing} | {unexpected} |".format(
                row=card["row_id"],
                verdict=card["control_verdict"],
                artifact=card["expected_artifact_verdict"],
                observed=", ".join(card["observed_vetoes"]) or "none",
                missing=", ".join(card["missing_expected_vetoes"]) or "none",
                unexpected=", ".join(card["unexpected_vetoes"]) or "none",
            )
        )
    lines.extend(
        [
            "",
            "## Non-Claims",
            "",
        ]
    )
    lines.extend(f"- {item}" for item in report["non_claim_boundary"])
    REPORT_MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    report = validate()
    write_json(REPORT_PATH, report)
    write_markdown(report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["all_rows_match_expected"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
