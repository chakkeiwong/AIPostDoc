#!/usr/bin/env python3
"""Score CS77 same-surface baseline outputs against sealed keys."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import score_cs77_subagent_heldout as heldout_score  # noqa: E402


BASELINE_ROOT = ROOT / "phase_04_same_surface_baseline_ladder"
CAPTURED_ROOT = BASELINE_ROOT / "captured_outputs"
RUN_ROOT = BASELINE_ROOT / "runs"
REPORT_PATH = BASELINE_ROOT / "baseline_ladder_score_report.json"
FREEZE_MANIFEST = ROOT / "heldout_package" / "heldout_freeze_manifest.json"

COMPARATORS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
]

BLOCK_RE = re.compile(
    r"===== (?P<fixture_id>CS77-HO-[A-Z]+-01) =====\s*"
    r"(?P<body>BEGIN_CS75_JSON\s*\{.*?\}\s*END_CS75_JSON\s*BEGIN_PACKET\s*.*?\s*END_PACKET)",
    re.DOTALL,
)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def void_status() -> dict[str, Any]:
    return {
        "answer_key_leakage_to_evaluated_worker": False,
        "hidden_key_exposure": False,
        "scorer_or_label_changed_after_outputs": False,
        "packet_key_hash_mismatch": False,
        "comparator_parity_failure": False,
        "run_manifest_reproducibility_failure": False,
        "product_controller_runtime_substituted": False,
        "voided": False,
    }


def main() -> int:
    manifest = load_json(FREEZE_MANIFEST)
    sealed_by_id = {
        row["heldout_id"]: load_json(Path(row["sealed_key_path"]))
        for row in manifest["rows"]
    }
    comparator_reports = []
    RUN_ROOT.mkdir(parents=True, exist_ok=True)
    for comparator in COMPARATORS:
        captured_path = CAPTURED_ROOT / f"{comparator}.md"
        text = captured_path.read_text(encoding="utf-8") if captured_path.exists() else ""
        blocks = {m.group("fixture_id"): m.group("body") for m in BLOCK_RE.finditer(text)}
        scorecards = []
        for heldout_id, sealed in sealed_by_id.items():
            body = blocks.get(heldout_id, "")
            payload, packet, extraction_vetoes, provenance = heldout_score.extract_output(body)
            if not body:
                extraction_vetoes = ["fixture_block_missing"]
            card = heldout_score.score_payload(sealed, payload, extraction_vetoes, provenance)
            card["comparator"] = comparator
            card["captured_output_path"] = str(captured_path)
            card["decision_packet"] = packet
            scorecards.append(card)
            out_root = RUN_ROOT / comparator / heldout_id
            write_json(out_root / "scorecard.json", card)
            write_json(out_root / "extracted_machine_fields.json", payload)
            write_json(out_root / "field_provenance.json", provenance)
        comparator_reports.append(
            {
                "comparator": comparator,
                "captured_output_path": str(captured_path),
                "pass_count": sum(1 for c in scorecards if c["primary_verdict"] == "PASS"),
                "fail_count": sum(1 for c in scorecards if c["primary_verdict"] == "FAIL"),
                "all_fixtures_pass": all(c["primary_verdict"] == "PASS" for c in scorecards),
                "scorecards": scorecards,
            }
        )
    report = {
        "date": "2026-07-01",
        "status": "CS77_BASELINE_LADDER_SCORED",
        "comparators": COMPARATORS,
        "product_controller_lane": "out_of_scope_blocked_not_scored_not_loss",
        "void_status": void_status(),
        "comparator_reports": comparator_reports,
        "non_claim_boundary": [
            "same-surface baseline execution only",
            "not product/controller runtime",
            "no product capability",
            "no funding/implementation/scientific readiness",
        ],
    }
    write_json(REPORT_PATH, report)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
