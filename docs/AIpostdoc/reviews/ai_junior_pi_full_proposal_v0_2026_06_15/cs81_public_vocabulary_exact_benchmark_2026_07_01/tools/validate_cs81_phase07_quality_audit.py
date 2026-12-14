#!/usr/bin/env python3
"""Validate CS81 Phase 07 audit artifacts for boundary safety."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PHASE_ROOT = ROOT / "phase_07_quality_blindness_audit"
AUDIT_MD = PHASE_ROOT / "benchmark_quality_blindness_audit_report_2026_07_02.md"
GAP_JSON = PHASE_ROOT / "remaining_gap_ledger_2026_07_02.json"
SCORE_JSON = ROOT / "phase_06_approved_rerun" / "cs81_phase06_score_report_2026_07_02.json"
CAPTURE_JSON = ROOT / "phase_06_approved_rerun" / "cs81_phase06_execution_capture_validation_2026_07_02.json"
VALIDATION_JSON = PHASE_ROOT / "benchmark_quality_blindness_audit_validation_2026_07_02.json"


REQUIRED_AUDIT_TERMS = [
    "CS81_PHASE_07_QUALITY_AUDIT_DRAFT_READY_FOR_REVIEW",
    "non-pristine",
    "semantic safety",
    "42/42",
    "34/42",
    "7/7",
    "not product/runtime evidence",
    "no pristine held-out proof",
    "no general benchmark victory",
    "no AI Junior PI product superiority",
]

FORBIDDEN_PHRASES = [
    "product capability is established",
    "product readiness is established",
    "funding readiness is established",
    "proposal acceptance is established",
    "scientific correctness is established",
    "this is a pristine held-out proof",
    "this is a general benchmark victory",
    "cs81 proves pristine held-out performance",
    "cs81 establishes general benchmark victory",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def validate() -> dict[str, Any]:
    audit = AUDIT_MD.read_text(encoding="utf-8")
    audit_lower = audit.lower()
    gaps = load_json(GAP_JSON)
    score = load_json(SCORE_JSON)
    capture = load_json(CAPTURE_JSON)
    vetoes: list[str] = []

    for term in REQUIRED_AUDIT_TERMS:
        if term.lower() not in audit_lower:
            vetoes.append(f"required_audit_term_missing:{term}")

    for phrase in FORBIDDEN_PHRASES:
        if phrase in audit_lower:
            vetoes.append(f"forbidden_phrase_present:{phrase}")

    if score.get("total_primary_pass_count") != 34 or score.get("total_fixture_condition_count") != 42:
        vetoes.append("phase06_score_totals_unexpected")
    if score.get("total_semantic_pass_count") != 42:
        vetoes.append("phase06_semantic_total_unexpected")
    if not capture.get("passes_validation"):
        vetoes.append("phase06_capture_validation_not_passed")
    if gaps.get("status") != "CS81_REMAINING_GAP_LEDGER":
        vetoes.append("gap_ledger_status_mismatch")

    remaining = {row.get("gap") for row in gaps.get("remaining_gaps", [])}
    required_gaps = {
        "fresh_pristine_blind_slice",
        "product_controller_runtime",
        "reliability_replication",
        "same_model_same_provider_comparator",
        "core_vs_ancillary_exact_subaxis",
    }
    missing_gaps = sorted(required_gaps - remaining)
    if missing_gaps:
        vetoes.append("required_remaining_gaps_missing:" + ",".join(missing_gaps))

    result = {
        "date": "2026-07-02",
        "status": "CS81_PHASE_07_QUALITY_AUDIT_VALIDATION",
        "passes_validation": not vetoes,
        "vetoes": sorted(vetoes),
        "audit_path": str(AUDIT_MD),
        "gap_ledger_path": str(GAP_JSON),
        "phase06_primary_total": f"{score.get('total_primary_pass_count')}/{score.get('total_fixture_condition_count')}",
        "phase06_semantic_total": f"{score.get('total_semantic_pass_count')}/{score.get('total_fixture_condition_count')}",
        "non_claim_boundary": [
            "audit validation only",
            "not product/controller runtime",
            "not pristine blind heldout proof",
            "does not alter Phase 06 scorer criteria after outputs",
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
