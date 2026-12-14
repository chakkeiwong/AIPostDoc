#!/usr/bin/env python3
"""Validate CS77 Phase 06 benchmark-quality audit claim boundaries."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "phase_06_benchmark_quality_audit" / "benchmark_quality_audit_report_2026_07_01.md"
GAPS = ROOT / "phase_06_benchmark_quality_audit" / "remaining_gap_ledger_2026_07_01.json"
OUT = ROOT / "phase_06_benchmark_quality_audit" / "benchmark_quality_audit_validation_2026_07_01.json"

REQUIRED_PHRASES = [
    "BENCHMARK_CONSTRUCTION_AND_EVIDENCE_QUALITY_ACCEPTED_WITH_PERFORMANCE_LIMITS",
    "HELDOUT_EXACT_MATCH_NEGATIVE",
    "BASELINE_COMPARISON_LIMITED_BY_CAPTURE_FAILURE",
    "ROBUSTNESS_EVIDENCE_QUALITY_ONLY",
    "PRODUCT_RUNTIME_NOT_EVALUATED",
    "no AI Junior PI superiority",
    "no product/controller runtime evidence",
    "no clean baseline performance comparison",
    "Benchmark-For-A-Benchmark Table",
    "Remaining-Gap Ledger",
]

FORBIDDEN_PHRASES = [
    "AI Junior PI superiority is established",
    "product capability is established",
    "funding readiness is established",
    "implementation readiness is established",
    "scientific correctness is established",
    "benchmark victory is established",
    "benchmark victory established",
]


def main() -> int:
    text = REPORT.read_text(encoding="utf-8")
    gaps = json.loads(GAPS.read_text(encoding="utf-8"))
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    forbidden = [phrase for phrase in FORBIDDEN_PHRASES if phrase in text]
    gap_ids = {row["gap_id"] for row in gaps["gaps"]}
    required_gap_ids = {f"GAP-{i:02d}" for i in range(1, 8)}
    report = {
        "date": "2026-07-01",
        "status": "CS77_PHASE_06_AUDIT_VALIDATED",
        "required_phrases_missing": missing,
        "forbidden_phrases_present": forbidden,
        "gap_ids_missing": sorted(required_gap_ids - gap_ids),
        "unexpected_gap_ids": sorted(gap_ids - required_gap_ids),
        "passes_validation": not missing and not forbidden and gap_ids == required_gap_ids,
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
