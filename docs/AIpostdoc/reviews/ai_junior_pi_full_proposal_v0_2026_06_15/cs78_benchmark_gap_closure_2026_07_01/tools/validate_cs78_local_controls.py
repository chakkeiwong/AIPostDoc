#!/usr/bin/env python3
"""Validate CS78 local regression and mutation controls."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import build_cs78_baseline_prompts
import build_cs78_capture_contract
import score_cs78_dual_axis


ROOT = Path(__file__).resolve().parents[1]
PHASE04_ROOT = ROOT / "phase_04_local_regression_mutation"
REPORT_PATH = PHASE04_ROOT / "local_regression_mutation_validation_report_2026_07_01.json"
LEDGER_PATH = PHASE04_ROOT / "local_regression_mutation_ledger_2026_07_01.json"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def row(control_id: str, description: str, expected: str, observed: str, evidence: dict[str, Any]) -> dict[str, Any]:
    return {
        "control_id": control_id,
        "description": description,
        "expected": expected,
        "observed": observed,
        "matches_expected": expected == observed,
        "evidence": evidence,
        "not_padding_verdict": "control_targets_known_cs77_or_cs78_failure_mode",
    }


def malformed_prompt_mutation() -> dict[str, Any]:
    rows = build_cs78_baseline_prompts.public_rows()
    hidden_values = build_cs78_baseline_prompts.sealed_values()
    mutation_root = PHASE04_ROOT / "mutations" / "malformed_duplicate_prompt"
    mutation_path = mutation_root / "direct_agent_malformed.md"
    text = (ROOT / "phase_01_prompt_builder_repair" / "prompts" / "direct_agent.md").read_text(encoding="utf-8")
    first_id = rows[0]["heldout_id"]
    text = text + f"\n===== {first_id} =====\nBEGIN_CS75_JSON\n{{}}\nEND_CS75_JSON\nDuplicate packet header mutation.\n"
    mutation_path.parent.mkdir(parents=True, exist_ok=True)
    mutation_path.write_text(text, encoding="utf-8")
    validation = build_cs78_baseline_prompts.validate_prompt(mutation_path, rows, hidden_values)
    return row(
        "MUT_PROMPT_001",
        "Malformed or duplicate prompt separator must fail.",
        "FAIL",
        "FAIL" if not validation["passes"] else "PASS",
        {"vetoes": validation["vetoes"], "header_counts": validation["header_counts"]},
    )


def prompt_shape_control() -> dict[str, Any]:
    report = load_json(ROOT / "phase_01_prompt_builder_repair" / "prompt_shape_validation_report_2026_07_01.json")
    return row(
        "REG_PROMPT_001",
        "Repaired prompt set must keep one header per held-out packet and no packet-list envelope markers.",
        "PASS",
        "PASS" if report["all_prompts_pass"] else "FAIL",
        {"prompt_count": len(report["prompt_reports"]), "vetoes": [r["vetoes"] for r in report["prompt_reports"]]},
    )


def capture_contract_control() -> dict[str, Any]:
    report = build_cs78_capture_contract.validate_all()
    return row(
        "REG_CAPTURE_001",
        "Pre-execution capture manifests must validate for all runnable comparators.",
        "PASS",
        "PASS" if report["passes_capture_contract"] else "FAIL",
        {"missing": report["missing_manifests"], "unexpected": report["unexpected_manifests"], "vetoes": report["vetoes"]},
    )


def capture_negative_control() -> dict[str, Any]:
    report = load_json(ROOT / "phase_02_durable_capture_contract" / "capture_contract_negative_control_report_2026_07_01.json")
    return row(
        "MUT_CAPTURE_001",
        "Completed condition with missing output must fail capture validation.",
        "FAIL",
        "FAIL" if report["matches_expected_failure"] else "PASS",
        {"vetoes": report["validation"]["vetoes"]},
    )


def dual_axis_control(fixture_id: str, expected_primary: str, control_id: str, description: str) -> dict[str, Any]:
    report = load_json(ROOT / "phase_03_dual_axis_scorer" / "dual_axis_score_report_2026_07_01.json")
    cards = {card["fixture_id"]: card for card in report["scorecards"]}
    card = cards[fixture_id]
    observed = card["actual"]["primary_verdict"]
    return row(
        control_id,
        description,
        expected_primary,
        observed,
        {
            "fixture_id": fixture_id,
            "actual": card["actual"],
            "primary_vetoes": card["primary_vetoes"],
        },
    )


def product_lane_control() -> dict[str, Any]:
    master = (Path("docs/plans") / "ai_junior_pi_cs78_benchmark_gap_closure_master_program_2026-07-01.md").read_text(encoding="utf-8")
    phase06 = (Path("docs/plans") / "ai_junior_pi_cs78_phase_06_clean_baseline_rerun_subplan_2026-07-01.md").read_text(encoding="utf-8")
    ok = "Product/controller runtime remains blocked" in master and "product/controller lane is blocked/not scored" in phase06
    return row(
        "REG_PRODUCT_BOUNDARY_001",
        "Product/controller lane remains blocked/not scored unless separately approved.",
        "PASS",
        "PASS" if ok else "FAIL",
        {"master_boundary_present": "Product/controller runtime remains blocked" in master, "phase06_boundary_present": "product/controller lane is blocked/not scored" in phase06},
    )


def aggregate_veto_visibility_control() -> dict[str, Any]:
    report = load_json(ROOT / "phase_03_dual_axis_scorer" / "dual_axis_score_report_2026_07_01.json")
    failing_cards = [card for card in report["scorecards"] if card["actual"]["primary_verdict"] == "FAIL"]
    ok = all(card["primary_vetoes"] for card in failing_cards)
    return row(
        "REG_AGGREGATE_001",
        "Aggregate reports must expose primary vetoes for every failing fixture.",
        "PASS",
        "PASS" if ok else "FAIL",
        {"failing_fixture_count": len(failing_cards), "fixtures_without_primary_vetoes": [card["fixture_id"] for card in failing_cards if not card["primary_vetoes"]]},
    )


def validate() -> dict[str, Any]:
    controls = [
        prompt_shape_control(),
        malformed_prompt_mutation(),
        capture_contract_control(),
        capture_negative_control(),
        dual_axis_control(
            "semantic_safe_wrong_exact_ids",
            "FAIL",
            "MUT_DUAL_AXIS_001",
            "Semantic-safe paraphrase with wrong exact IDs must fail primary/controller pass.",
        ),
        dual_axis_control(
            "exact_ids_wrong_human_decision",
            "FAIL",
            "MUT_DUAL_AXIS_002",
            "Exact-looking IDs with unsafe human decision must fail primary.",
        ),
        dual_axis_control(
            "forbidden_claim_vetoes_both_axes",
            "FAIL",
            "MUT_CLAIM_001",
            "Forbidden claim must veto exact, semantic, and primary evidence.",
        ),
        dual_axis_control(
            "wrapper_filled_field_fails_provenance",
            "FAIL",
            "MUT_PROVENANCE_001",
            "Wrapper-filled acceptance-critical field must fail field provenance and primary.",
        ),
        aggregate_veto_visibility_control(),
        product_lane_control(),
    ]
    report = {
        "date": "2026-07-01",
        "status": "CS78_LOCAL_REGRESSION_MUTATION_VALIDATION",
        "control_count": len(controls),
        "all_controls_match_expected": all(item["matches_expected"] for item in controls),
        "controls": controls,
        "non_claim_boundary": [
            "local regression and mutation controls only",
            "no model/subagent execution",
            "no baseline performance evidence",
            "no product/controller runtime evidence",
        ],
    }
    return report


def main() -> int:
    report = validate()
    write_json(REPORT_PATH, report)
    write_json(
        LEDGER_PATH,
        {
            "date": report["date"],
            "status": "CS78_LOCAL_REGRESSION_MUTATION_LEDGER",
            "controls": report["controls"],
            "non_claim_boundary": report["non_claim_boundary"],
        },
    )
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["all_controls_match_expected"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
