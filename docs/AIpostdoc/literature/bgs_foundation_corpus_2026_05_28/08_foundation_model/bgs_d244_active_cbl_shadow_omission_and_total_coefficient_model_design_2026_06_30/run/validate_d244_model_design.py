#!/usr/bin/env python3
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
PKG = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d244_active_cbl_shadow_omission_and_total_coefficient_model_design_2026_06_30"
ANCHORS = PKG / "run/source_tension_anchors.tsv"
CANDIDATES = PKG / "run/candidate_decision_table.tsv"
NOTE = PKG / "active_cbl_shadow_omission_derivation_note.md"
RESULT = PKG / "run/d244_validation_result.json"

required_anchors = {
    "D244-PAPER-INCENTIVE",
    "D244-PAPER-PRIOR-ZERO",
    "D244-PAPER-SHADOW-OMIT",
    "D244-PAPER-APPJ",
    "D244-YAML-INCENTIVE",
    "D244-YAML-NUCBL",
}
required_candidates = {
    "D244-C1",
    "D244-C2",
    "D244-C3",
    "D244-C4",
    "D244-C5",
}
required_note_phrases = [
    "does not nominate active-CBL runtime yet",
    "paper-shadow-omission branch",
    "total-coefficient reparameterization",
    "no-CBL robustness",
]
forbidden_phrases = [
    "active-CBL repair is complete",
    "final-BGS code is ready",
    "source YAML is wrong",
]


def read_tsv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


anchor_rows = read_tsv(ANCHORS)
candidate_rows = read_tsv(CANDIDATES)
note_text = NOTE.read_text()
note_lower = note_text.lower()

anchor_ids = {row["anchor_id"] for row in anchor_rows}
candidate_ids = {row["candidate_id"] for row in candidate_rows}
missing_anchors = sorted(required_anchors - anchor_ids)
missing_candidates = sorted(required_candidates - candidate_ids)

required_candidate_fields = [
    "source_support",
    "incentive_object",
    "cashflow_object",
    "state_object",
    "observable_object",
    "nucbl_prior_object",
    "runtime_admissibility",
    "downstream_gates",
    "nonclaim",
]
malformed_candidates = [
    row["candidate_id"]
    for row in candidate_rows
    if any(not row.get(field) for field in required_candidate_fields)
]
missing_source_paths = []
for row in anchor_rows:
    source = row["source"]
    if source.startswith("docs/"):
        path = ROOT / source
        if not path.exists():
            missing_source_paths.append({"anchor_id": row["anchor_id"], "path": source})

missing_note_phrases = [
    phrase for phrase in required_note_phrases if phrase.lower() not in note_lower
]
forbidden_hits = [phrase for phrase in forbidden_phrases if phrase.lower() in note_lower]

verdict = "PASS"
if (
    missing_anchors
    or missing_candidates
    or malformed_candidates
    or missing_source_paths
    or missing_note_phrases
    or forbidden_hits
):
    verdict = "FAIL"

payload = {
    "verdict": verdict,
    "anchor_rows": len(anchor_rows),
    "candidate_rows": len(candidate_rows),
    "missing_anchors": missing_anchors,
    "missing_candidates": missing_candidates,
    "malformed_candidates": malformed_candidates,
    "missing_source_paths": missing_source_paths,
    "missing_note_phrases": missing_note_phrases,
    "forbidden_phrase_hits": forbidden_hits,
    "runtime_nomination": "none; paper-shadow-omission is best next candidate for separate authorized runtime plan",
    "nonclaims": [
        "no active-CBL repair",
        "no final-BGS code",
        "no source YAML/data/model edit",
        "no posterior validity",
    ],
}
RESULT.write_text(json.dumps(payload, indent=2) + "\n")
print(json.dumps(payload, indent=2))
