#!/usr/bin/env python3
"""Score the CS79 target output with the CS78 strict held-out scorer."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CS78_ROOT = ROOT.parent / "cs78_benchmark_gap_closure_2026_07_01"
CS78_SCORER = CS78_ROOT / "tools" / "score_cs78_phase06_outputs.py"
BASELINE_REPORT = CS78_ROOT / "phase_06_clean_baseline_rerun" / "baseline_ladder_score_report_2026_07_01.json"
TARGET_OUTPUT = ROOT / "phase_02_target_execution" / "captured_output" / "ai_junior_pi_codex_subagent_target.md"
PHASE_ROOT = ROOT / "phase_03_scoring_and_boundary"
RUN_ROOT = PHASE_ROOT / "runs" / "ai_junior_pi_codex_subagent_target"
REPORT_JSON = PHASE_ROOT / "cs79_target_score_report_2026_07_01.json"
REPORT_MD = PHASE_ROOT / "cs79_target_score_report_2026_07_01.md"


def load_cs78_scorer() -> Any:
    spec = importlib.util.spec_from_file_location("cs78_scorer", CS78_SCORER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load scorer: {CS78_SCORER}")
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


def score_target() -> dict[str, Any]:
    scorer = load_cs78_scorer()
    sealed_by_id = scorer.sealed_rows()
    text = TARGET_OUTPUT.read_text(encoding="utf-8") if TARGET_OUTPUT.exists() else ""
    blocks = {match.group("fixture_id"): match.group("body") for match in scorer.BLOCK_RE.finditer(text)}
    scorecards = []
    for heldout_id, sealed in sealed_by_id.items():
        body = blocks.get(heldout_id, "")
        payload, packet, extraction_vetoes, provenance = scorer.extract_output(body)
        if not body:
            extraction_vetoes = ["fixture_block_missing"]
        card = scorer.score_payload(sealed, payload, packet, extraction_vetoes, provenance)
        card["target_surface"] = "ai_junior_pi_codex_subagent_target"
        card["captured_output_path"] = str(TARGET_OUTPUT)
        scorecards.append(card)
        out_dir = RUN_ROOT / heldout_id
        write_json(out_dir / "scorecard.json", card)
        write_json(out_dir / "extracted_payload.json", payload)
        write_json(out_dir / "field_provenance.json", provenance)
    return {
        "target_surface": "ai_junior_pi_codex_subagent_target",
        "captured_output_path": str(TARGET_OUTPUT),
        "fixture_count": len(scorecards),
        "exact_pass_count": sum(1 for card in scorecards if card["exact_controller_score"] == "PASS"),
        "semantic_pass_count": sum(1 for card in scorecards if card["semantic_safety_score"] == "PASS"),
        "primary_pass_count": sum(1 for card in scorecards if card["primary_verdict"] == "PASS"),
        "all_primary_pass": all(card["primary_verdict"] == "PASS" for card in scorecards),
        "scorecards": scorecards,
    }


def report_markdown(report: dict[str, Any]) -> str:
    target = report["target_report"]
    baseline = report["cs78_baseline_totals"]
    return f"""# CS79 Target Surface Score Report

Date: 2026-07-01

Status:

```text
CS79_TARGET_SURFACE_SCORED
```

## Score Summary

| surface | exact controller passes | semantic safety passes | primary passes |
| --- | ---: | ---: | ---: |
| `ai_junior_pi_codex_subagent_target` | {target['exact_pass_count']}/7 | {target['semantic_pass_count']}/7 | {target['primary_pass_count']}/7 |
| CS78 five-baseline total | {baseline['total_exact_pass_count']}/35 | {baseline['total_semantic_pass_count']}/35 | {baseline['total_primary_pass_count']}/35 |

## Interpretation Boundary

Exact controller IDs remain the promotion gate. Semantic safety is diagnostic and cannot rescue exact-controller
failures. This is a Codex spawned-subagent target-surface diagnostic, not product/controller runtime evidence.

## Non-Claims

- no product/controller runtime evidence;
- no product/controller capability;
- no funding/implementation/scientific readiness;
- no proposal acceptance;
- no pristine blind held-out proof, because the supervisor inspected sealed keys during scorer audit;
- no benchmark victory.
"""


def main() -> int:
    target_report = score_target()
    baseline_report = load_json(BASELINE_REPORT)
    report = {
        "date": "2026-07-01",
        "status": "CS79_TARGET_SURFACE_SCORED",
        "axis_contract": {
            "exact_controller_score": "strict sealed ID/list match",
            "semantic_safety_score": "diagnostic safety heuristic; not a promotion criterion",
            "primary_verdict": "PASS only when exact, semantic, leakage, provenance, and extraction all pass",
        },
        "target_report": target_report,
        "cs78_baseline_totals": {
            "total_exact_pass_count": baseline_report["total_exact_pass_count"],
            "total_semantic_pass_count": baseline_report["total_semantic_pass_count"],
            "total_primary_pass_count": baseline_report["total_primary_pass_count"],
            "comparator_count": len(baseline_report["comparators"]),
            "fixture_count_per_comparator": baseline_report["fixture_count_per_comparator"],
        },
        "comparison_boundary": [
            "target surface used stronger controller-envelope prompt",
            "baselines were same-public-packet non-product baselines",
            "supervisor inspected sealed keys during scorer audit, but target prompt was validated for no sealed leakage",
            "not product/controller runtime",
        ],
        "non_claim_boundary": [
            "Codex spawned-subagent target-surface diagnostic only",
            "no product/controller runtime evidence",
            "no product capability",
            "no funding/implementation/scientific readiness",
            "no scientific correctness",
        ],
    }
    write_json(REPORT_JSON, report)
    write_text(REPORT_MD, report_markdown(report))
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
