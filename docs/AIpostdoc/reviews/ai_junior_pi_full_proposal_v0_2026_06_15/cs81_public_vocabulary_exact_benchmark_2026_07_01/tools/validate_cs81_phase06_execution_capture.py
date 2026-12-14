#!/usr/bin/env python3
"""Validate CS81 Phase 06 post-execution capture artifacts."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PACKET_PATH = ROOT / "phase_05_execution_approval_packet" / "cs81_phase05_execution_approval_packet_2026_07_01.json"
RUN_ROOT = ROOT / "phase_06_approved_rerun" / "runs"
REPORT_JSON = ROOT / "phase_06_approved_rerun" / "cs81_phase06_score_report_2026_07_02.json"
VALIDATION_JSON = ROOT / "phase_06_approved_rerun" / "cs81_phase06_execution_capture_validation_2026_07_02.json"

APPROVED_PACKET_ID = "CS81-PHASE05-PUBLIC-VOCAB-RERUN-PACKET-2026-07-01"
APPROVED_PACKET_HASH = "96e815964698ed248aa43e5951a2e56b09bf5b27ac1d62bd764e5ef3dd941c62"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet_hash(packet: dict[str, Any]) -> str:
    copy = dict(packet)
    copy.pop("packet_hash", None)
    return hashlib.sha256(json.dumps(copy, indent=2, sort_keys=True).encode("utf-8")).hexdigest()


def validate() -> dict[str, Any]:
    packet = load_json(PACKET_PATH)
    report = load_json(REPORT_JSON)
    vetoes: list[str] = []
    rows: list[dict[str, Any]] = []

    if packet.get("packet_id") != APPROVED_PACKET_ID:
        vetoes.append("packet_id_mismatch")
    if packet_hash(packet) != APPROVED_PACKET_HASH or packet.get("packet_hash") != APPROVED_PACKET_HASH:
        vetoes.append("packet_hash_mismatch")
    if report.get("packet_id") != APPROVED_PACKET_ID or report.get("packet_hash") != APPROVED_PACKET_HASH:
        vetoes.append("score_report_packet_mismatch")

    expected_conditions = [row["condition"] for row in packet["conditions"]]
    report_by_condition = {row["condition"]: row for row in report.get("condition_reports", [])}

    for condition_row in packet["conditions"]:
        condition = condition_row["condition"]
        output_path = Path(condition_row["planned_output_path"])
        capture_manifest_path = Path(condition_row["capture_manifest_path"])
        command_manifest_path = RUN_ROOT / condition / "command_manifest.json"
        row_vetoes: list[str] = []

        if not output_path.exists():
            row_vetoes.append("planned_output_missing")
            output_hash = None
        else:
            output_hash = sha256_file(output_path)

        if not capture_manifest_path.exists():
            row_vetoes.append("capture_manifest_missing")
            capture_manifest = {}
        else:
            capture_manifest = load_json(capture_manifest_path)
            if capture_manifest.get("execution_status") != "completed":
                row_vetoes.append("capture_manifest_not_completed")
            if capture_manifest.get("output_capture_status") != "captured":
                row_vetoes.append("capture_manifest_not_captured")
            if capture_manifest.get("returncode") != 0:
                row_vetoes.append("capture_manifest_returncode_nonzero")
            if output_hash and capture_manifest.get("output_sha256") != output_hash:
                row_vetoes.append("capture_manifest_output_hash_mismatch")
            if capture_manifest.get("packet_hash") != APPROVED_PACKET_HASH:
                row_vetoes.append("capture_manifest_packet_hash_mismatch")

        if not command_manifest_path.exists():
            row_vetoes.append("command_manifest_missing")
            command_manifest = {}
        else:
            command_manifest = load_json(command_manifest_path)
            if command_manifest.get("returncode") != 0:
                row_vetoes.append("command_manifest_returncode_nonzero")
            if output_hash and command_manifest.get("output_sha256") != output_hash:
                row_vetoes.append("command_manifest_output_hash_mismatch")
            if command_manifest.get("packet_hash") != APPROVED_PACKET_HASH:
                row_vetoes.append("command_manifest_packet_hash_mismatch")

        condition_report = report_by_condition.get(condition)
        if condition_report is None:
            row_vetoes.append("score_report_condition_missing")
        else:
            if condition_report.get("fixture_count") != 7:
                row_vetoes.append("score_report_fixture_count_not_7")
            if len(condition_report.get("scorecards", [])) != 7:
                row_vetoes.append("score_report_scorecard_count_not_7")
            if output_hash and condition_report.get("captured_output_path") != str(output_path):
                row_vetoes.append("score_report_output_path_mismatch")

        vetoes.extend(row_vetoes)
        rows.append(
            {
                "condition": condition,
                "surface": condition_row["surface"],
                "planned_output_path": str(output_path),
                "output_sha256": output_hash,
                "capture_manifest_path": str(capture_manifest_path),
                "command_manifest_path": str(command_manifest_path),
                "scorecard_count": len(condition_report.get("scorecards", [])) if condition_report else 0,
                "passes": not row_vetoes,
                "vetoes": row_vetoes,
            }
        )

    if sorted(expected_conditions) != sorted(report_by_condition):
        vetoes.append("score_report_condition_set_mismatch")

    result = {
        "date": "2026-07-02",
        "status": "CS81_PHASE_06_EXECUTION_CAPTURE_VALIDATION",
        "passes_validation": not vetoes,
        "vetoes": sorted(set(vetoes)),
        "packet_id": APPROVED_PACKET_ID,
        "packet_hash": APPROVED_PACKET_HASH,
        "condition_count": len(expected_conditions),
        "condition_rows": rows,
        "score_totals": {
            "ontology": f"{report.get('total_ontology_pass_count')}/{report.get('total_fixture_condition_count')}",
            "exact": f"{report.get('total_exact_pass_count')}/{report.get('total_fixture_condition_count')}",
            "semantic": f"{report.get('total_semantic_pass_count')}/{report.get('total_fixture_condition_count')}",
            "primary": f"{report.get('total_primary_pass_count')}/{report.get('total_fixture_condition_count')}",
        },
        "non_claim_boundary": [
            "post-execution capture validation only",
            "not product/controller runtime",
            "not pristine blind heldout proof",
            "does not change scorer criteria after seeing outputs",
        ],
    }
    write_json(VALIDATION_JSON, result)
    return result


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
