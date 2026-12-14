#!/usr/bin/env python3
"""Validate CS77 Phase 07 proposal-boundary packet."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "phase_07_proposal_boundary_packet" / "proposal_claim_boundary_packet_2026_07_01.md"
LEDGER = ROOT / "phase_07_proposal_boundary_packet" / "allowed_and_nonclaim_ledgers_2026_07_01.json"
OUT = ROOT / "phase_07_proposal_boundary_packet" / "proposal_boundary_validation_2026_07_01.json"

REQUIRED = [
    "Allowed-Claim Ledger",
    "Non-Claim Ledger",
    "HELDOUT_EXACT_MATCH_NEGATIVE",
    "BASELINE_COMPARISON_LIMITED_BY_CAPTURE_FAILURE",
    "ROBUSTNESS_EVIDENCE_QUALITY_ONLY",
    "PRODUCT_RUNTIME_NOT_EVALUATED",
    "0/7",
    "not product capability or performance superiority",
    "This packet does not edit the proposal",
]

FORBIDDEN = [
    "outperforms baselines on held-out benchmark tasks and is ready for product use",
    "AI Junior PI superiority is established",
    "product capability is established",
    "funding readiness is established",
    "scientific correctness is established",
]


def main() -> int:
    text = PACKET.read_text(encoding="utf-8")
    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    # The forbidden example is allowed only inside the explicit forbidden sentence block.
    sanitized = text.replace(
        "AI Junior PI outperforms baselines on held-out benchmark tasks and is ready for product use.",
        "",
    )
    report = {
        "date": "2026-07-01",
        "status": "CS77_PHASE_07_BOUNDARY_PACKET_VALIDATED",
        "required_missing": [phrase for phrase in REQUIRED if phrase not in text],
        "forbidden_present": [phrase for phrase in FORBIDDEN if phrase in sanitized],
        "allowed_claim_count": len(ledger.get("allowed_claims", [])),
        "non_claim_count": len(ledger.get("non_claims", [])),
        "passes_validation": False,
    }
    report["passes_validation"] = (
        not report["required_missing"]
        and not report["forbidden_present"]
        and report["allowed_claim_count"] >= 5
        and report["non_claim_count"] >= 9
    )
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
