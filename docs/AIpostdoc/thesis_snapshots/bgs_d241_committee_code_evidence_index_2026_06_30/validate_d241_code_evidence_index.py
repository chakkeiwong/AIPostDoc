#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


REPO = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "code_evidence_manifest_d241.tsv"
TEXT = REPO / (
    "docs/AIpostdoc/thesis_snapshots/"
    "bgs_d240_limited_b16_committee_report_after_scope_certificate_2026_06_30/"
    "bgs_limited_b16_committee_report_d240_pdf_text.txt"
)
OUT = HERE / "d241_validation_result.json"

REQUIRED_PHRASES = [
    "limited-surface-only committee draft",
    "d238 certifies the synthetic-data evidence only as substitute evidence",
    "d239 certifies that the present report can be framed only as a limited-b16 reconstruction",
    "a full final-bgs committee submission is not yet available",
    "independent regeneration pipeline",
    "independent synthetic-data or known-truth validation",
    "has passed publication-grade synthetic known-truth validation",
    "not:",
    "committee-ready publication-grade replication report",
]

FORBIDDEN_UNQUALIFIED_PHRASES = [
    "d240_final_bgs_ready",
    "d241_final_bgs_ready",
    "final bgs committee submission is available",
]

FORBIDDEN_CONTEXTUAL_PHRASES = [
    "limited b16 has passed publication-grade synthetic known-truth validation.",
]

ALLOWED_CONTEXT_MARKERS = [
    "forbidden statement is that",
    "it cannot say that",
    "cannot say that",
]


def normalize_pdf_text(text: str) -> str:
    """Normalize common pdftotext ligature/control artifacts for phrase checks."""
    replacements = {
        "\x1c": "fi",
        "\x1d": "fl",
        "\x13": "-",
        "\x14": "-",
        "\x15": "-",
        "\u2010": "-",
        "\u2011": "-",
        "\u2012": "-",
        "\u2013": "-",
        "\u2014": "-",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    return " ".join(text.lower().split())


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    rows = list(csv.DictReader(MANIFEST.open(), delimiter="\t"))
    missing = []
    hash_mismatch = []
    checked = []
    for row in rows:
        path = REPO / row["path"]
        exists = path.exists()
        actual = sha256(path) if exists else None
        checked.append(
            {
                "artifact_id": row["artifact_id"],
                "path": row["path"],
                "exists": exists,
                "sha256_expected": row["sha256"],
                "sha256_actual": actual,
            }
        )
        if row["required"] == "yes" and not exists:
            missing.append(row["artifact_id"])
        if exists and row["sha256"] and actual != row["sha256"]:
            hash_mismatch.append(row["artifact_id"])

    text = normalize_pdf_text(TEXT.read_text(errors="replace"))
    missing_phrases = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    forbidden_hits = [
        phrase for phrase in FORBIDDEN_UNQUALIFIED_PHRASES if phrase in text
    ]
    for phrase in FORBIDDEN_CONTEXTUAL_PHRASES:
        start = 0
        while True:
            idx = text.find(phrase, start)
            if idx == -1:
                break
            context = text[max(0, idx - 120) : idx]
            if not any(marker in context for marker in ALLOWED_CONTEXT_MARKERS):
                forbidden_hits.append(phrase)
            start = idx + len(phrase)

    result = {
        "verdict": (
            "PASS"
            if not missing and not hash_mismatch and not missing_phrases and not forbidden_hits
            else "FAIL"
        ),
        "manifest_rows": len(rows),
        "missing_required_artifacts": missing,
        "hash_mismatch_artifacts": hash_mismatch,
        "missing_required_phrases": missing_phrases,
        "forbidden_phrase_hits": forbidden_hits,
        "checked_artifacts": checked,
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
