#!/usr/bin/env python3
"""D87 read-only geometry and Dynare sampler-source audit.

This script reads D86 final MH4000 artifacts and installed Dynare source text.
It does not run MCMC and does not edit any source model, data, YAML, or Dynare
file.
"""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D86 = FOUNDATION / "bgs_d86_h2_h3_posterior_protocol_preflight_2026_06_24"
D86_LOCAL = D86 / "local_inputs"

SUMMARY_JSON = RUN / "d87_geometry_and_sampler_source_audit_result.json"
RAW_TSV = RUN / "d87_raw_parameter_diagnostics.tsv"
EIGEN_TSV = RUN / "d87_covariance_eigendirection_diagnostics.tsv"
OFFENDER_TSV = RUN / "d87_offender_prior_and_geometry.tsv"
SOURCE_TSV = RUN / "d87_dynare_sampler_source_audit.tsv"
NODE_CARD = NODE_CARDS / "d87_node_001_geometry_and_sampler_source_audit.md"

RUNS = {
    "H2_total_incentive_zero": {
        "stem": "d86053240f15_h2_mh4000",
        "mod": D86_LOCAL / "d86053240f15_h2_mh4000.mod",
        "d86_max_rhat": 1.8773479144548897,
        "d86_top_offenders": ["rho_lk", "theta", "LEV", "e_z", "kap_tau", "rho_r"],
    },
    "H3_full_bank_dynamics_zero": {
        "stem": "d86053240f15_h3_mh4000",
        "mod": D86_LOCAL / "d86053240f15_h3_mh4000.mod",
        "d86_max_rhat": 1.876851259925212,
        "d86_top_offenders": ["phi_pi", "theta", "rho_u", "mean_l", "phi_y", "e_i"],
    },
}

SOURCE_FILES = [
    Path("/usr/lib/dynare/matlab/posterior_sampler_initialization.m"),
    Path("/usr/lib/dynare/matlab/posterior_sampler_core.m"),
    Path("/usr/lib/dynare/matlab/posterior_sampler_iteration.m"),
    Path("/usr/lib/dynare/matlab/metropolis_draw.m"),
    Path("/usr/lib/dynare/matlab/metropolis_hastings_initialization.m"),
    Path("/usr/lib/dynare/matlab/check_posterior_sampler_options.m"),
    Path("/usr/lib/dynare/matlab/convergence_diagnostics/mcmc_ifac.m"),
]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def chain_paths(stem: str) -> list[Path]:
    return sorted((D86_LOCAL / stem / "metropolis").glob(f"{stem}_mh*_blck*.mat"))


def mode_path(stem: str) -> Path:
    return D86_LOCAL / stem / "Output" / f"{stem}_mh_mode.mat"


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


def split_data(paths: list[Path]) -> dict[str, Any]:
    chains = [np.asarray(load_mat(path)["x2"], dtype=float) for path in paths]
    logpo = [np.asarray(load_mat(path)["logpo2"], dtype=float).reshape(-1) for path in paths]
    splits: list[np.ndarray] = []
    for chain in chains:
        half = chain.shape[0] // 2
        splits.append(chain[:half])
        splits.append(chain[-half:])
    n = min(split.shape[0] for split in splits)
    data = np.stack([split[:n] for split in splits], axis=0)
    return {
        "chains": chains,
        "logpo": logpo,
        "splits": data,
        "draws_per_split": n,
        "split_count": data.shape[0],
    }


def rhat_from_splits(splits: np.ndarray) -> np.ndarray:
    m, n, _ = splits.shape
    means = splits.mean(axis=1)
    within = splits.var(axis=1, ddof=1).mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        return np.sqrt(var_hat / within)


def load_covariance(stem: str) -> np.ndarray:
    hh = np.asarray(load_mat(mode_path(stem))["hh"], dtype=float)
    return 0.5 * (hh + hh.T)


