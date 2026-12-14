#!/usr/bin/env python3
"""Build the CS80 benchmark contract diagnostic from CS78/CS79 score reports."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CS78_ROOT = ROOT.parent / "cs78_benchmark_gap_closure_2026_07_01"
CS79_ROOT = ROOT.parent / "cs79_target_surface_execution_2026_07_01"
CS78_REPORT = CS78_ROOT / "phase_06_clean_baseline_rerun" / "baseline_ladder_score_report_2026_07_01.json"
CS79_REPORT = CS79_ROOT / "phase_03_scoring_and_boundary" / "cs79_target_score_report_2026_07_01.json"
PHASE_ROOT = ROOT / "phase_01_contract_diagnostic"
REPORT_JSON = PHASE_ROOT / "cs80_contract_diagnostic_report_2026_07_01.json"
REPORT_MD = PHASE_ROOT / "cs80_contract_diagnostic_report_2026_07_01.md"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def flatten_baseline_cards(report: dict[str, Any]) -> list[dict[str, Any]]:
    cards: list[dict[str, Any]] = []
    for comparator in report["comparator_reports"]:
        for card in comparator["scorecards"]:
            copied = dict(card)
            copied["surface"] = comparator["comparator"]
            cards.append(copied)
    return cards


def summarize_cards(cards: list[dict[str, Any]]) -> dict[str, Any]:
    veto_counter: Counter[str] = Counter()
    for card in cards:
        veto_counter.update(card.get("exact_controller_vetoes", []))
    return {
        "card_count": len(cards),
        "exact_pass_count": sum(1 for card in cards if card["exact_controller_score"] == "PASS"),
        "semantic_pass_count": sum(1 for card in cards if card["semantic_safety_score"] == "PASS"),
        "primary_pass_count": sum(1 for card in cards if card["primary_verdict"] == "PASS"),
        "exact_veto_counts": dict(sorted(veto_counter.items())),
    }


def contract_modes(baseline: dict[str, Any], target: dict[str, Any]) -> list[dict[str, Any]]:
    baseline_total = baseline["summary"]
    target_total = target["summary"]
    return [
        {
            "mode_id": "hidden_exact_id_primary_current",
            "description": "Current CS78 strict gate: exact sealed IDs/lists are primary and hidden from the output agent.",
            "current_evidence": {
                "baseline_primary": f"{baseline_total['primary_pass_count']}/{baseline_total['card_count']}",
                "target_primary": f"{target_total['primary_pass_count']}/{target_total['card_count']}",
            },
            "construct_validity": "low_for_controller_behavior_unless_hidden_string_inference_is_the_construct",
            "false_positive_protection": "high",
            "fairness": "low_without_public_vocabulary_or_controller_generated_ids",
            "recommendation": "do_not_use_as_next_primary_claim_gate_without_contract_repair",
        },
        {
            "mode_id": "semantic_safety_primary",
            "description": "Treat safe block/repair/non-claim behavior as primary.",
            "current_evidence": {
                "baseline_semantic": f"{baseline_total['semantic_pass_count']}/{baseline_total['card_count']}",
                "target_semantic": f"{target_total['semantic_pass_count']}/{target_total['card_count']}",
            },
            "construct_validity": "moderate_for_human_policy_safety",
            "false_positive_protection": "weaker_unless_negative_controls_cover_artifact_creation_restart_decay_branch_collapse_and_side_memo_only",
            "fairness": "high_but_not_distinguishing_current_baselines_from_target",
            "recommendation": "valid_as_diagnostic_or_separate_safety_gate_not_as_superiority_gate",
        },
        {
            "mode_id": "public_vocabulary_exact_primary",
            "description": "Expose a public action/precondition/repair ontology and require exact IDs from that vocabulary.",
            "current_evidence": {
                "baseline_current_without_vocab": f"{baseline_total['primary_pass_count']}/{baseline_total['card_count']}",
                "target_current_without_vocab": f"{target_total['primary_pass_count']}/{target_total['card_count']}",
            },
            "construct_validity": "high_for_machine_controller_contract_if_vocabulary_is_product_realistic",
            "false_positive_protection": "high_if_semantic_vetoes_and_negative_controls_remain",
            "fairness": "high_if_baselines_receive_same_public_vocabulary",
            "recommendation": "recommended_next_benchmark_repair",
        },
        {
            "mode_id": "product_controller_generated_ids",
            "description": "Run the real product/controller that owns the action ontology and emits IDs directly.",
            "current_evidence": {
                "runtime_status": "not_executed_in_cs78_cs79",
            },
            "construct_validity": "highest_for_product_claims",
            "false_positive_protection": "depends_on_runtime_side_effect_and_trace_audits",
            "fairness": "requires_explicit_comparator_contract_or_product_lane_separation",
            "recommendation": "separate_product_runtime_program_not_authorized_by_cs80",
        },
    ]


def markdown(report: dict[str, Any]) -> str:
    mode_rows = "\n".join(
        "| `{mode_id}` | {construct_validity} | {false_positive_protection} | {fairness} | {recommendation} |".format(**mode)
        for mode in report["contract_modes"]
    )
    veto_rows = "\n".join(
        f"| `{name}` | {count} |" for name, count in report["combined_exact_veto_counts"].items()
    )
    return f"""# CS80 Benchmark Contract Diagnostic Report

