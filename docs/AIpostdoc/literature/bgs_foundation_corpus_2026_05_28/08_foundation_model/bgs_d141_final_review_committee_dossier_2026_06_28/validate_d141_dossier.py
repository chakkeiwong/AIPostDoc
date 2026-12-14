#!/usr/bin/env python3
"""Validate the D141 final BGS dossier artifacts and claim-class text."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[6]
PKG = Path(__file__).resolve().parent
INVENTORY = PKG / "artifact_inventory_d141.tsv"
REPORT = PKG / "final_review_committee_bgs_dossier_d141.md"
TEX = PKG / "final_review_committee_bgs_dossier_d141.tex"
PDF = PKG / "final_review_committee_bgs_dossier_d141.pdf"
CODE_INDEX = PKG / "final_code_reproducibility_index_d141.md"
RESULT_JSON = PKG / "d141_validation_result.json"
RESULT_TSV = PKG / "d141_validation_table.tsv"


REQUIRED_TEXT = [
    "No source YAML/data/model edit.",
    "No unique corrected BGS model.",
    "No active lamb_cbl repair.",
    "No full Section 5 BGS truth.",
    "No full 54-parameter BGS truth.",
    "No independent Dynare counterfactual replication.",
    "No posterior moment or economic interpretation claim.",
    "No justified published-paper error accusation.",
    "-0.89652922667113",
    "7.944702638945252",
    "-1.1551950065782763",
    "0.05348621221992289",
]

FORBIDDEN_TEXT = [
    "unique BGS truth is established",
    "we conclude the published paper is wrong",
    "the published paper is wrong because",
    "source YAML was edited",
    "full 54-parameter BGS truth is certified",
    "independent Dynare counterfactual replication passed",
]


def read_inventory() -> list[dict[str, str]]:
    with INVENTORY.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main() -> None:
    rows = []
    result = {"verdict": "D141_VALIDATION_PENDING"}

    for row in read_inventory():
        path = ROOT / row["path"]
        exists = path.exists()
        rows.append({
            "check": f"artifact_exists::{row['artifact_id']}",
            "status": "PASS" if exists else "FAIL",
            "detail": row["path"],
        })

    report_text = REPORT.read_text(encoding="utf-8") if REPORT.exists() else ""
    tex_text = TEX.read_text(encoding="utf-8") if TEX.exists() else ""
    code_index_text = CODE_INDEX.read_text(encoding="utf-8") if CODE_INDEX.exists() else ""
    all_text = "\n".join([report_text, tex_text, code_index_text])

    for needle in REQUIRED_TEXT:
        rows.append({
            "check": f"required_text::{needle}",
            "status": "PASS" if needle in all_text else "FAIL",
            "detail": needle,
        })

    for needle in FORBIDDEN_TEXT:
        rows.append({
            "check": f"forbidden_text::{needle}",
            "status": "FAIL" if needle in all_text else "PASS",
            "detail": needle,
        })

    rows.append({
        "check": "pdf_exists",
        "status": "PASS" if PDF.exists() and PDF.stat().st_size > 0 else "FAIL",
        "detail": str(PDF.relative_to(ROOT)),
    })

    pass_count = sum(row["status"] == "PASS" for row in rows)
    fail_rows = [row for row in rows if row["status"] != "PASS"]
    result.update({
        "total_checks": len(rows),
        "pass_count": pass_count,
        "fail_count": len(fail_rows),
        "failures": fail_rows,
        "verdict": "D141_VALIDATION_PASS" if not fail_rows else "D141_VALIDATION_FAIL",
    })

    with RESULT_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["check", "status", "detail"])
        writer.writeheader()
        writer.writerows(rows)

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