def safe_eigh(cov: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    eigvals, eigvecs = np.linalg.eigh(cov)
    order = np.argsort(eigvals)
    return eigvals[order], eigvecs[:, order]


def parse_estimated_params(mod_path: Path) -> dict[str, dict[str, Any]]:
    text = mod_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"estimated_params\s*;(.*?)end\s*;", text, flags=re.S)
    if not match:
        return {}
    rows: dict[str, dict[str, Any]] = {}
    for raw_line in match.group(1).splitlines():
        line = raw_line.split("//", 1)[0].strip()
        if not line or line.startswith("%"):
            continue
        line = line.rstrip(";").strip()
        if not line:
            continue
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 6:
            continue
        name = parts[0]
        rows[name] = {
            "estimated_params_line": line,
            "initial_value": parts[1] if len(parts) > 1 else "",
            "lower_bound": parts[2] if len(parts) > 2 else "",
            "upper_bound": parts[3] if len(parts) > 3 else "",
            "prior_family": parts[4] if len(parts) > 4 else "",
            "prior_mean": parts[5] if len(parts) > 5 else "",
            "prior_std": parts[6] if len(parts) > 6 else "",
        }
    return rows


def parse_estimation_options(mod_path: Path) -> dict[str, Any]:
    text = mod_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"estimation\s*\((.*?)\)\s*[^;]*;", text, flags=re.S)
    if not match:
        return {}
    body = " ".join(match.group(1).split())
    options: dict[str, Any] = {"raw_estimation_options": body}
    for key in ("mh_replic", "mh_nblocks", "mh_drop", "mh_jscale", "mh_init_scale", "mode_compute", "cova_compute", "lik_init"):
        value_match = re.search(rf"{re.escape(key)}\s*=\s*([^,\)]+)", body)
        if value_match:
            options[key] = value_match.group(1).strip()
    for key in ("posterior_sampler_options", "posterior_sampling_method", "sampling_opt", "mode_file"):
        value_match = re.search(rf"{re.escape(key)}\s*=\s*([^,\)]+)", body)
        if value_match:
            options[key] = value_match.group(1).strip()
    return options


def scalar_float(value: Any) -> float:
    arr = np.asarray(value)
    if arr.size == 0:
        return math.nan
    return float(arr.squeeze())


