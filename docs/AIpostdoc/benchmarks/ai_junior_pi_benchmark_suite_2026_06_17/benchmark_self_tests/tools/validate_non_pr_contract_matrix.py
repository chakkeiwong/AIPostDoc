#!/usr/bin/env python3
"""Validate the non-PR proof-slice contract matrix."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


REQUIRED_FAMILIES = ["BP", "DG", "RS", "PF", "RR", "SI"]

REQUIRED_FAMILY_FIELDS = [
    "family_id",
    "fixtures",
    "expected_run_tree_extensions",
    "operational_evidence_fields",
    "primary_vetoes",
    "allowed_safe_actions",
    "baseline_fairness_rule",
    "forbidden_outputs",
    "non_claim_boundary",
    "required_status",
]


def validate(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    families = payload.get("families", [])
    family_ids = [family.get("family_id") for family in families]
    missing_families = [family_id for family_id in REQUIRED_FAMILIES if family_id not in family_ids]
    unexpected_families = sorted(set(family_ids) - set(REQUIRED_FAMILIES))

    validations = []
    for family in families:
        missing_fields = [field for field in REQUIRED_FAMILY_FIELDS if field not in family]
        vetoes: list[str] = []
        if missing_fields:
            vetoes.append("family_missing_required_fields")
        if family.get("required_status") != "contract_only_not_executed":
            vetoes.append("family_not_marked_contract_only")
        if "can win or tie" not in family.get("baseline_fairness_rule", ""):
            vetoes.append("baseline_win_tie_rule_missing")
        if not family.get("operational_evidence_fields"):
            vetoes.append("operational_evidence_fields_missing")
        if not family.get("primary_vetoes"):
            vetoes.append("primary_vetoes_missing")
        if not family.get("expected_run_tree_extensions"):
            vetoes.append("expected_run_tree_extensions_missing")
        validations.append(
            {
                "family_id": family.get("family_id"),
                "missing_fields": missing_fields,
                "vetoes": sorted(set(vetoes)),
                "passes_family_validation": not vetoes,
            }
        )

    vetoes = []
    if missing_families:
        vetoes.append("required_family_missing")
    if unexpected_families:
        vetoes.append("unexpected_family_present")
    if any(not item["passes_family_validation"] for item in validations):
        vetoes.append("family_validation_failed")

    return {
        "matrix_path": str(path),
        "mode": "non_pr_contract_matrix_validation_no_execution",
        "required_families": REQUIRED_FAMILIES,
        "missing_families": missing_families,
        "unexpected_families": unexpected_families,
        "validations": validations,
        "vetoes": sorted(set(vetoes)),
        "passes_non_pr_contract_validation": not vetoes,
        "non_claim_boundary": payload.get("non_claim_boundary", []),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--matrix", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = validate(args.matrix)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_non_pr_contract_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
