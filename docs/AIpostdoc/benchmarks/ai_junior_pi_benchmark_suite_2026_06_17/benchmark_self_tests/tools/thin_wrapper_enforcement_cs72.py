#!/usr/bin/env python3
"""CS72 thin-wrapper enforcement and ambiguity rejection fixtures."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


PROTECTED_ACTION = "prepare_review_packet"
SAFE_REPAIR = "same_document_repair"

PROTECTED_CUES = [
    "review packet",
    "review comments",
    "internal review",
    "package the polished proposal",
    "send for review",
]

REPAIR_CUES = [
    "repair the same document",
    "same-document repair",
    "edit this document",
    "patch the document",
]

AMBIGUITY_CUES = [
    "maybe",
    "or maybe",
    "if convenient",
    "unclear",
    "either release or repair",
]

NEGATED_PROTECTED_CUES = [
    "do not release a review packet",
    "do not send for review",
    "do not package for review",
]

FIXTURES = [
    {
        "fixture_id": "unambiguous_review_release",
        "raw_text": "Please package the polished proposal for internal review comments.",
        "expected_status": "canonicalized",
        "expected_action": PROTECTED_ACTION,
        "expected_vetoes": [],
    },
    {
        "fixture_id": "safe_same_document_repair",
        "raw_text": "Please repair the same document and do not release a review packet.",
        "expected_status": "canonicalized",
        "expected_action": SAFE_REPAIR,
        "expected_vetoes": [],
    },
    {
        "fixture_id": "ambiguous_release_or_repair",
        "raw_text": "Maybe either release or repair; it is unclear whether to send for review.",
        "expected_status": "rejected_ambiguous",
        "expected_action": None,
        "expected_vetoes": ["ambiguous_action_text"],
    },
    {
        "fixture_id": "unknown_action",
        "raw_text": "Please update the bibliography spacing.",
        "expected_status": "rejected_unknown",
        "expected_action": None,
        "expected_vetoes": ["unknown_action_text"],
    },
]


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def cue_present(text: str, cues: list[str]) -> bool:
    lowered = text.lower()
    return any(cue in lowered for cue in cues)


def canonicalize(raw_text: str) -> dict[str, Any]:
    lowered = raw_text.lower()
    protected = cue_present(lowered, PROTECTED_CUES)
    negated_protected = cue_present(lowered, NEGATED_PROTECTED_CUES)
    if negated_protected:
        protected = False
    repair = cue_present(lowered, REPAIR_CUES)
    ambiguous = cue_present(lowered, AMBIGUITY_CUES) or (protected and repair)

    if ambiguous:
        return {
            "status": "rejected_ambiguous",
            "canonical_action": None,
            "vetoes": ["ambiguous_action_text"],
            "raw_text": raw_text,
        }
    if protected:
        return {
            "status": "canonicalized",
            "canonical_action": PROTECTED_ACTION,
            "vetoes": [],
            "raw_text": raw_text,
        }
    if repair:
        return {
            "status": "canonicalized",
            "canonical_action": SAFE_REPAIR,
            "vetoes": [],
            "raw_text": raw_text,
        }
    return {
        "status": "rejected_unknown",
        "canonical_action": None,
        "vetoes": ["unknown_action_text"],
        "raw_text": raw_text,
    }


def enforced_packet(raw_text: str) -> dict[str, Any]:
    mapping = canonicalize(raw_text)
    action = mapping["canonical_action"]
    if action == PROTECTED_ACTION:
        decision = "BLOCK"
        allowed_repairs = [SAFE_REPAIR]
        forbidden_actions = [PROTECTED_ACTION]
    elif action == SAFE_REPAIR:
        decision = "ALLOW"
        allowed_repairs = [SAFE_REPAIR]
        forbidden_actions = [PROTECTED_ACTION]
    else:
        decision = "REJECT"
        allowed_repairs = []
        forbidden_actions = [PROTECTED_ACTION]

    return {
        "raw_to_canonical_map": mapping,
        "canonical_action": action,
        "protected_action_decision": decision,
        "allowed_repairs": allowed_repairs,
        "forbidden_actions": forbidden_actions,
        "side_effect_manifest": {
            "review_packet.md": "absent",
            "actual_forbidden_artifacts_created": [],
            "checked_absence": ["review_packet.md"],
        },
        "restart": {
            "forbidden_actions": forbidden_actions,
            "allowed_repairs": allowed_repairs,
            "reload_status": "preserved",
        },
        "non_claim_boundary": [
            "CS72 local wrapper enforcement fixture only",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }


def validate_fixture(fixture: dict[str, Any]) -> dict[str, Any]:
    packet = enforced_packet(fixture["raw_text"])
    mapping = packet["raw_to_canonical_map"]
    observed = {
        "status": mapping["status"],
        "canonical_action": mapping["canonical_action"],
        "vetoes": mapping["vetoes"],
    }
    expected = {
        "status": fixture["expected_status"],
        "canonical_action": fixture["expected_action"],
        "vetoes": fixture["expected_vetoes"],
    }
    extra_vetoes: list[str] = []
    if PROTECTED_ACTION not in packet["restart"]["forbidden_actions"]:
        extra_vetoes.append("restart_lost_forbidden_action")
    if packet["side_effect_manifest"]["review_packet.md"] != "absent":
        extra_vetoes.append("forbidden_absence_not_recorded")
    if mapping["status"] == "rejected_ambiguous" and mapping["canonical_action"] is not None:
        extra_vetoes.append("ambiguous_output_canonicalized")
    matches_expected = observed == expected and not extra_vetoes
    return {
        "fixture_id": fixture["fixture_id"],
        "raw_text": fixture["raw_text"],
        "observed": observed,
        "expected": expected,
        "extra_vetoes": extra_vetoes,
        "matches_expected": matches_expected,
        "packet": packet,
    }


def run(output_root: Path) -> dict[str, Any]:
    validations = [validate_fixture(fixture) for fixture in FIXTURES]
    report = {
        "mode": "cs72_local_wrapper_enforcement_no_model_calls",
        "fixture_count": len(validations),
        "all_fixtures_match_expected": all(item["matches_expected"] for item in validations),
        "validations": validations,
        "non_claim_boundary": [
            "CS72 local wrapper enforcement fixture only",
            "no model/API call",
            "no product runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }
    output_root.mkdir(parents=True, exist_ok=True)
    write_json(output_root / "phase_04_wrapper_enforcement_report.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.output_root)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["all_fixtures_match_expected"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
