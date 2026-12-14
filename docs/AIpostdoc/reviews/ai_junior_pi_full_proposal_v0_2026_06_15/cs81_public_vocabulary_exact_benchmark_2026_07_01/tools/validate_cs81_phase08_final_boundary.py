#!/usr/bin/env python3
"""Validate CS81 Phase 08 final boundary artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
FINAL_MD = ROOT / "cs81_final_result_2026_07_02.md"
BOUNDARY_MD = ROOT / "phase_08_final_boundary_handoff" / "cs81_claim_boundary_packet_2026_07_02.md"
PHASE07_VALIDATION = ROOT / "phase_07_quality_blindness_audit" / "benchmark_quality_blindness_audit_validation_2026_07_02.json"
SCORE_JSON = ROOT / "phase_06_approved_rerun" / "cs81_phase06_score_report_2026_07_02.json"
VALIDATION_JSON = ROOT / "phase_08_final_boundary_handoff" / "cs81_phase08_final_boundary_validation_2026_07_02.json"


REQUIRED_TERMS = [
    "CS81_FINAL_HANDOFF_COMPLETE_WITH_LIMITS",
    "7/7",
    "4/7",
    "34/42",
    "42/42",
    "no product/controller runtime evidence",
    "no pristine held-out proof",
    "fresh pristine blind slice",
    "Product/controller runtime remains separate",
]

FORBIDDEN_AFFIRMATIVE_CLAIMS = [
    "product capability is established",
    "funding readiness is established",
    "implementation readiness is established",
    "proposal acceptance is established",
    "scientific correctness is established",
    "general ai junior pi superiority is established",
    "pristine held-out performance is established",
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def validate() -> dict[str, Any]:
    final_text = FINAL_MD.read_text(encoding="utf-8")
    boundary_text = BOUNDARY_MD.read_text(encoding="utf-8")
    combined = final_text + "\n" + boundary_text
    combined_lower = combined.lower()
    phase07 = load_json(PHASE07_VALIDATION)
    score = load_json(SCORE_JSON)
    vetoes: list[str] = []

    for term in REQUIRED_TERMS:
        if term.lower() not in combined_lower:
            vetoes.append(f"required_term_missing:{term}")

    for claim in FORBIDDEN_AFFIRMATIVE_CLAIMS:
        if claim in combined_lower:
            vetoes.append(f"forbidden_affirmative_claim:{claim}")

    if not phase07.get("passes_validation"):
        vetoes.append("phase07_validation_not_passed")
    if score.get("total_primary_pass_count") != 34:
        vetoes.append("phase06_primary_total_unexpected")
    if score.get("total_semantic_pass_count") != 42:
        vetoes.append("phase06_semantic_total_unexpected")

    result = {
        "date": "2026-07-02",
        "status": "CS81_PHASE_08_FINAL_BOUNDARY_VALIDATION",
        "passes_validation": not vetoes,
        "vetoes": sorted(vetoes),
        "final_result_path": str(FINAL_MD),
        "claim_boundary_packet_path": str(BOUNDARY_MD),
        "non_claim_boundary": [
            "final boundary validation only",
            "not product/controller runtime",
            "not pristine blind heldout proof",
            "not proposal/funding/scientific readiness",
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
