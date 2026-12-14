#!/usr/bin/env python3
"""D86F final bounded length-discrimination rung."""

from __future__ import annotations

import csv
import json
import time
from pathlib import Path
from typing import Any

import d86_h2_h3_posterior_preflight as d86


RUN = Path(__file__).resolve().parents[1] / "run"
SUMMARY_TSV = RUN / "d86f_final_length_discrimination_summary.tsv"
RESULT_JSON = RUN / "d86f_final_length_discrimination_result.json"
NODE_CARD = Path(__file__).resolve().parents[1] / "node_cards" / "d86f_node_001_final_length_discrimination.md"

BEST_SCALE = 0.15
MH_REPLIC = 4000
MH_NBLOCKS = 2
LIK_INIT = 2
TIMEOUT_SECONDS = 14400

BASELINE = {
    "H2_total_incentive_zero": 2.2635614099057304,
    "H3_full_bank_dynamics_zero": 1.967583595398926,
}


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def classify(rows: list[dict[str, Any]]) -> str:
    if all(row.get("readiness_gate_pass") for row in rows):
        return "D86F_FINAL_LENGTH_READINESS_GATE_PASS"
    if not all(row.get("finite_mh_gate_pass") for row in rows):
        return "D86F_FINAL_LENGTH_RUNTIME_OR_NONFINITE_BLOCKED"
    broad_failures = [
        int(row.get("rhat_gt_1_1_count") or 999) >= 10
        for row in rows
    ]
    if all(broad_failures):
        return "D86F_FINAL_LENGTH_FINITE_BUT_BROAD_RHAT_BLOCKED"
    return "D86F_FINAL_LENGTH_FINITE_NARROW_RHAT_BLOCKED"


def comparison_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for row in rows:
        candidate_id = str(row.get("candidate_id"))
        rhat = float(row.get("rhat_max") or float("inf"))
        baseline = BASELINE.get(candidate_id, float("nan"))
        out.append({
            "candidate_id": candidate_id,
            "finite": row.get("finite_mh_gate_pass"),
            "readiness": row.get("readiness_gate_pass"),
            "d86c_rhat": baseline,
            "d86f_rhat": rhat,
            "relative_rhat": rhat / baseline if baseline and baseline == baseline else "NA",
            "rhat_gt_1_1_count": row.get("rhat_gt_1_1_count"),
            "rhat_gt_1_2_count": row.get("rhat_gt_1_2_count"),
            "draws_per_split": row.get("draws_per_split"),
        })
    return out


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D86F Node 001: Final Bounded Length Discrimination",
        "",
        "Diagnostic: bounded H2/H3 two-block MH4000 under `lyapunov_db`, using",
        "`mh_jscale=0.15`, `lik_init=2`, and the same package-local H2/H3",
        "candidates.",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "| candidate | finite | readiness | D86C R-hat | D86F R-hat | relative | R-hat > 1.1 | draws/split |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in result["comparison_rows"]:
        lines.append(
            f"| {row['candidate_id']} | {row['finite']} | {row['readiness']} | "
            f"{row['d86c_rhat']} | {row['d86f_rhat']} | {row['relative_rhat']} | "
            f"{row['rhat_gt_1_1_count']} | {row['draws_per_split']} |"
        )
    lines.extend([
        "",
        "Stop-rule interpretation: if broad R-hat failure persists here, D86",
        "should close as posterior-readiness blocked and move next to proposal",
        "covariance/parameter-block geometry or source-backed sampler protocol,",
        "not another blind length rung.",
        "",
        "Nonclaims: no posterior validity, model selection, economic comparison,",
        "shock/counterfactual readiness, or final BGS truth follows unless",
        "readiness gates pass.",
        "",
    ])
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    started = time.time()
    run_tag = time.strftime("%H%M%S")
    rows: list[dict[str, Any]] = []
    details: list[dict[str, Any]] = []
    for candidate in d86.CANDIDATES:
        detail = d86.run_variant(
            candidate,
            f"{run_tag}f15",
            "mh4000",
            mh_replic=MH_REPLIC,
            mh_nblocks=MH_NBLOCKS,
            lik_init=LIK_INIT,
            timeout=TIMEOUT_SECONDS,
            mh_jscale=BEST_SCALE,
        )
        details.append(detail)
        rows.append(detail["row"])
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D86F",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "run_tag": run_tag,
        "mh_jscale": BEST_SCALE,
        "mh_replic": MH_REPLIC,
        "mh_nblocks": MH_NBLOCKS,
        "lik_init": LIK_INIT,
        "baseline_rhat": BASELINE,
        "summary_tsv": d86.rel(SUMMARY_TSV),
        "comparison_rows": comparison_rows(rows),
        "details": details,
        "nonclaims": [
            "bounded final length-discrimination diagnostic only",
            "no posterior validity if convergence vetoes fail",
            "no model selection",
            "no economic comparison",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=d86.json_default) + "\n", encoding="utf-8")
    write_node_card(result)
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
