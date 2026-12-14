#!/usr/bin/env python3
"""D371 Appendix K same-start scale/geometry classifier."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d371_appendix_k_same_start_scale_geometry_classifier_plan_2026_07_03.md"
D368 = BASE / "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03"
D369 = BASE / "bgs_d369_appendix_k_full54_status_and_next_debug_2026_07_03"
D370 = BASE / "bgs_d370_appendix_k_block_sampler_preflight_2026_07_03"
D368_DRAWS = D368 / "local_outputs/appendix_k_d368_full54_mechanics_draws.npz"
D370_DRAWS = D370 / "local_outputs/appendix_k_d370_block_sampler_draws.npz"
D368_RHAT = D368 / "run/d368_full54_rhat_proxy.tsv"
D370_RHAT = D370 / "run/d370_rhat_proxy.tsv"
D368_CHAIN = D368 / "run/d368_chain_summary.tsv"
D370_CHAIN = D370 / "run/d370_chain_summary.tsv"
D369_FAMILY = D369 / "run/d369_rhat_failure_family_classification.tsv"
D370_RESULT = D370 / "run/d370_appendix_k_block_sampler_preflight_result.json"

RESULT_JSON = RUN / "d371_appendix_k_same_start_scale_geometry_classifier_result.json"
PARAMETER_TSV = RUN / "d371_parameter_geometry_comparison.tsv"
FAMILY_TSV = RUN / "d371_family_geometry_summary.tsv"
WATCHED_TSV = RUN / "d371_watched_boundary_and_root_checks.tsv"
ROUTE_TSV = RUN / "d371_route_matrix.tsv"
MANIFEST_TSV = RUN / "d371_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d371_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d371.md"
NODE_CARD = NODE_DIR / "d371_node_appendix_k_geometry_classifier.md"

RHAT_PASS = 1.35
WATCHED = [
    "pac",
    "lamb_cbl",
    "sig_cbl",
    "rho_z",
    "rho",
    "rho_w",
    "LEV",
    "sig_l",
    "sig_c",
    "sig_qe_b",
    "sig_qe_k",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
]
ROOT_GAP_MIN = 0.003


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any, default: float = math.nan) -> float:
    try:
        if value in {None, ""}:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def load_draws(path: Path) -> tuple[list[str], np.ndarray, np.ndarray, np.ndarray]:
    npz = np.load(path, allow_pickle=True)
    names = [str(x) for x in npz["parameter_names"].tolist()]
    chains = np.asarray(npz["draws"], dtype=float)
    lprobs = np.asarray(npz["lprobs"], dtype=float)
    seeds = np.asarray(npz["chain_seeds"], dtype=int)
    return names, chains, lprobs, seeds


def rhat_map(path: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for row in read_tsv(path):
        name = row["parameter"]
        out[name] = {
            "rhat": safe_float(row.get("rhat_proxy")),
            "q05": safe_float(row.get("q05")),
            "q50": safe_float(row.get("q50")),
            "q95": safe_float(row.get("q95")),
            "within_variance": safe_float(row.get("within_variance")),
            "between_variance": safe_float(row.get("between_variance")),
            "pass": str(row.get("pass_rhat_proxy", "")).lower() == "true",
        }
    return out


def family_map(path: Path, names: list[str]) -> dict[str, str]:
    rows = read_tsv(path)
    out = {row.get("parameter", ""): row.get("family", "other") or "other" for row in rows}
    return {name: out.get(name, "other") for name in names}


def chain_summary(path: Path) -> dict[str, Any]:
    rows = read_tsv(path)
    accept = [safe_float(row.get("acceptance_fraction")) for row in rows]
    finite = [safe_float(row.get("finite_proposal_rate")) for row in rows]
    guard = [safe_float(row.get("source_guard_reject_rate")) for row in rows]
    best = [safe_float(row.get("best_gain_vs_start")) for row in rows]
    return {
        "n_chains": len(rows),
        "acceptance_min": min(accept) if accept else math.nan,
        "acceptance_max": max(accept) if accept else math.nan,
        "finite_min": min(finite) if finite else math.nan,
        "guard_max": max(guard) if guard else math.nan,
        "best_gain_max": max(best) if best else math.nan,
    }


def parameter_rows(
    names: list[str],
    d368_chains: np.ndarray,
    d370_chains: np.ndarray,
    d368_rhat: dict[str, dict[str, Any]],
    d370_rhat: dict[str, dict[str, Any]],
    families: dict[str, str],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        a = d368_chains[:, :, idx]
        b = d370_chains[:, :, idx]
        a_medians = np.quantile(a, 0.50, axis=1)
        b_medians = np.quantile(b, 0.50, axis=1)
        a_sds = np.std(a, axis=1)
        b_sds = np.std(b, axis=1)
        a_pooled_sd = float(np.sqrt(np.mean(np.square(a_sds))))
        b_pooled_sd = float(np.sqrt(np.mean(np.square(b_sds))))
        a_spread = float(np.max(a_medians) - np.min(a_medians))
        b_spread = float(np.max(b_medians) - np.min(b_medians))
        a_width = float(np.quantile(a.reshape(-1), 0.95) - np.quantile(a.reshape(-1), 0.05))
        b_width = float(np.quantile(b.reshape(-1), 0.95) - np.quantile(b.reshape(-1), 0.05))
        a_rhat = d368_rhat[name]["rhat"]
        b_rhat = d370_rhat[name]["rhat"]
        rows.append(
            {
                "parameter": name,
                "family": families[name],
                "d368_rhat": a_rhat,
                "d370_rhat": b_rhat,
                "rhat_delta_d370_minus_d368": b_rhat - a_rhat if math.isfinite(a_rhat) and math.isfinite(b_rhat) else math.nan,
                "d368_pass": d368_rhat[name]["pass"],
                "d370_pass": d370_rhat[name]["pass"],
                "d368_chain_median_spread": a_spread,
                "d370_chain_median_spread": b_spread,
                "d368_pooled_chain_sd": a_pooled_sd,
                "d370_pooled_chain_sd": b_pooled_sd,
                "d368_spread_over_sd": a_spread / a_pooled_sd if a_pooled_sd > 0 else math.inf,
                "d370_spread_over_sd": b_spread / b_pooled_sd if b_pooled_sd > 0 else math.inf,
                "d368_pooled_width_q95_q05": a_width,
                "d370_pooled_width_q95_q05": b_width,
                "width_ratio_d370_over_d368": b_width / a_width if a_width > 0 else math.inf,
                "median_shift_abs": abs(float(np.quantile(b.reshape(-1), 0.50) - np.quantile(a.reshape(-1), 0.50))),
                "classification_hint": classify_parameter(a_rhat, b_rhat, a_spread, b_spread, a_pooled_sd, b_pooled_sd, a_width, b_width),
            }
        )
    return rows


def classify_parameter(
    d368_rhat: float,
    d370_rhat: float,
    d368_spread: float,
    d370_spread: float,
    d368_sd: float,
    d370_sd: float,
    d368_width: float,
    d370_width: float,
) -> str:
    d368_ratio = d368_spread / d368_sd if d368_sd > 0 else math.inf
    d370_ratio = d370_spread / d370_sd if d370_sd > 0 else math.inf
    width_ratio = d370_width / d368_width if d368_width > 0 else math.inf
    if d368_rhat > RHAT_PASS and d370_rhat > RHAT_PASS and d368_ratio > 1.5 and d370_ratio > 1.5:
        return "persistent_chain_separation"
    if d370_rhat > d368_rhat + 0.5 and width_ratio < 0.75:
        return "block_sampler_too_local_or_window_artifact"
    if d368_rhat <= RHAT_PASS and d370_rhat > RHAT_PASS:
        return "block_sampler_regression"
    if d368_rhat > RHAT_PASS and d370_rhat <= RHAT_PASS:
        return "block_sampler_improvement"
    return "mixed_or_mild"


def family_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    families = sorted({row["family"] for row in rows})
    out: list[dict[str, Any]] = []
    for family in families:
        group = [row for row in rows if row["family"] == family]
        persistent = [row for row in group if row["classification_hint"] == "persistent_chain_separation"]
        local = [row for row in group if row["classification_hint"] == "block_sampler_too_local_or_window_artifact"]
        regression = [row for row in group if row["classification_hint"] == "block_sampler_regression"]
        improvement = [row for row in group if row["classification_hint"] == "block_sampler_improvement"]
        out.append(
            {
                "family": family,
                "n_parameters": len(group),
                "d368_pass_count": sum(1 for row in group if row["d368_pass"]),
                "d370_pass_count": sum(1 for row in group if row["d370_pass"]),
                "mean_d368_rhat": float(np.mean([row["d368_rhat"] for row in group])),
                "mean_d370_rhat": float(np.mean([row["d370_rhat"] for row in group])),
                "persistent_chain_separation_count": len(persistent),
                "block_sampler_too_local_or_window_artifact_count": len(local),
                "block_sampler_regression_count": len(regression),
                "block_sampler_improvement_count": len(improvement),
                "worst_d370_parameter": max(group, key=lambda row: row["d370_rhat"])["parameter"],
                "worst_d370_rhat": max(row["d370_rhat"] for row in group),
            }
        )
    return out


def watched_rows(names: list[str], d368_chains: np.ndarray, d370_chains: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for label, chains in [("D368", d368_chains), ("D370", d370_chains)]:
        for name in WATCHED:
            if name not in names:
                continue
            values = chains[:, :, names.index(name)].reshape(-1)
            rows.append(
                {
                    "diagnostic": label,
                    "quantity": name,
                    "min": float(np.min(values)),
                    "q05": float(np.quantile(values, 0.05)),
                    "q50": float(np.quantile(values, 0.50)),
                    "q95": float(np.quantile(values, 0.95)),
                    "max": float(np.max(values)),
                    "near_zero_or_boundary_flag": bool(name in {"pac", "lamb_cbl", "sig_cbl", "sig_c", "sig_l"} and np.min(values) <= 1e-6),
                }
            )
        for a, b, quantity in [("rootb1", "rootb2", "rootb_gap"), ("rootk1", "rootk2", "rootk_gap")]:
            gap = np.abs(chains[:, :, names.index(a)] - chains[:, :, names.index(b)]).reshape(-1)
            rows.append(
                {
                    "diagnostic": label,
                    "quantity": quantity,
                    "min": float(np.min(gap)),
                    "q05": float(np.quantile(gap, 0.05)),
                    "q50": float(np.quantile(gap, 0.50)),
                    "q95": float(np.quantile(gap, 0.95)),
                    "max": float(np.max(gap)),
                    "near_zero_or_boundary_flag": bool(np.min(gap) < ROOT_GAP_MIN),
                }
            )
    return rows


def classify_route(
    parameter_rows_: list[dict[str, Any]],
    family_rows_: list[dict[str, Any]],
    watched_rows_: list[dict[str, Any]],
    d368_chain: dict[str, Any],
    d370_chain: dict[str, Any],
) -> dict[str, str]:
    n = len(parameter_rows_)
    persistent = sum(1 for row in parameter_rows_ if row["classification_hint"] == "persistent_chain_separation")
    local = sum(1 for row in parameter_rows_ if row["classification_hint"] == "block_sampler_too_local_or_window_artifact")
    regression = sum(1 for row in parameter_rows_ if row["classification_hint"] == "block_sampler_regression")
    improvement = sum(1 for row in parameter_rows_ if row["classification_hint"] == "block_sampler_improvement")
    d368_pass = sum(1 for row in parameter_rows_ if row["d368_pass"])
    d370_pass = sum(1 for row in parameter_rows_ if row["d370_pass"])
    root_flags = [
        row
        for row in watched_rows_
        if row["quantity"] in {"rootb_gap", "rootk_gap"} and bool(row["near_zero_or_boundary_flag"])
    ]
    boundary_flags = [
        row
        for row in watched_rows_
        if row["quantity"] not in {"rootb_gap", "rootk_gap"} and bool(row["near_zero_or_boundary_flag"])
    ]
    high_accept_d370 = d370_chain["acceptance_min"] >= 0.75 and d370_chain["acceptance_max"] <= 0.95
    broad_family = sum(1 for row in family_rows_ if row["d370_pass_count"] == 0 or row["persistent_chain_separation_count"] >= max(1, row["n_parameters"] // 3))
    evidence = (
        f"d368_pass={d368_pass}/{n}; d370_pass={d370_pass}/{n}; "
        f"persistent={persistent}; local_window={local}; regression={regression}; improvement={improvement}; "
        f"d370_acceptance=[{d370_chain['acceptance_min']:.3f},{d370_chain['acceptance_max']:.3f}]; "
        f"d370_best_gain={d370_chain['best_gain_max']:.6g}; root_flags={len(root_flags)}; "
        f"boundary_flags={len(boundary_flags)}; broad_family={broad_family}"
    )
    if root_flags and persistent <= max(8, n // 5):
        return {
            "route": "root_coordinate_accounting_candidate",
            "status": "root_transform_diagnostic_next",
            "evidence": evidence,
            "next_action": "Patch D372 root-gap/sum transformed diagnostic before more full-54 posterior runtime.",
            "nonclaim": "root-coordinate classifier only; no convergence or Appendix K replication",
        }
    if boundary_flags and persistent <= max(12, n // 3):
        return {
            "route": "boundary_support_candidate",
            "status": "source_prior_boundary_repair_next",
            "evidence": evidence,
            "next_action": "Patch D372 boundary/prior support repair focused on flagged parameters.",
            "nonclaim": "support-boundary classifier only; no convergence or Appendix K replication",
        }
    if high_accept_d370 and local + regression >= persistent and d370_chain["best_gain_max"] <= 0.5:
        return {
            "route": "scale_window_artifact_candidate",
            "status": "tuned_transformed_sampler_next",
            "evidence": evidence,
            "next_action": "Patch D372 tuned transformed/block sampler ladder with larger local scales and longer windows, still bounded.",
            "nonclaim": "sampler-tuning nomination only; no posterior validity claim",
        }
    if persistent >= max(18, n // 3) or broad_family >= 4:
        return {
            "route": "ridge_nonidentification_candidate",
            "status": "source_model_identification_audit_next",
            "evidence": evidence,
            "next_action": "Patch D372 source/model identification audit and report-level posterior-geometry blocker rather than blind longer chains.",
            "nonclaim": "ridge candidate only; needs source/code/likelihood audit before scientific verdict",
        }
    return {
        "route": "mixed_geometry_candidate",
        "status": "mixed_targeted_debug_next",
        "evidence": evidence,
        "next_action": "Patch D372 targeted diagnostics for the top failing parameters and families.",
        "nonclaim": "mixed classifier only; no convergence or Appendix K replication",
    }


def write_markdown(route: dict[str, str], family_rows_: list[dict[str, Any]], parameter_rows_: list[dict[str, Any]]) -> None:
    worst = sorted(parameter_rows_, key=lambda row: row["d370_rhat"], reverse=True)[:12]
    verdict = "D371_APPENDIX_K_GEOMETRY_CLASSIFIER_ROUTE_READY"
    PHASE_RESULT.write_text(
        "# D371 Phase Result: Appendix K Same-Start Scale/Geometry Classifier\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D371 compared the D368 all-at-once sampler and D370 block sampler after "
        "both started from the same D361 Appendix K point. It is a routing "
        "diagnostic, not a posterior-convergence run.\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route['route']}`\n"
        f"- Status: `{route['status']}`\n"
        f"- Evidence: {route['evidence']}\n"
        f"- Next action: {route['next_action']}\n\n"
        "## Family Summary\n\n"
        + "\n".join(
            f"- `{row['family']}`: D368 pass `{row['d368_pass_count']}/{row['n_parameters']}`, "
            f"D370 pass `{row['d370_pass_count']}/{row['n_parameters']}`, "
            f"persistent separation `{row['persistent_chain_separation_count']}`, "
            f"local/window `{row['block_sampler_too_local_or_window_artifact_count']}`, "
            f"worst D370 `{row['worst_d370_parameter']}` = `{row['worst_d370_rhat']}`"
            for row in family_rows_
        )
        + "\n\n## Worst D370 Parameters\n\n"
        + "\n".join(
            f"- `{row['parameter']}` ({row['family']}): D368 R-hat `{row['d368_rhat']}`, "
            f"D370 R-hat `{row['d370_rhat']}`, hint `{row['classification_hint']}`"
            for row in worst
        )
        + "\n\n## Nonclaims\n\n"
        "D371 does not certify posterior convergence, Appendix K replication, "
        "Dynare agreement, final BGS truth, paper-error proof, or committee "
        "readiness. It only selects the next debugging branch.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D371\n\n"
        f"Verdict: `D371_APPENDIX_K_GEOMETRY_CLASSIFIER_ROUTE_READY`.\n\n"
        f"{route['evidence']}\n\n"
        f"Route: `{route['route']}`.\n\n"
        f"Next: {route['next_action']}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D371 Node: Appendix K Geometry Classifier\n\n"
        "D371 classified D368/D370 same-start full-54 sampler failures.\n\n"
        f"Route: `{route['route']}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D371",
        "objective": "Appendix K same-start scale/geometry classifier",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_posterior_convergence", "no_appendix_k_replication", "no_final_bgs_truth"],
    }
    try:
        required = [PLAN, D368_DRAWS, D370_DRAWS, D368_RHAT, D370_RHAT, D368_CHAIN, D370_CHAIN, D369_FAMILY, D370_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d370_result = json.loads(D370_RESULT.read_text(encoding="utf-8"))
        if d370_result.get("route", {}).get("status") != "runs_no_breakthrough":
            raise RuntimeError("D370 did not provide expected runs_no_breakthrough status")
        names368, chains368, lprobs368, seeds368 = load_draws(D368_DRAWS)
        names370, chains370, lprobs370, seeds370 = load_draws(D370_DRAWS)
        if names368 != names370:
            raise RuntimeError("D368/D370 parameter ordering mismatch")
        if chains368.ndim != 3 or chains370.ndim != 3:
            raise RuntimeError("draw archives must be 3D")
        if chains368.shape[2] != 54 or chains370.shape[2] != 54:
            raise RuntimeError(f"expected 54 dimensions, got {chains368.shape[2]} and {chains370.shape[2]}")
        d368_chain = chain_summary(D368_CHAIN)
        d370_chain = chain_summary(D370_CHAIN)
        d368_rhat = rhat_map(D368_RHAT)
        d370_rhat = rhat_map(D370_RHAT)
        families = family_map(D369_FAMILY, names368)
        rows = parameter_rows(names368, chains368, chains370, d368_rhat, d370_rhat, families)
        fam_rows = family_rows(rows)
        watch_rows = watched_rows(names368, chains368, chains370)
        route = classify_route(rows, fam_rows, watch_rows, d368_chain, d370_chain)
        write_tsv(PARAMETER_TSV, rows, list(rows[0].keys()))
        write_tsv(FAMILY_TSV, fam_rows, list(fam_rows[0].keys()))
        write_tsv(WATCHED_TSV, watch_rows, list(watch_rows[0].keys()))
        write_tsv(ROUTE_TSV, [{**route, "phase": "D371"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(route, fam_rows, rows)
        result.update(
            {
                "verdict": "D371_APPENDIX_K_GEOMETRY_CLASSIFIER_ROUTE_READY",
                "elapsed_seconds": time.time() - started,
                "d368_shape": chains368.shape,
                "d370_shape": chains370.shape,
                "d368_chain_summary": d368_chain,
                "d370_chain_summary": d370_chain,
                "route": route,
                "counts": {
                    "d368_pass_count": sum(1 for row in rows if row["d368_pass"]),
                    "d370_pass_count": sum(1 for row in rows if row["d370_pass"]),
                    "persistent_chain_separation_count": sum(1 for row in rows if row["classification_hint"] == "persistent_chain_separation"),
                    "block_sampler_too_local_or_window_artifact_count": sum(1 for row in rows if row["classification_hint"] == "block_sampler_too_local_or_window_artifact"),
                    "block_sampler_regression_count": sum(1 for row in rows if row["classification_hint"] == "block_sampler_regression"),
                    "block_sampler_improvement_count": sum(1 for row in rows if row["classification_hint"] == "block_sampler_improvement"),
                },
                "artifacts": {
                    "parameter_geometry": rel(PARAMETER_TSV),
                    "family_summary": rel(FAMILY_TSV),
                    "watched_checks": rel(WATCHED_TSV),
                    "route": rel(ROUTE_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_readout": rel(SENIOR_READOUT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D371_APPENDIX_K_GEOMETRY_CLASSIFIER_BLOCKED",
                "elapsed_seconds": time.time() - started,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-24:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("parameter_geometry", PARAMETER_TSV),
        ("family_summary", FAMILY_TSV),
        ("watched_checks", WATCHED_TSV),
        ("route", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
        ("result_json", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    result["artifact_manifest"] = rel(MANIFEST_TSV)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

