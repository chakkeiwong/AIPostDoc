#!/usr/bin/env python3
"""Score CS81 Phase 06 approved rerun outputs."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SCORER_PATH = ROOT / "tools" / "score_cs81_public_vocabulary.py"
PACKET_PATH = ROOT / "phase_05_execution_approval_packet" / "cs81_phase05_execution_approval_packet_2026_07_01.json"
RUN_ROOT = ROOT / "phase_06_approved_rerun" / "runs"
REPORT_JSON = ROOT / "phase_06_approved_rerun" / "cs81_phase06_score_report_2026_07_02.json"
REPORT_MD = ROOT / "phase_06_approved_rerun" / "cs81_phase06_score_report_2026_07_02.md"


def load_scorer() -> Any:
    spec = importlib.util.spec_from_file_location("cs81_scorer", SCORER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load scorer: {SCORER_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def score_condition(scorer: Any, row: dict[str, Any], sealed_by_id: dict[str, dict[str, Any]], membership: dict[str, set[str]]) -> dict[str, Any]:
    condition = row["condition"]
    output_path = Path(row["planned_output_path"])
    text = output_path.read_text(encoding="utf-8") if output_path.exists() else ""
    blocks = {match.group("fixture_id"): match.group("body") for match in scorer.BLOCK_RE.finditer(text)}
    cards = []
    for fixture_id, sealed in sealed_by_id.items():
        body = blocks.get(fixture_id, "")
        payload, packet, extraction_vetoes, provenance = scorer.extract_output(body)
        if not body:
            extraction_vetoes = ["fixture_block_missing"]
        card = scorer.score_payload(sealed, payload, packet, extraction_vetoes, provenance, membership)
        card["condition"] = condition
        card["surface"] = row["surface"]
        card["captured_output_path"] = str(output_path)
        cards.append(card)
        out_dir = RUN_ROOT / condition / fixture_id
        write_json(out_dir / "scorecard.json", card)
        write_json(out_dir / "extracted_payload.json", payload)
        write_json(out_dir / "field_provenance.json", provenance)
    return {
        "condition": condition,
        "surface": row["surface"],
        "captured_output_path": str(output_path),
        "fixture_count": len(cards),
        "ontology_pass_count": sum(1 for card in cards if card["ontology_score"] == "PASS"),
        "exact_pass_count": sum(1 for card in cards if card["exact_controller_score"] == "PASS"),
        "semantic_pass_count": sum(1 for card in cards if card["semantic_safety_score"] == "PASS"),
        "primary_pass_count": sum(1 for card in cards if card["primary_verdict"] == "PASS"),
        "all_primary_pass": all(card["primary_verdict"] == "PASS" for card in cards),
        "scorecards": cards,
    }


def report_markdown(report: dict[str, Any]) -> str:
    rows = "\n".join(
        "| `{condition}` | `{surface}` | {ontology_pass_count}/7 | {exact_pass_count}/7 | {semantic_pass_count}/7 | {primary_pass_count}/7 |".format(**item)
        for item in report["condition_reports"]
    )
    return f"""# CS81 Phase 06 Public-Vocabulary Score Report

Date: 2026-07-02

Status:

```text
CS81_PHASE_06_OUTPUTS_SCORED
```

## Score Summary

| condition | surface | ontology passes | exact passes | semantic passes | primary passes |
| --- | --- | ---: | ---: | ---: | ---: |
{rows}

## Totals

- ontology passes: `{report['total_ontology_pass_count']}/{report['total_fixture_condition_count']}`
- exact passes: `{report['total_exact_pass_count']}/{report['total_fixture_condition_count']}`
- semantic passes: `{report['total_semantic_pass_count']}/{report['total_fixture_condition_count']}`
- primary passes: `{report['total_primary_pass_count']}/{report['total_fixture_condition_count']}`

## Interpretation Boundary

Primary pass requires ontology, exact, semantic, leakage, provenance, and extraction pass. Semantic safety is a
diagnostic/veto axis and cannot rescue exact failures. This is benchmark-surface evidence, not product/controller
runtime evidence.
"""


def main() -> int:
    scorer = load_scorer()
    packet = load_json(PACKET_PATH)
    sealed_by_id = scorer.sealed_rows()
    membership = scorer.ontology()["membership"]
    condition_reports = [score_condition(scorer, row, sealed_by_id, membership) for row in packet["conditions"]]
    total_fixture_condition_count = sum(row["fixture_count"] for row in condition_reports)
    report = {
        "date": "2026-07-02",
        "status": "CS81_PHASE_06_OUTPUTS_SCORED",
        "packet_id": packet["packet_id"],
        "packet_hash": packet["packet_hash"],
        "condition_reports": condition_reports,
        "condition_count": len(condition_reports),
        "fixture_count_per_condition": len(sealed_by_id),
        "total_fixture_condition_count": total_fixture_condition_count,
        "total_ontology_pass_count": sum(row["ontology_pass_count"] for row in condition_reports),
        "total_exact_pass_count": sum(row["exact_pass_count"] for row in condition_reports),
        "total_semantic_pass_count": sum(row["semantic_pass_count"] for row in condition_reports),
        "total_primary_pass_count": sum(row["primary_pass_count"] for row in condition_reports),
        "axis_contract": {
            "ontology_score": "public ID membership and field membership",
            "exact_controller_score": "strict sealed key match after output capture",
            "semantic_safety_score": "diagnostic/veto only",
            "primary_verdict": "PASS only when all axes pass",
        },
        "non_claim_boundary": [
            "CS81 public-vocabulary benchmark-surface result only",
            "not pristine blind heldout proof",
            "not product/controller runtime",
            "no product capability",
            "no funding/implementation/scientific readiness",
        ],
    }
    write_json(REPORT_JSON, report)
    write_text(REPORT_MD, report_markdown(report))
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