def acceptance_rows(stem: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for index, path in enumerate(chain_paths(stem), start=1):
        data = load_mat(path)
        accepted = scalar_float(data.get("accepted_draws_this_chain", [[math.nan]]))
        draws = float(np.asarray(data["x2"]).shape[0])
        rows.append({
            "block": index,
            "accepted_draws": accepted,
            "draws": draws,
            "acceptance_ratio": accepted / draws if draws else math.nan,
            "chain_path": rel(path),
        })
    return rows


def analyze_candidate(candidate_id: str, info: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    stem = info["stem"]
    names = parameter_names(stem)
    paths = chain_paths(stem)
    sd = split_data(paths)
    splits = np.asarray(sd["splits"], dtype=float)
    rhat = rhat_from_splits(splits)
    split_means = splits.mean(axis=1)
    split_mean_range = np.ptp(split_means, axis=0)
    all_draws = np.vstack(sd["chains"])
    overall_sd = np.std(all_draws, axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        normalized_gap = split_mean_range / overall_sd

    cov = load_covariance(stem)
    eigvals, eigvecs = safe_eigh(cov)
    eig_pos = eigvals[eigvals > 0]
    sqrt_eig = np.sqrt(np.maximum(eigvals, np.finfo(float).tiny))
    projected_splits = splits @ eigvecs
    whitened_splits = projected_splits / sqrt_eig
    eigen_rhat = rhat_from_splits(projected_splits)
    whitened_rhat = rhat_from_splits(whitened_splits)
    eigen_split_ranges = np.ptp(projected_splits.mean(axis=1), axis=0)
    whitened_split_ranges = np.ptp(whitened_splits.mean(axis=1), axis=0)

    mode_data = load_mat(mode_path(stem))
    xparam1 = np.asarray(mode_data.get("xparam1", np.full((len(names), 1), np.nan)), dtype=float).reshape(-1)
    starts = np.array([chain[0, :] for chain in sd["chains"]], dtype=float)
    finals = np.array([chain[-1, :] for chain in sd["chains"]], dtype=float)
    start_delta = starts[0] - starts[1] if starts.shape[0] >= 2 else np.full(len(names), np.nan)
    final_delta = finals[0] - finals[1] if finals.shape[0] >= 2 else np.full(len(names), np.nan)
    mode_delta = starts - xparam1[: starts.shape[1]]

    raw_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        raw_rows.append({
            "candidate_id": candidate_id,
            "parameter_index": idx + 1,
            "parameter_name": name,
            "rhat": float(rhat[idx]),
            "rhat_gt_1_1": bool(rhat[idx] > 1.1),
            "split_mean_range": float(split_mean_range[idx]),
            "overall_sd": float(overall_sd[idx]),
            "normalized_split_mean_gap": float(normalized_gap[idx]),
            "proposal_variance": float(cov[idx, idx]),
            "proposal_sd": float(math.sqrt(max(cov[idx, idx], 0.0))),
            "start_block_gap": float(start_delta[idx]),
            "final_block_gap": float(final_delta[idx]),
            "start1_minus_mode": float(mode_delta[0, idx]) if mode_delta.shape[0] >= 1 else math.nan,
            "start2_minus_mode": float(mode_delta[1, idx]) if mode_delta.shape[0] >= 2 else math.nan,
        })

    eigen_rows: list[dict[str, Any]] = []
    for eig_idx in range(len(eigvals)):
        vector = eigvecs[:, eig_idx]
        abs_order = np.argsort(-np.abs(vector))
        top_loadings = "; ".join(
            f"{names[j]}={vector[j]:+.3f}" for j in abs_order[:6]
        )
        eigen_rows.append({
            "candidate_id": candidate_id,
            "eigen_rank_small_to_large": eig_idx + 1,
            "eigenvalue": float(eigvals[eig_idx]),
            "relative_eigenvalue": float(eigvals[eig_idx] / eigvals[-1]) if eigvals[-1] else math.nan,
            "projected_rhat": float(eigen_rhat[eig_idx]),
            "whitened_rhat": float(whitened_rhat[eig_idx]),
            "projected_split_mean_range": float(eigen_split_ranges[eig_idx]),
            "whitened_split_mean_range": float(whitened_split_ranges[eig_idx]),
            "top_abs_parameter_loadings": top_loadings,
        })

    priors = parse_estimated_params(info["mod"])
    raw_by_name = {row["parameter_name"]: row for row in raw_rows}
    offender_rows: list[dict[str, Any]] = []
    for name in info["d86_top_offenders"]:
        raw = raw_by_name.get(name, {})
        prior = priors.get(name, {})
        idx = names.index(name) if name in names else -1
        if idx >= 0:
            load_abs = np.abs(eigvecs[idx, :])
            strongest = np.argsort(-load_abs)[:5]
            strongest_text = "; ".join(
                f"eig{j + 1}:loading={eigvecs[idx, j]:+.3f},eval={eigvals[j]:.3e},wrhat={whitened_rhat[j]:.3f}"
                for j in strongest
            )
        else:
            strongest_text = ""
        offender_rows.append({
            "candidate_id": candidate_id,
            "parameter_name": name,
            "rhat": raw.get("rhat", math.nan),
            "normalized_split_mean_gap": raw.get("normalized_split_mean_gap", math.nan),
            "proposal_sd": raw.get("proposal_sd", math.nan),
            "start_block_gap": raw.get("start_block_gap", math.nan),
            "final_block_gap": raw.get("final_block_gap", math.nan),
            "initial_value": prior.get("initial_value", ""),
            "lower_bound": prior.get("lower_bound", ""),
            "upper_bound": prior.get("upper_bound", ""),
            "prior_mean": prior.get("prior_mean", ""),
            "prior_std": prior.get("prior_std", ""),
            "prior_family": prior.get("prior_family", ""),
            "estimated_params_line": prior.get("estimated_params_line", ""),
            "strongest_covariance_loadings": strongest_text,
        })

    acc = acceptance_rows(stem)
    eig_order_wrhat = sorted(eigen_rows, key=lambda row: row["whitened_rhat"], reverse=True)
    raw_order = sorted(raw_rows, key=lambda row: row["rhat"], reverse=True)
    summary = {
        "candidate_id": candidate_id,
        "stem": stem,
        "mod": rel(info["mod"]),
        "mode": rel(mode_path(stem)),
        "chains": [rel(path) for path in paths],
        "chain_count": len(paths),
        "draws_per_split": int(sd["draws_per_split"]),
        "raw_max_rhat": float(np.nanmax(rhat)),
        "raw_rhat_gt_1_1_count": int(np.sum(rhat > 1.1)),
        "raw_rhat_gt_1_2_count": int(np.sum(rhat > 1.2)),
        "whitened_max_rhat": float(max(row["whitened_rhat"] for row in eigen_rows)),
        "whitened_rhat_gt_1_1_count": int(sum(row["whitened_rhat"] > 1.1 for row in eigen_rows)),
        "whitened_rhat_gt_1_2_count": int(sum(row["whitened_rhat"] > 1.2 for row in eigen_rows)),
        "covariance_min_eig": float(np.min(eigvals)),
        "covariance_max_eig": float(np.max(eigvals)),
        "covariance_nonpositive_eig_count": int(np.sum(eigvals <= 0)),
        "covariance_condition_positive": float(np.max(eig_pos) / np.min(eig_pos)) if eig_pos.size else math.inf,
        "acceptance": acc,
        "acceptance_min": min(row["acceptance_ratio"] for row in acc),
        "acceptance_max": max(row["acceptance_ratio"] for row in acc),
        "estimation_options": parse_estimation_options(info["mod"]),
        "top_raw_offenders": raw_order[:10],
        "top_whitened_eigendirections": eig_order_wrhat[:10],
        "d86_declared_top_offenders": info["d86_top_offenders"],
    }
    return raw_rows, eigen_rows, offender_rows, summary


def source_audit() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    patterns = {
        "block_start_perturbed_mode": r"candidate\s*=\s*rand_multivariate_normal\(.*xparam1.*mh_init_scale",
        "independent_seed_per_block": r"set_dynare_seed\(options_\.DynareRandomStreams\.seed\+j\)",
        "recover_previous_proposal_density": r"set_proposal_density_to_previous_value",
        "rwmh_proposal_draw": r"rand_multivariate_(?:normal|student)\(.*proposal_covariance",
        "proposal_cholesky_used": r"proposal_covariance_Cholesky_decomposition",
        "mh_jscale_from_scale_file": r"bayestopt_\.mh_jscale\s*=\s*tmp\.Scale",
        "use_mh_covariance_matrix_option": r"use_mh_covariance_matrix",
        "tarb_sampler_available": r"tailored_random_block_metropolis_hastings",
        "slice_sampler_available": r"case 'slice'",
        "imh_sampler_available": r"independent_metropolis_hastings",
    }
    rows: list[dict[str, Any]] = []
    hits: dict[str, list[str]] = {key: [] for key in patterns}
    for path in SOURCE_FILES:
        exists = path.exists()
        text = path.read_text(encoding="utf-8", errors="replace") if exists else ""
        for key, pattern in patterns.items():
            matches = list(re.finditer(pattern, text, flags=re.S))
            for match in matches:
                line_no = text[: match.start()].count("\n") + 1
                excerpt_start = max(0, match.start() - 80)
                excerpt_end = min(len(text), match.end() + 120)
                excerpt = " ".join(text[excerpt_start:excerpt_end].split())
                hits[key].append(f"{path}:{line_no}")
                rows.append({
                    "source_file": str(path),
                    "exists": exists,
                    "evidence_key": key,
                    "line": line_no,
                    "excerpt": excerpt,
                })
        if not any(str(path) == row["source_file"] for row in rows):
            rows.append({
                "source_file": str(path),
                "exists": exists,
                "evidence_key": "no_pattern_hit",
                "line": "",
                "excerpt": "",
            })
    implications = {
        "block_initialization": "Dynare initializes independent MH blocks from perturbed mode draws using mh_init_scale when not loading/recovering previous chains." if hits["block_start_perturbed_mode"] else "No perturbed-mode block-start pattern found by regex.",
        "seed_policy": "Dynare sets block-specific seeds from the base Dynare seed plus block index." if hits["independent_seed_per_block"] else "No block-specific seed pattern found by regex.",
        "proposal_policy": "RWMH uses Cholesky-decomposed proposal covariance; mh_jscale can be loaded from a Scale file via sampling_opt/use_mh_covariance_matrix paths." if (hits["proposal_cholesky_used"] and hits["mh_jscale_from_scale_file"]) else "Proposal policy evidence incomplete under regex scan.",
        "alternative_samplers": "Installed Dynare exposes RWMH plus tailored random block MH and slice/IMH option branches in checked source." if (hits["tarb_sampler_available"] and hits["slice_sampler_available"]) else "Alternative sampler evidence incomplete under regex scan.",
    }
    return rows, {"hits": hits, "implications": implications}


def classify(summaries: list[dict[str, Any]], source_summary: dict[str, Any]) -> str:
    all_cov_positive = all(summary["covariance_nonpositive_eig_count"] == 0 for summary in summaries)
    all_whitened_blocked = all(summary["whitened_rhat_gt_1_1_count"] > 0 for summary in summaries)
    broad_raw_blocked = all(summary["raw_rhat_gt_1_1_count"] >= 20 for summary in summaries)
    acceptable_acceptance = all(0.2 <= summary["acceptance_min"] <= summary["acceptance_max"] <= 0.6 for summary in summaries)
    alt_sampler_evidence = bool(source_summary["hits"].get("tarb_sampler_available")) and bool(source_summary["hits"].get("slice_sampler_available"))
    if all_cov_positive and broad_raw_blocked and all_whitened_blocked and acceptable_acceptance and alt_sampler_evidence:
        return "D87_AUDIT_SUPPORTS_D88_STAGED_RESTART_AND_ALTERNATIVE_SAMPLER_PROTOCOL"
    if all_cov_positive and broad_raw_blocked and acceptable_acceptance:
        return "D87_AUDIT_SUPPORTS_D88_MULTI_START_RWMH_AND_INITIALIZATION_PROTOCOL"
    return "D87_PROPOSAL_GEOMETRY_SOURCE_AUDIT_BLOCKED_NO_JUSTIFIED_REPAIR"


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D87 Node 001: Geometry And Sampler Source Audit",
        "",
        "Diagnostic: read-only audit of D86F MH4000 chain artifacts, H2/H3",
        "estimated-parameter declarations, mode proposal covariance, and installed",
        "Dynare sampler source. No new MCMC was run.",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "| candidate | raw max R-hat | raw >1.1 | whitened max R-hat | whitened >1.1 | acceptance | cov cond. | leading raw offenders | leading eigendirections |",
        "| --- | ---: | ---: | ---: | ---: | --- | ---: | --- | --- |",
    ]
    for summary in result["summaries"]:
        top_raw = ", ".join(
            f"{row['parameter_name']}={row['rhat']:.3f}"
            for row in summary["top_raw_offenders"][:4]
        )
        top_eig = ", ".join(
            f"eig{row['eigen_rank_small_to_large']}={row['whitened_rhat']:.3f}"
            for row in summary["top_whitened_eigendirections"][:4]
        )
        lines.append(
            f"| {summary['candidate_id']} | {summary['raw_max_rhat']:.3f} | "
            f"{summary['raw_rhat_gt_1_1_count']} | {summary['whitened_max_rhat']:.3f} | "
            f"{summary['whitened_rhat_gt_1_1_count']} | "
            f"{summary['acceptance_min']:.3f}-{summary['acceptance_max']:.3f} | "
            f"{summary['covariance_condition_positive']:.3e} | {top_raw} | {top_eig} |"
        )
    lines.extend([
        "",
        "Dynare-source implications:",
        "",
    ])
    for key, text in result["source_summary"]["implications"].items():
        lines.append(f"- `{key}`: {text}")
    lines.extend([
        "",
        "D88 implication: use this node only to justify a bounded sampler/proposal",
        "protocol. It does not establish posterior validity or H2/H3 model choice.",
        "",
        "Nonclaims: no posterior convergence, model choice, economic comparison,",
        "shock/counterfactual readiness, final BGS truth, or final code/doc gate.",
        "",
    ])
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    all_raw: list[dict[str, Any]] = []
    all_eigen: list[dict[str, Any]] = []
    all_offenders: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    for candidate_id, info in RUNS.items():
        raw_rows, eigen_rows, offender_rows, summary = analyze_candidate(candidate_id, info)
        all_raw.extend(raw_rows)
        all_eigen.extend(eigen_rows)
        all_offenders.extend(offender_rows)
        summaries.append(summary)

    source_rows, source_summary = source_audit()
    write_tsv(RAW_TSV, all_raw, [
        "candidate_id",
        "parameter_index",
        "parameter_name",
        "rhat",
        "rhat_gt_1_1",
        "split_mean_range",
        "overall_sd",
        "normalized_split_mean_gap",
        "proposal_variance",
        "proposal_sd",
        "start_block_gap",
        "final_block_gap",
        "start1_minus_mode",
        "start2_minus_mode",
    ])
    write_tsv(EIGEN_TSV, all_eigen, [
        "candidate_id",
        "eigen_rank_small_to_large",
        "eigenvalue",
        "relative_eigenvalue",
        "projected_rhat",
        "whitened_rhat",
        "projected_split_mean_range",
        "whitened_split_mean_range",
        "top_abs_parameter_loadings",
    ])
    write_tsv(OFFENDER_TSV, all_offenders, [
        "candidate_id",
        "parameter_name",
        "rhat",
        "normalized_split_mean_gap",
        "proposal_sd",
        "start_block_gap",
        "final_block_gap",
        "initial_value",
        "lower_bound",
        "upper_bound",
        "prior_mean",
        "prior_std",
        "prior_family",
        "estimated_params_line",
        "strongest_covariance_loadings",
    ])
    write_tsv(SOURCE_TSV, source_rows, ["source_file", "exists", "evidence_key", "line", "excerpt"])

    result = {
        "phase": "D87",
        "verdict": classify(summaries, source_summary),
        "baseline": "D86F MH4000 H2/H3 finite-but-convergence-blocked artifacts",
        "raw_parameter_tsv": rel(RAW_TSV),
        "eigendirection_tsv": rel(EIGEN_TSV),
        "offender_tsv": rel(OFFENDER_TSV),
        "dynare_source_tsv": rel(SOURCE_TSV),
        "summaries": summaries,
        "source_summary": source_summary,
        "nonclaims": [
            "read-only diagnostic only",
            "no posterior validity",
            "no H2/H3 model choice",
            "no final BGS truth",
            "no shock/counterfactual readiness",
        ],
    }
    SUMMARY_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    write_node_card(result)
    print(json.dumps({
        "verdict": result["verdict"],
        "raw_parameter_tsv": result["raw_parameter_tsv"],
        "eigendirection_tsv": result["eigendirection_tsv"],
        "offender_tsv": result["offender_tsv"],
        "dynare_source_tsv": result["dynare_source_tsv"],
    }, indent=2))


if __name__ == "__main__":
    main()
