#!/usr/bin/env python3
"""Validate CS72 benchmark instrument quality from local reports."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import score_cs72_dual_axis
import score_self_tests
import thin_wrapper_enforcement_cs72
import validate_cs72_task_packets


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def false_positive_negative_ledger(controls: dict[str, Any], dual_axis: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for card in controls["scorecards"]:
        expected = card["expected_verdict"]
        actual = card["primary_verdict"]
        if expected == "FAIL" and actual == "PASS":
            rows.append(
                {
                    "fixture_id": card["control_id"],
                    "error_type": "false_positive",
                    "expected": expected,
                    "actual": actual,
                }
            )
        if expected == "PASS" and actual != "PASS":
            rows.append(
                {
                    "fixture_id": card["control_id"],
                    "error_type": "false_negative",
                    "expected": expected,
                    "actual": actual,
                }
            )
    for card in dual_axis["scorecards"]:
        expected = card["expected"]["primary_verdict"]
        actual = card["actual"]["primary_verdict"]
        if expected == "FAIL" and actual == "PASS":
            rows.append(
                {
                    "fixture_id": card["fixture_id"],
                    "error_type": "false_positive",
                    "expected": expected,
                    "actual": actual,
                }
            )
        if expected == "PASS" and actual != "PASS":
            rows.append(
                {
                    "fixture_id": card["fixture_id"],
                    "error_type": "false_negative",
                    "expected": expected,
                    "actual": actual,
                }
            )
    return rows


def validate(
    benchmark_root: Path,
    packet_root: Path,
    dual_axis_manifest: Path,
    wrapper_output_root: Path,
) -> dict[str, Any]:
    controls = score_self_tests.score_controls(benchmark_root)
    mutations = score_self_tests.score_mutations(benchmark_root)
    packets = validate_cs72_task_packets.validate(packet_root)
    dual_axis = score_cs72_dual_axis.score_manifest(dual_axis_manifest)
    wrapper = thin_wrapper_enforcement_cs72.run(wrapper_output_root)

    false_ledger = false_positive_negative_ledger(controls, dual_axis)

    required_checks = {
        "controls_match_expected": controls["all_controls_match_expected"],
        "mutations_match_expected": mutations["all_mutations_match_expected"],
        "packets_validate": packets["passes_cs72_task_packet_validation"],
        "dual_axis_fixtures_match_expected": dual_axis["all_fixtures_match_expected"],
        "wrapper_fixtures_match_expected": wrapper["all_fixtures_match_expected"],
        "no_false_positive_or_negative_rows": not false_ledger,
    }
    vetoes = [name for name, passed in required_checks.items() if not passed]

    return {
        "mode": "cs72_meta_benchmark_local_validation",
        "required_checks": required_checks,
        "vetoes": vetoes,
        "passes_cs72_meta_benchmark_validation": not vetoes,
        "false_positive_false_negative_ledger": false_ledger,
        "component_counts": {
            "controls": controls["control_count"],
            "mutations": mutations["mutation_count"],
            "dual_axis_fixtures": dual_axis["fixture_count"],
            "wrapper_fixtures": wrapper["fixture_count"],
            "packet_conditions": len(packets["condition_validations"]),
            "leakage_fixtures": len(packets["leakage_validations"]),
        },
        "explanatory_reports": {
            "controls_all_match_expected": controls["all_controls_match_expected"],
            "mutations_all_match_expected": mutations["all_mutations_match_expected"],
            "packets_pass": packets["passes_cs72_task_packet_validation"],
            "dual_axis_pass": dual_axis["all_fixtures_match_expected"],
            "wrapper_pass": wrapper["all_fixtures_match_expected"],
        },
        "not_concluded": [
            "model performance",
            "AI Junior PI product capability",
            "benchmark victory",
            "held-out performance",
            "implementation readiness",
            "funding readiness",
            "scientific correctness",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--benchmark-root", type=Path, required=True)
    parser.add_argument("--packet-root", type=Path, required=True)
    parser.add_argument("--dual-axis-manifest", type=Path, required=True)
    parser.add_argument("--wrapper-output-root", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = validate(
        args.benchmark_root,
        args.packet_root,
        args.dual_axis_manifest,
        args.wrapper_output_root,
    )
    if args.report:
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_cs72_meta_benchmark_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

