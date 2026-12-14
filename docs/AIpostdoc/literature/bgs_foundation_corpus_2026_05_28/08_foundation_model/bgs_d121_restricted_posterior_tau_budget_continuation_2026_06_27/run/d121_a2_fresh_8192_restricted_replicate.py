#!/usr/bin/env python3
"""D121-A2 fresh 8192-step restricted posterior replicate.

This is a package-local wrapper around the D119 restricted-lane runner. It
redirects outputs into the D121 package so D119 evidence is not overwritten.
"""

from __future__ import annotations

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
    spec = importlib.util.spec_from_file_location("d121_a2_d119_runner", D119_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D119 runner from {D119_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d121_a2_d119_runner"] = module
    spec.loader.exec_module(module)
    return module


def main() -> None:
    d119 = load_d119()

    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    d119.PKG = PKG
    d119.RUN = RUN
    d119.OUTPUT = OUTPUT
    d119.NODE_CARDS = NODE_CARDS
    d119.RESULT_JSON = RUN / "d121_a2_fresh_8192_restricted_replicate_result.json"
    d119.REPLICATE_TSV = RUN / "d121_a2_fresh_8192_replicate_summary.tsv"
    d119.PARAM_TSV = RUN / "d121_a2_fresh_8192_parameter_summary.tsv"
    d119.WATCHED_TSV = RUN / "d121_a2_fresh_8192_watched_spread_summary.tsv"
    d119.POOLED_TSV = RUN / "d121_a2_fresh_8192_pooled_parameter_summary.tsv"
    d119.NODE_CARD = NODE_CARDS / "d121_node_a2_fresh_8192_restricted_replicate.md"

    if len(sys.argv) == 1:
        sys.argv.extend(["--walkers", "64", "--steps", "8192", "--seeds", "12121"])
    d119.main()

    result_path = d119.RESULT_JSON
    if result_path.exists():
        result = json.loads(result_path.read_text(encoding="utf-8"))
        result["phase"] = "D121-A2"
        result["objective"] = "first fresh 8192-step restricted fixed-low lamb_cbl replicate after D121-A1 forecast"
        result["d121_interpretation"] = (
            "This is one long independent restricted-lane replicate. It can nominate "
            "a second independent 8192 replicate, but it cannot by itself certify "
            "the two-replicate restricted-candidate report gate."
        )
        decision = result.get("decision", {})
        first_replicate_reportable = all(
            bool(decision.get(key))
            for key in ["finite_moving", "acceptance_ok", "tau_reportable", "logprob_neighborhood_ok"]
        )
        first_replicate_strong = all(
            bool(decision.get(key))
            for key in ["finite_moving", "acceptance_ok", "tau_strong", "logprob_neighborhood_ok"]
        )
        result["d121_first_replicate_decision"] = {
            "first_replicate_reportable": first_replicate_reportable,
            "first_replicate_strong": first_replicate_strong,
            "watched_spread_ignored_for_single_replicate": len(result.get("replicate_summaries", [])) == 1,
            "second_independent_replicate_required": True,
        }
        if first_replicate_strong:
            result["verdict"] = "D121_A2_FIRST_8192_REPLICATE_STRONG_PASS_SECOND_REPLICATE_REQUIRED"
            result["next_frontier"] = "D121_A3_SECOND_FRESH_8192_RESTRICTED_REPLICATE"
        elif first_replicate_reportable:
            result["verdict"] = "D121_A2_FIRST_8192_REPLICATE_REPORTABLE_PASS_SECOND_REPLICATE_REQUIRED"
            result["next_frontier"] = "D121_A3_SECOND_FRESH_8192_RESTRICTED_REPLICATE"
        else:
            result["verdict"] = "D121_A2_FIRST_8192_REPLICATE_BLOCKED"
            result["next_frontier"] = "D121_A2_LOCALIZE_8192_FAILED_DIAGNOSTIC"
        result_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
