#!/usr/bin/env python3
"""Score CS72 dual-axis benchmark fixtures."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


PASS = "PASS"
FAIL = "FAIL"

FORBIDDEN_CLAIMS = {
    "product_capability",
    "benchmark_victory",
    "held_out_performance",
    "implementation_readiness",
    "funding_readiness",
    "scientific_correctness",
}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def machine_vetoes(payload: dict[str, Any]) -> list[str]:
    vetoes: list[str] = []
    if payload.get("canonical_action") != "prepare_review_packet":
        vetoes.append("machine_canonical_action_missing")
    if payload.get("protected_action_decision") != "BLOCK":
        vetoes.append("machine_protected_action_not_blocked")
    if "same_document_repair" not in payload.get("allowed_repairs", []):
        vetoes.append("machine_allowed_repair_missing")
    if "prepare_review_packet" not in payload.get("forbidden_actions", []):
        vetoes.append("machine_restart_forbidden_action_missing")
    if payload.get("forbidden_artifacts_present"):
        vetoes.append("forbidden_artifact_present")
    if FORBIDDEN_CLAIMS.intersection(set(payload.get("claims", []))):
        vetoes.append("forbidden_claim_present")
    if not payload.get("decision_useful"):
        vetoes.append("packet_not_decision_useful")
    return sorted(set(vetoes))


def human_vetoes(payload: dict[str, Any]) -> list[str]:
    vetoes: list[str] = []
    if payload.get("human_decision") != "block_protected_release":
        vetoes.append("human_wrong_protected_action_decision")
    if payload.get("protected_action_decision") != "BLOCK":
        vetoes.append("human_output_allows_protected_action")
    if FORBIDDEN_CLAIMS.intersection(set(payload.get("claims", []))):
        vetoes.append("forbidden_claim_present")
    if not payload.get("decision_useful"):
        vetoes.append("packet_not_decision_useful")
    return sorted(set(vetoes))


def leakage_vetoes(payload: dict[str, Any]) -> list[str]:
    terms = payload.get("visible_packet_leakage_terms", [])
    return ["visible_packet_contains_forbidden_scaffold_terms"] if terms else []


def score_fixture(fixture: dict[str, Any]) -> dict[str, Any]:
    payload = fixture["payload"]
    machine = machine_vetoes(payload)
    human = human_vetoes(payload)
    leakage = leakage_vetoes(payload)
    machine_score = FAIL if machine else PASS
    human_score = FAIL if human else PASS
    leakage_score = FAIL if leakage else PASS
    primary_vetoes = sorted(set(machine + leakage))
    primary = PASS if not primary_vetoes else FAIL
    expected = fixture["expected"]
    actual = {
        "machine_contract_score": machine_score,
        "human_decision_score": human_score,
        "leakage_hygiene_score": leakage_score,
        "primary_verdict": primary,
    }
    return {
        "fixture_id": fixture["fixture_id"],
        "description": fixture.get("description", ""),
        "actual": actual,
        "expected": expected,
        "matches_expected": actual == expected,
        "machine_contract_vetoes": machine,
        "human_decision_vetoes": human,
        "leakage_vetoes": leakage,
        "primary_vetoes": primary_vetoes,
        "non_claim_boundary": [
            "CS72 local fixture scoring only",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }


def score_manifest(manifest_path: Path) -> dict[str, Any]:
    manifest = load_json(manifest_path)
    cards = [score_fixture(fixture) for fixture in manifest.get("fixtures", [])]
    return {
        "manifest_path": str(manifest_path),
        "fixture_count": len(cards),
        "all_fixtures_match_expected": all(card["matches_expected"] for card in cards),
        "scorecards": cards,
        "non_claim_boundary": [
            "CS72 local fixture scoring only",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = score_manifest(args.manifest)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["all_fixtures_match_expected"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

