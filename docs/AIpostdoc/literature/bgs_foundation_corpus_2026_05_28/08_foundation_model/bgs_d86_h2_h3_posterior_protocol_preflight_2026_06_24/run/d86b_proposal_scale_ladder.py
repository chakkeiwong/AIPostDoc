#!/usr/bin/env python3
"""D86B bounded proposal-scale ladder after D86 high-acceptance R-hat block."""

from __future__ import annotations

import csv
import json
import time
from pathlib import Path
from typing import Any

import d86_h2_h3_posterior_preflight as d86


RUN = Path(__file__).resolve().parents[1] / "run"
SUMMARY_TSV = RUN / "d86b_proposal_scale_ladder_summary.tsv"
RESULT_JSON = RUN / "d86b_proposal_scale_ladder_result.json"
NODE_CARD = Path(__file__).resolve().parents[1] / "node_cards" / "d86b_node_001_proposal_scale_ladder.md"

SCALES = [0.15, 0.25, 0.40]


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def classify(rows: list[dict[str, Any]]) -> str:
    if any(row.get("readiness_gate_pass") for row in rows):
        passed_scales = {
            float(row["mh_jscale"])
            for row in rows
            if row.get("readiness_gate_pass")
        }
        for scale in passed_scales:
            if all(
                row.get("readiness_gate_pass")
                for row in rows
                if float(row["mh_jscale"]) == scale
            ):
                return "D86B_COMMON_SCALE_READINESS_GATE_PASS"
        return "D86B_PARTIAL_SCALE_READINESS_GATE_PASS"
    if all(row.get("finite_mh_gate_pass") for row in rows):
        return "D86B_SCALE_LADDER_FINITE_BUT_RHAT_BLOCKED"
    return "D86B_SCALE_LADDER_RUNTIME_OR_NONFINITE_BLOCKED"


def best_by_scale(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for scale in SCALES:
        scale_rows = [row for row in rows if abs(float(row["mh_jscale"]) - scale) < 1e-12]
        out.append({
            "scale": scale,
            "all_finite": all(row.get("finite_mh_gate_pass") for row in scale_rows),
            "max_rhat_by_candidate": "; ".join(
                f"{row['candidate_id']}={row.get('rhat_max')}"
                for row in scale_rows
            ),
            "max_rhat_over_scale": max(float(row.get("rhat_max") or float("inf")) for row in scale_rows),
            "rhat_gt_1_1_counts": "; ".join(
                f"{row['candidate_id']}={row.get('rhat_gt_1_1_count')}"
                for row in scale_rows
            ),
        })
    return out


def write_node_card(result: dict[str, Any]) -> None:
    rows = result["best_by_scale"]
    lines = [
        "# D86B Node 001: Proposal-Scale Ladder",
        "",
        "Hypothesis: D86 `mh_jscale=0.05` produced finite chains but very high",
        "acceptance and bad split R-hat because the random-walk proposal scale was",
        "too small.",
        "",
        "Diagnostic: bounded H2/H3 two-block MH400 ladder under `lyapunov_db` with",
        "`mh_jscale` values 0.15, 0.25, and 0.40.",
        "",
        "Criterion: common scale for both H2/H3 must keep finite artifacts and either",
        "pass split R-hat <= 1.1 or materially improve max R-hat without runtime",
        "failure.",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "| scale | finite | max R-hat by candidate | max over scale | R-hat > 1.1 counts |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for row in rows:
        lines.append(
            f"| {row['scale']} | {row['all_finite']} | {row['max_rhat_by_candidate']} | "
            f"{row['max_rhat_over_scale']} | {row['rhat_gt_1_1_counts']} |"
        )
    lines.extend([
        "",
        "Nonclaims: no posterior validity, model selection, economic comparison,",
        "shock/counterfactual readiness, or final BGS truth follows from this",
        "bounded tuning ladder.",
        "",
    ])
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    started = time.time()
    run_tag = time.strftime("%H%M%S")
    rows: list[dict[str, Any]] = []
    details: list[dict[str, Any]] = []
    for scale in SCALES:
        scale_tag = f"{run_tag}s{int(scale * 100):02d}"
        for candidate in d86.CANDIDATES:
            detail = d86.run_variant(
                candidate,
                scale_tag,
                "mh400",
                mh_replic=400,
                mh_nblocks=2,
                lik_init=2,
                timeout=2400,
                mh_jscale=scale,
            )
            details.append(detail)
            rows.append(detail["row"])
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D86B",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "run_tag": run_tag,
        "scales": SCALES,
        "summary_tsv": d86.rel(SUMMARY_TSV),
        "best_by_scale": best_by_scale(rows),
        "details": details,
        "nonclaims": [
            "bounded proposal-scale ladder only",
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
