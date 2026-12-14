#!/usr/bin/env python3
"""D122 dedicated long restricted posterior replicate wrapper."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D119_RUNNER = FOUNDATION / "bgs_d119_restricted_fixed_low_lambcbl_longer_posterior_protocol_2026_06_27/run/d119_restricted_fixed_low_lambcbl_longer_posterior_protocol.py"


def load_d119():
    spec = importlib.util.spec_from_file_location("d122_d119_runner", D119_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D119 runner from {D119_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d122_d119_runner"] = module
    spec.loader.exec_module(module)
    return module


def classify_result(path: Path, *, expected_replicates: int) -> None:
    if not path.exists():
        return
    result = json.loads(path.read_text(encoding="utf-8"))
    result["phase"] = "D122"
    result["objective"] = "dedicated fresh 8192-step restricted fixed-low lamb_cbl posterior replicate protocol"
    result["d122_interpretation"] = (
        "One completed long replicate can nominate the second independent long "
        "replicate. Two compatible completed long replicates are required before "
        "a restricted posterior report-gate claim."
    )
    replicate_count = len(result.get("replicate_summaries", []))
    decision = result.get("decision", {})
    if replicate_count < expected_replicates:
        result["d122_replicate_count_warning"] = {
            "expected_replicates": expected_replicates,
            "actual_replicates": replicate_count,
        }
    first_or_all_reportable = all(
        bool(decision.get(key))
        for key in ["finite_moving", "acceptance_ok", "tau_reportable", "logprob_neighborhood_ok"]
    )
    first_or_all_strong = all(
        bool(decision.get(key))
        for key in ["finite_moving", "acceptance_ok", "tau_strong", "logprob_neighborhood_ok"]
    )
    spread_required = replicate_count >= 2
    spread_ok_or_not_required = bool(decision.get("watched_spread_ok")) if spread_required else True
    result["d122_long_replicate_decision"] = {
        "replicate_count": replicate_count,
        "reportable_without_spread_if_single": first_or_all_reportable,
        "strong_without_spread_if_single": first_or_all_strong,
        "spread_required": spread_required,
        "spread_ok_or_not_required": spread_ok_or_not_required,
        "two_replicate_gate_pass": replicate_count >= 2 and first_or_all_reportable and spread_ok_or_not_required,
        "second_independent_replicate_required": replicate_count == 1 and first_or_all_reportable,
    }
    if replicate_count >= 2 and first_or_all_strong and spread_ok_or_not_required:
        result["verdict"] = "D122_TWO_REPLICATE_RESTRICTED_POSTERIOR_STRONG_PASS_PENDING_REPORT_REVIEW"
        result["next_frontier"] = "D122_RESTRICTED_CANDIDATE_REPORT_GATE_REVIEW"
    elif replicate_count >= 2 and first_or_all_reportable and spread_ok_or_not_required:
        result["verdict"] = "D122_TWO_REPLICATE_RESTRICTED_POSTERIOR_REPORTABLE_PASS_WITH_LIMITS"
        result["next_frontier"] = "D122_RESTRICTED_CANDIDATE_REPORT_WITH_LIMITS"
    elif replicate_count == 1 and first_or_all_strong:
        result["verdict"] = "D122_FIRST_LONG_REPLICATE_STRONG_PASS_SECOND_REPLICATE_REQUIRED"
        result["next_frontier"] = "D122_SECOND_LONG_REPLICATE"
    elif replicate_count == 1 and first_or_all_reportable:
        result["verdict"] = "D122_FIRST_LONG_REPLICATE_REPORTABLE_PASS_SECOND_REPLICATE_REQUIRED"
        result["next_frontier"] = "D122_SECOND_LONG_REPLICATE"
    else:
        result["verdict"] = "D122_LONG_REPLICATE_BLOCKED"
        result["next_frontier"] = "D122_LOCALIZE_LONG_REPLICATE_FAILED_DIAGNOSTIC"
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--walkers", type=int, default=64)
    parser.add_argument("--steps", type=int, default=8192)
    parser.add_argument("--seeds", default="12211")
    parser.add_argument("--label", default="d122_a1_first_8192")
    args = parser.parse_args()

    d119 = load_d119()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    d119.PKG = PKG
    d119.RUN = RUN
    d119.OUTPUT = OUTPUT
    d119.NODE_CARDS = NODE_CARDS
    d119.RESULT_JSON = RUN / f"{args.label}_result.json"
    d119.REPLICATE_TSV = RUN / f"{args.label}_replicate_summary.tsv"
    d119.PARAM_TSV = RUN / f"{args.label}_parameter_summary.tsv"
    d119.WATCHED_TSV = RUN / f"{args.label}_watched_spread_summary.tsv"
    d119.POOLED_TSV = RUN / f"{args.label}_pooled_parameter_summary.tsv"
    d119.NODE_CARD = NODE_CARDS / f"{args.label}.md"

    sys.argv = [
        sys.argv[0],
        "--walkers",
        str(args.walkers),
        "--steps",
        str(args.steps),
        "--seeds",
        args.seeds,
    ]
    d119.main()
    classify_result(d119.RESULT_JSON, expected_replicates=len([item for item in args.seeds.split(",") if item.strip()]))


if __name__ == "__main__":
    main()
