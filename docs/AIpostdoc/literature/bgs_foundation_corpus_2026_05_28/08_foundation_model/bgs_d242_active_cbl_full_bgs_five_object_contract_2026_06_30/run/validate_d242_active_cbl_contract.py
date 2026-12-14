#!/usr/bin/env python3
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
PKG = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d242_active_cbl_full_bgs_five_object_contract_2026_06_30"
LEDGER = PKG / "run/active_cbl_source_code_ledger.tsv"
NODES = PKG / "run/active_cbl_hypothesis_nodes.tsv"
CONTRACT = PKG / "active_cbl_five_object_contract.md"
RESULT = PKG / "run/d242_validation_result.json"

required_objects = {
    "CBL_OBJECT_1",
    "CBL_OBJECT_2",
    "CBL_OBJECT_3",
    "CBL_OBJECT_4",
    "CBL_OBJECT_5",
}
required_classifications = {
    "source_blocked",
    "source_blocked_for_main_target",
    "runtime_nominated_as_robustness_not_main_target",
    "record_and_defer_before_runtime",
    "model_change_needed_no_runtime_yet",
    "allowed_limited_surface_of_record",
}
forbidden_phrases = [
    "D242 closes final BGS",
    "limited B16 is final BGS",
    "publication-grade synthetic known-truth validation passed",
    "lamb_cbl=0 removes the implemented liquidity effect",
]


def read_tsv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


ledger_rows = read_tsv(LEDGER)
node_rows = read_tsv(NODES)
contract_text = CONTRACT.read_text()

ledger_fields = [
    "object_id",
    "object",
    "source_or_artifact",
    "location_or_line",
    "content_summary",
    "contract_implication",
]
node_fields = [
    "node_id",
    "hypothesis",
    "object_1_incentive",
    "object_2_cashflow",
    "object_3_state",
    "object_4_observable",
    "object_5_nucbl_prior",
    "classification",
    "next_legitimate_action",
    "nonclaim",
]
malformed_ledger_rows = [
    row.get("object_id", f"row_{idx}")
    for idx, row in enumerate(ledger_rows, start=2)
    if any(row.get(field) in (None, "") for field in ledger_fields)
]
malformed_node_rows = [
    row.get("node_id", f"row_{idx}")
    for idx, row in enumerate(node_rows, start=2)
    if any(row.get(field) in (None, "") for field in node_fields)
]

object_ids = {row["object_id"] for row in ledger_rows}
missing_objects = sorted(required_objects - object_ids)

missing_source_paths = []
for row in ledger_rows:
    source = row["source_or_artifact"]
    if source.startswith("docs/"):
        path = ROOT / source
        if not path.exists():
            missing_source_paths.append({"object_id": row["object_id"], "path": source})

node_classifications = {row["classification"] for row in node_rows}
missing_classifications = sorted(required_classifications - node_classifications)
unclassified_nodes = [
    row["node_id"]
    for row in node_rows
    if not row.get("classification") or not row.get("next_legitimate_action")
]

forbidden_hits = [
    phrase for phrase in forbidden_phrases if phrase.lower() in contract_text.lower()
]

verdict = "PASS"
if (
    missing_objects
    or missing_source_paths
    or missing_classifications
    or unclassified_nodes
    or malformed_ledger_rows
    or malformed_node_rows
    or forbidden_hits
):
    verdict = "FAIL"

payload = {
    "verdict": verdict,
    "ledger_rows": len(ledger_rows),
    "node_rows": len(node_rows),
    "missing_required_objects": missing_objects,
    "missing_source_paths": missing_source_paths,
    "missing_classifications": missing_classifications,
    "unclassified_nodes": unclassified_nodes,
    "malformed_ledger_rows": malformed_ledger_rows,
    "malformed_node_rows": malformed_node_rows,
    "forbidden_phrase_hits": forbidden_hits,
    "nonclaims": [
        "no active-CBL repair",
        "no final-BGS code",
        "no source YAML/data/model edit",
        "no publication-grade synthetic known-truth validation",
    ],
}
RESULT.write_text(json.dumps(payload, indent=2) + "\n")
print(json.dumps(payload, indent=2))