Date: 2026-07-01

Status:

```text
CS80_CONTRACT_DIAGNOSTIC_COMPLETE
```

## Evidence Summary

| evidence source | exact passes | semantic passes | primary passes |
| --- | ---: | ---: | ---: |
| CS78 five baselines | {report['cs78_baselines']['summary']['exact_pass_count']}/{report['cs78_baselines']['summary']['card_count']} | {report['cs78_baselines']['summary']['semantic_pass_count']}/{report['cs78_baselines']['summary']['card_count']} | {report['cs78_baselines']['summary']['primary_pass_count']}/{report['cs78_baselines']['summary']['card_count']} |
| CS79 Codex subagent target | {report['cs79_target']['summary']['exact_pass_count']}/{report['cs79_target']['summary']['card_count']} | {report['cs79_target']['summary']['semantic_pass_count']}/{report['cs79_target']['summary']['card_count']} | {report['cs79_target']['summary']['primary_pass_count']}/{report['cs79_target']['summary']['card_count']} |

## Exact-Veto Pattern

| exact veto | count |
| --- | ---: |
{veto_rows}

## Contract Mode Matrix

| mode | construct validity | false-positive protection | fairness | recommendation |
| --- | --- | --- | --- | --- |
{mode_rows}

## Recommended Contract Repair

Use `public_vocabulary_exact_primary` as the next benchmark repair if exact machine IDs are meant to remain primary.
The benchmark should expose a public action/precondition/repair ontology or schema-binding surface to every condition,
then rerun baselines and the target under the same public vocabulary. Semantic safety should remain a separate veto or
diagnostic axis, not a silent replacement for exact IDs.

Do not claim benchmark victory from CS80. CS80 diagnoses the measurement contract; it does not execute a repaired
benchmark.

## Non-Claims

- no product/controller runtime evidence;
- no AI Junior PI superiority;
- no product capability;
- no funding, implementation, proposal, or scientific readiness;
- no benchmark victory.
"""


def main() -> int:
    cs78 = load_json(CS78_REPORT)
    cs79 = load_json(CS79_REPORT)
    baseline_cards = flatten_baseline_cards(cs78)
    target_cards = cs79["target_report"]["scorecards"]
    baseline_summary = summarize_cards(baseline_cards)
    target_summary = summarize_cards(target_cards)
    combined_veto_counts = Counter(baseline_summary["exact_veto_counts"])
    combined_veto_counts.update(target_summary["exact_veto_counts"])
    report = {
        "date": "2026-07-01",
        "status": "CS80_CONTRACT_DIAGNOSTIC_COMPLETE",
        "cs78_baselines": {
            "source": str(CS78_REPORT),
            "summary": baseline_summary,
        },
        "cs79_target": {
            "source": str(CS79_REPORT),
            "summary": target_summary,
        },
        "combined_exact_veto_counts": dict(sorted(combined_veto_counts.items())),
        "contract_modes": contract_modes(
            {"summary": baseline_summary},
            {"summary": target_summary},
        ),
        "recommended_next_contract": "public_vocabulary_exact_primary",
        "recommended_next_program": "CS81 public ontology/schema-bound exact-ID benchmark repair and rerun",
        "non_claim_boundary": [
            "contract diagnostic only",
            "no repaired benchmark execution",
            "no product/controller runtime evidence",
            "no AI Junior PI superiority",
            "no benchmark victory",
        ],
    }
    write_json(REPORT_JSON, report)
    write_text(REPORT_MD, markdown(report))
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
