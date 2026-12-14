#!/usr/bin/env python3
"""D86D read-only chain geometry and R-hat offender audit."""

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
SUMMARY_TSV = RUN / "d86d_chain_geometry_offenders.tsv"
RESULT_JSON = RUN / "d86d_chain_geometry_audit_result.json"
NODE_CARD = PKG / "node_cards" / "d86d_node_001_chain_geometry_audit.md"

RUNS = {
    "H2_total_incentive_zero": {
        "baseline_stem": "d86050913s15_h2_mh400",
        "long_stem": "d86052011c15_h2_mh1200",
        "baseline_rhat": 2.857773245127431,
        "long_rhat": 2.2635614099057304,
    },
    "H3_full_bank_dynamics_zero": {
        "baseline_stem": "d86050913s15_h3_mh400",
        "long_stem": "d86052011c15_h3_mh1200",
        "baseline_rhat": 2.5946170423283084,
        "long_rhat": 1.967583595398926,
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


def mode_path(stem: str) -> Path:
    return LOCAL / stem / "Output" / f"{stem}_mh_mode.mat"


def parameter_names(stem: str) -> list[str]:
    data = load_mat(mode_path(stem))
    names = data["parameter_names"]
    out: list[str] = []
    for item in names.ravel(order="F"):
        if isinstance(item, np.ndarray):
            out.append("".join(str(x) for x in item.ravel()).strip())
        else:
            out.append(str(item).strip())
    return out


def covariance_stats(stem: str) -> dict[str, Any]:
    hh = np.asarray(load_mat(mode_path(stem))["hh"], dtype=float)
    sym = 0.5 * (hh + hh.T)
    eigvals = np.linalg.eigvalsh(sym)
    positive = eigvals[eigvals > 0]
    return {
        "hh_shape": "x".join(str(v) for v in hh.shape),
        "hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
        "hh_min_eig": float(np.min(eigvals)),
        "hh_max_eig": float(np.max(eigvals)),
        "hh_condition_positive": float(np.max(positive) / np.min(positive)) if positive.size else math.inf,
        "hh_nonpositive_eig_count": int(np.sum(eigvals <= 0)),
    }


def split_rhat_with_vectors(paths: list[Path]) -> dict[str, Any]:
    chains = [np.asarray(load_mat(path)["x2"], dtype=float) for path in paths]
    splits: list[np.ndarray] = []
    for chain in chains:
        half = chain.shape[0] // 2
        splits.append(chain[:half])
        splits.append(chain[-half:])
    n = min(split.shape[0] for split in splits)
    data = np.stack([split[:n] for split in splits], axis=0)
    m, n, d = data.shape
    means = data.mean(axis=1)
    within_vars = data.var(axis=1, ddof=1)
    within = within_vars.mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        rhat = np.sqrt(var_hat / within)
    return {
        "rhat": rhat,
        "split_means": means,
        "within": within,
        "between": between,
        "draws_per_split": n,
        "split_count": m,
    }


def acceptance_rows(stem: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for index, path in enumerate(chain_paths(stem), start=1):
        data = load_mat(path)
        accepted = float(np.asarray(data.get("accepted_draws_this_chain", [[math.nan]])).squeeze())
        feval = float(np.asarray(data.get("feval_this_chain", [[math.nan]])).squeeze())
        draws = float(np.asarray(data["x2"]).shape[0])
        rows.append({
            "block": index,
            "accepted_draws": accepted,
            "draws": draws,
            "acceptance_ratio": accepted / draws if draws else math.nan,
            "feval_this_chain": feval,
        })
    return rows


def analyze_candidate(candidate_id: str, stems: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    stem = stems["long_stem"]
    names = parameter_names(stem)
    stats = split_rhat_with_vectors(chain_paths(stem))
    rhat = np.asarray(stats["rhat"], dtype=float)
    split_means = np.asarray(stats["split_means"], dtype=float)
    split_mean_range = np.ptp(split_means, axis=0)
    overall_sd = np.std(np.vstack([load_mat(path)["x2"] for path in chain_paths(stem)]), axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        normalized_gap = split_mean_range / overall_sd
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
            "split_mean_range": float(split_mean_range[idx]),
            "overall_sd": float(overall_sd[idx]),
            "normalized_split_mean_gap": float(normalized_gap[idx]),
        })
    finite = np.isfinite(rhat)
    acceptance = acceptance_rows(stem)
    cov = covariance_stats(stem)
    summary = {
        "candidate_id": candidate_id,
        "stem": stem,
        "baseline_stem": stems["baseline_stem"],
        "baseline_rhat": stems["baseline_rhat"],
        "long_rhat": stems["long_rhat"],
        "relative_rhat": stems["long_rhat"] / stems["baseline_rhat"],
        "rhat_finite": f"{int(finite.sum())}/{int(rhat.size)}",
        "rhat_gt_1_1_count": int(np.sum(rhat > 1.1)),
        "rhat_gt_1_2_count": int(np.sum(rhat > 1.2)),
        "top_10_offenders": rows[:10],
        "acceptance": acceptance,
        "acceptance_min": min(row["acceptance_ratio"] for row in acceptance),
        "acceptance_max": max(row["acceptance_ratio"] for row in acceptance),
        "acceptance_mean": sum(row["acceptance_ratio"] for row in acceptance) / len(acceptance),
        "covariance": cov,
    }
    return rows, summary


def classify(summaries: list[dict[str, Any]]) -> str:
    all_material = all(summary["relative_rhat"] < 0.85 for summary in summaries)
    all_accept_ok = all(0.2 <= summary["acceptance_min"] <= summary["acceptance_max"] <= 0.6 for summary in summaries)
    all_cov_ok = all(summary["covariance"]["hh_nonpositive_eig_count"] == 0 for summary in summaries)
    if all_material and all_accept_ok and all_cov_ok:
        return "D86D_AUDIT_SUPPORTS_ONE_MORE_BOUNDED_LENGTH_RUNG"
    if not all_cov_ok:
        return "D86D_AUDIT_POINTS_TO_PROPOSAL_COVARIANCE_GEOMETRY_BLOCKER"
    return "D86D_AUDIT_POINTS_TO_NON_LENGTHENING_CONVERGENCE_DEBUG"


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D86D Node 001: Chain Geometry And Offender Audit",
        "",
        "Diagnostic: read-only audit of D86B/D86C chain, mode, and proposal",
        "covariance artifacts. No new MCMC was run.",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "| candidate | relative R-hat | R-hat > 1.1 | acceptance range | covariance condition | top offenders |",
        "| --- | ---: | ---: | --- | ---: | --- |",
    ]
    for summary in result["summaries"]:
        top = ", ".join(
            f"{row['parameter_name']}={row['rhat']:.3f}"
            for row in summary["top_10_offenders"][:5]
        )
        lines.append(
            f"| {summary['candidate_id']} | {summary['relative_rhat']:.3f} | "
            f"{summary['rhat_gt_1_1_count']} | "
            f"{summary['acceptance_min']:.3f}-{summary['acceptance_max']:.3f} | "
            f"{summary['covariance']['hh_condition_positive']:.3e} | {top} |"
        )
    lines.extend([
        "",
        "Next-node implication: if this audit supports one more bounded length",
        "rung, the next run must still be diagnostic-only and must not claim",
        "posterior validity unless split R-hat passes. Otherwise the next node",
        "should inspect proposal covariance/geometry or parameter blocks rather",
        "than blindly extending the chain.",
        "",
        "Nonclaims: no posterior validity, model choice, economic comparison,",
        "shock/counterfactual readiness, or final BGS truth is established.",
        "",
    ])
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    all_rows: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    for candidate_id, stems in RUNS.items():
        rows, summary = analyze_candidate(candidate_id, stems)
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
        "phase": "D86D",
        "verdict": classify(summaries),
        "summary_tsv": d86.rel(SUMMARY_TSV),
        "summaries": summaries,
        "nonclaims": [
            "read-only diagnostic only",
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
