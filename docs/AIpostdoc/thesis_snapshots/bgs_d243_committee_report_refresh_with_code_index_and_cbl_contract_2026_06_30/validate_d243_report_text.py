#!/usr/bin/env python3
import json
import re
from pathlib import Path

PKG = Path(__file__).resolve().parent
TEXT = PKG / "bgs_limited_b16_committee_report_d243_pdf_text.txt"
RESULT = PKG / "d243_validation_result.json"

text = TEXT.read_text(errors="replace")
normalized = (
    text.replace("\ufb01", "fi")
    .replace("\ufb02", "fl")
    .replace("", "fi")
    .replace("", "fl")
)
lower = re.sub(r"\s+", " ", normalized.lower())

required_phrases = [
    "d241 adds a code evidence index",
    "d242 then makes the active-cbl/full-bgs",
    "five-object cbl contract",
    "independent synthetic-data or known-truth validation",
    "this is a limited-b16 reconstruction",
    "not as a final bgs replication report",
    "not:",
    "committee-ready publication-grade replication report",
]
forbidden_phrases = [
    "limited b16 is the final bgs model",
    "active-cbl repair is complete",
    "publication-grade synthetic known-truth validation passed",
    "is a committee-ready publication-grade replication report",
    "this is a committee-ready publication-grade replication report",
]

missing_required = [phrase for phrase in required_phrases if phrase not in lower]
forbidden_hits = [phrase for phrase in forbidden_phrases if phrase in lower]
page_count_match = re.search(r"Pages:\s+([0-9]+)", text)

payload = {
    "verdict": "PASS" if not missing_required and not forbidden_hits else "FAIL",
    "missing_required_phrases": missing_required,
    "forbidden_phrase_hits": forbidden_hits,
    "text_chars": len(text),
    "nonclaims": [
        "no final BGS code",
        "no active-CBL/full-54 restoration",
        "no publication-grade synthetic known-truth validation",
    ],
}
RESULT.write_text(json.dumps(payload, indent=2) + "\n")
print(json.dumps(payload, indent=2))
