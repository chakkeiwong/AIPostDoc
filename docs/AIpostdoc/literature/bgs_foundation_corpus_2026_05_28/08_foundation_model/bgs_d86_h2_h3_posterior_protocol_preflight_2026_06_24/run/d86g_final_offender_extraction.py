#!/usr/bin/env python3
"""D86G read-only final offender extraction for D86F MH4000 artifacts."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio

import d86_h2_h3_posterior_preflight as d86


PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
SUMMARY_TSV = RUN / "d86g_final_offenders.tsv"
RESULT_JSON = RUN / "d86g_final_offender_extraction_result.json"
NODE_CARD = PKG / "node_cards" / "d86g_node_001_final_offender_extraction.md"

RUNS = {
    "H2_total_incentive_zero": {
        "stem": "d86053240f15_h2_mh4000",
        "d86c_rhat": 2.2635614099057304,
        "d86f_rhat": 1.8773479144548897,
    },
    "H3_full_bank_dynamics_zero": {
        "stem": "d86053240f15_h3_mh4000",
        "d86c_rhat": 1.967583595398926,
        "d86f_rhat": 1.876851259925212,
    },
}


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def chain_paths(stem: str) -> list[Path]:
    return sorted((LOCAL / stem / "metropolis").glob(f"{stem}_mh*_blck*.mat"))


def parameter_names(stem: str) -> list[str]:
    data = load_mat(LOCAL / stem / "Output" / f"{stem}_mh_mode.mat")
    out: list[str] = []
    for item in data["parameter_names"].ravel(order="F"):
        if isinstance(item, np.ndarray):
            out.append("".join(str(x) for x in item.ravel()).strip())
        else:
            out.append(str(item).strip())
    return out


def split_stats(paths: list[Path]) -> dict[str, Any]:
    chains = [np.asarray(load_mat(path)["x2"], dtype=float) for path in paths]
    splits: list[np.ndarray] = []
    for chain in chains:
        half = chain.shape[0] // 2
        splits.append(chain[:half])
        splits.append(chain[-half:])
    n = min(split.shape[0] for split in splits)
    data = np.stack([split[:n] for split in splits], axis=0)
    means = data.mean(axis=1)
    within = data.var(axis=1, ddof=1).mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        rhat = np.sqrt(var_hat / within)
    all_draws = np.vstack(chains)
    split_mean_range = np.ptp(means, axis=0)
    overall_sd = np.std(all_draws, axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        normalized_gap = split_mean_range / overall_sd
    return {
        "rhat": rhat,
        "split_mean_range": split_mean_range,
        "overall_sd": overall_sd,
        "normalized_gap": normalized_gap,
        "draws_per_split": n,
    }


def acceptance(stem: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for index, path in enumerate(chain_paths(stem), start=1):
        data = load_mat(path)
        accepted = float(np.asarray(data.get("accepted_draws_this_chain", [[math.nan]])).squeeze())
        draws = float(np.asarray(data["x2"]).shape[0])
        out.append({
            "block": index,
            "accepted_draws": accepted,
            "draws": draws,
            "acceptance_ratio": accepted / draws if draws else math.nan,
        })
    return out


def covariance_condition(stem: str) -> dict[str, Any]:
    hh = np.asarray(load_mat(LOCAL / stem / "Output" / f"{stem}_mh_mode.mat")["hh"], dtype=float)
    eigvals = np.linalg.eigvalsh(0.5 * (hh + hh.T))
    positive = eigvals[eigvals > 0]
    return {
        "min_eig": float(np.min(eigvals)),
        "max_eig": float(np.max(eigvals)),
        "nonpositive_eig_count": int(np.sum(eigvals <= 0)),
        "condition_positive": float(np.max(positive) / np.min(positive)) if positive.size else math.inf,
    }


def analyze(candidate_id: str, info: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    stem = info["stem"]
    names = parameter_names(stem)
    stats = split_stats(chain_paths(stem))
    rhat = np.asarray(stats["rhat"], dtype=float)
    order = np.argsort(-rhat)
    rows: list[dict[str, Any]] = []
    for rank, idx in enumerate(order, start=1):
        rows.append({
            "candidate_id": candidate_id,
            "rank": rank,
            "parameter_index": int(idx + 1),
            "parameter_name": names[idx] if idx < len(names) else f"param_{idx + 1}",
            "rhat": float(rhat[idx]),
            "rhat_gt_1_1": bool(rhat[idx] > 1.1),
            "rhat_gt_1_2": bool(rhat[idx] > 1.2),
            "split_mean_range": float(stats["split_mean_range"][idx]),
            "overall_sd": float(stats["overall_sd"][idx]),
            "normalized_split_mean_gap": float(stats["normalized_gap"][idx]),
        })
    acc = acceptance(stem)
    summary = {
        "candidate_id": candidate_id,
        "stem": stem,
        "d86c_rhat": info["d86c_rhat"],
        "d86f_rhat": info["d86f_rhat"],
        "relative_rhat": info["d86f_rhat"] / info["d86c_rhat"],
        "rhat_gt_1_1_count": int(np.sum(rhat > 1.1)),
        "rhat_gt_1_2_count": int(np.sum(rhat > 1.2)),
        "draws_per_split": int(stats["draws_per_split"]),
        "top_10_offenders": rows[:10],
        "acceptance_min": min(row["acceptance_ratio"] for row in acc),
        "acceptance_max": max(row["acceptance_ratio"] for row in acc),
        "acceptance": acc,
        "covariance": covariance_condition(stem),
    }
    return rows, summary


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D86G Node 001: Final Offender Extraction",
        "",
        "Diagnostic: read-only parameter-level split-R-hat extraction from D86F",
        "MH4000 artifacts. No new MCMC was run.",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "| candidate | max R-hat | R-hat > 1.1 | R-hat > 1.2 | acceptance range | top offenders |",
        "| --- | ---: | ---: | ---: | --- | --- |",
    ]
    for summary in result["summaries"]:
        top = ", ".join(
            f"{row['parameter_name']}={row['rhat']:.3f}"
            for row in summary["top_10_offenders"][:6]
        )
        lines.append(
            f"| {summary['candidate_id']} | {summary['d86f_rhat']:.3f} | "
            f"{summary['rhat_gt_1_1_count']} | {summary['rhat_gt_1_2_count']} | "
            f"{summary['acceptance_min']:.3f}-{summary['acceptance_max']:.3f} | {top} |"
        )
    lines.extend([
        "",
        "D86 close implication: posterior-readiness is blocked by broad",
        "multi-parameter convergence failure after finite MH4000 chains. The",
        "next node should not be another blind length rung; it should inspect",
        "proposal covariance scaling, parameter blocking, transformed-parameter",
        "geometry, or a source-backed sampler protocol.",
        "",
        "Nonclaims: no posterior validity, model choice, economic comparison,",
        "shock/counterfactual readiness, or final BGS truth is established.",
        "",
    ])
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    all_rows: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    for candidate_id, info in RUNS.items():
        rows, summary = analyze(candidate_id, info)
        all_rows.extend(rows)
        summaries.append(summary)
    fields = [
        "candidate_id",
        "rank",
        "parameter_index",
        "parameter_name",
        "rhat",
        "rhat_gt_1_1",
        "rhat_gt_1_2",
        "split_mean_range",
        "overall_sd",
        "normalized_split_mean_gap",
    ]
    write_tsv(SUMMARY_TSV, all_rows, fields)
    result = {
        "phase": "D86G",
        "verdict": "D86G_FINAL_OFFENDERS_EXTRACTED_POSTERIOR_READINESS_BLOCKED",
        "summary_tsv": d86.rel(SUMMARY_TSV),
        "summaries": summaries,
        "nonclaims": [
            "read-only closeout diagnostic only",
            "no posterior validity",
            "no model selection",
            "no final BGS truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=d86.json_default) + "\n", encoding="utf-8")
    write_node_card(result)
    print(json.dumps({"verdict": result["verdict"], "summary_tsv": result["summary_tsv"]}, indent=2))


if __name__ == "__main__":
    main()
