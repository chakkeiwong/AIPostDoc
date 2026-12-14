#!/usr/bin/env python3
"""D117-A1 no-new-MCMC diagnostic-contract audit.

This node asks whether walker-wise split R-hat was a valid primary gate for
emcee/DIME ensemble outputs in D115/D116. It inspects local installed sampler
code and recomputes no-new-MCMC diagnostics on existing backends.
"""

from __future__ import annotations

import ast
import csv
import json
import math
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"

LANE_A_BACKEND = D115 / "run/output/d115_lane_a_restricted_dime_96w512.h5"
B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
LANE_A_RESULT = D115 / "run/d115_lane_a_restricted_dime_posterior_protocol_result.json"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"

RESULT_JSON = RUN / "d117_a1_ensemble_diagnostic_contract_audit_result.json"
SOURCE_TSV = RUN / "d117_a1_sampler_code_contract_sources.tsv"
BACKEND_TSV = RUN / "d117_a1_backend_diagnostic_contract_summary.tsv"
PARAM_TSV = RUN / "d117_a1_parameter_diagnostic_contract_summary.tsv"
NODE_CARD = NODE_CARDS / "d117_node_a1_ensemble_diagnostic_contract_audit.md"

PASS_RHAT_MAX = 1.20
EXPECTED_NDIM = 45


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
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def split_rhat(values: np.ndarray) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2 or values.shape[0] < 4 or values.shape[1] < 2:
        return math.nan
    half = values.shape[0] // 2
    split = np.concatenate([values[:half, :].T, values[-half:, :].T], axis=0)
    n = split.shape[1]
    if n < 2:
        return math.nan
    chain_means = split.mean(axis=1)
    chain_vars = split.var(axis=1, ddof=1)
    w = chain_vars.mean()
    if not math.isfinite(w) or w <= 0:
        return math.nan
    b = n * chain_means.var(ddof=1)
    var_hat = ((n - 1) / n) * w + b / n
    return float(math.sqrt(max(var_hat / w, 0.0)))


def rough_integrated_time(values: np.ndarray, max_lag: int | None = None) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2:
        return math.nan
    n_steps, n_walkers = values.shape
    if n_steps < 8 or n_walkers < 2:
        return math.nan
    max_lag = min(max_lag or (n_steps // 2), n_steps - 2)
    centered = values - np.nanmean(values, axis=0, keepdims=True)
    var0 = np.nanmean(centered * centered)
    if not math.isfinite(var0) or var0 <= 0:
        return math.nan
    rho_sum = 0.0
    for lag in range(1, max_lag + 1):
        cov = np.nanmean(centered[:-lag, :] * centered[lag:, :])
        rho = float(cov / var0)
        if not math.isfinite(rho) or rho <= 0.0:
            break
        rho_sum += rho
    return float(max(1.0 + 2.0 * rho_sum, 1.0))


def code_contract_sources() -> tuple[list[dict[str, Any]], dict[str, str]]:
    site_packages = Path(sys.prefix) / "lib/python3.8/site-packages"
    paths = {
        "pydsge_mcmc": site_packages / "pydsge/mcmc.py",
        "emcwrap_sampler": site_packages / "emcwrap/sampler.py",
        "emcwrap_moves": site_packages / "emcwrap/moves.py",
        "emcee_package": site_packages / "emcee/__init__.py",
    }
    rows: list[dict[str, Any]] = []
    evidence: dict[str, str] = {}
    for role, path in paths.items():
        text = path.read_text(encoding="utf-8", errors="replace")
        lowered = text.lower()
        has_rhat_gate = any(
            token in lowered
            for token in [
                "rhat",
                "r-hat",
                "r_hat",
                "gelman_rubin",
                "gelman-rubin",
                "potential scale reduction",
                "psrf",
            ]
        )
        rows.append(
            {
                "role": role,
                "path": rel(path),
                "has_integrated_time": "integrated_time" in text,
                "has_rhat_gate": has_rhat_gate,
                "has_gelman_reference": "gelman" in lowered,
                "has_ensemble_sampler": "EnsembleSampler" in text,
                "has_dime_move": "DIMEMove" in text,
                "has_walker_language": "walker" in lowered or "nwalk" in lowered or "nchain" in lowered,
            }
        )
        if role == "pydsge_mcmc":
            evidence["pydsge_mcmc"] = "integrated_time" if "integrated_time" in text else "missing_integrated_time"
        if role == "emcwrap_sampler":
            evidence["emcwrap_sampler"] = "integrated_time" if "integrated_time" in text else "missing_integrated_time"
        if role == "emcwrap_moves":
            evidence["emcwrap_moves"] = "coupled_dime" if all(s in text for s in ["update_proposal_dist", "x[i0 % nchain]", "aimh_prob"]) else "unclear_dime"
    return rows, evidence


def ast_source_locations(path: Path, wanted: list[str]) -> dict[str, int]:
    tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    rows: dict[str, int] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in wanted:
            rows[node.name] = int(node.lineno)
    return rows


def backend_diagnostics(label: str, backend: Path, prior_names: list[str] | None) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    with h5py.File(backend, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    if chain.ndim != 3 or chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"{label} backend dimension mismatch: {chain.shape}")
    names = prior_names or [f"theta_{idx:02d}" for idx in range(chain.shape[-1])]
    param_rows: list[dict[str, Any]] = []
    tau_values: list[float] = []
    rhat_values: list[float] = []
    for idx, name in enumerate(names):
        series = chain[:, :, idx]
        rhat = split_rhat(series)
        tau = rough_integrated_time(series)
        tau_values.append(tau)
        rhat_values.append(rhat)
        param_rows.append(
            {
                "backend_label": label,
                "parameter": name,
                "walker_split_rhat": rhat,
                "rough_integrated_time": tau,
                "nsteps_over_50tau": float(chain.shape[0] / (50.0 * tau)) if math.isfinite(tau) and tau > 0 else math.nan,
                "mean": float(np.nanmean(series)),
                "sd": float(np.nanstd(series)),
                "q05": float(np.nanquantile(series, 0.05)),
                "q50": float(np.nanquantile(series, 0.50)),
                "q95": float(np.nanquantile(series, 0.95)),
            }
        )
    finite_tau = [v for v in tau_values if math.isfinite(v)]
    finite_rhat = [v for v in rhat_values if math.isfinite(v)]
    backend_row = {
        "backend_label": label,
        "backend": rel(backend),
        "chain_shape": json.dumps(list(chain.shape)),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
        "walker_split_rhat_max": max(finite_rhat) if finite_rhat else math.nan,
        "walker_split_rhat_above_1p2_count": int(sum(1 for value in finite_rhat if value > PASS_RHAT_MAX)),
        "rough_tau_min": min(finite_tau) if finite_tau else math.nan,
        "rough_tau_max": max(finite_tau) if finite_tau else math.nan,
        "min_nsteps_over_50tau": min((chain.shape[0] / (50.0 * value) for value in finite_tau if value > 0), default=math.nan),
        "rough_tau_over_nsteps_max": max((value / chain.shape[0] for value in finite_tau), default=math.nan),
    }
    return backend_row, param_rows


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D117-A1",
        "objective": "audit diagnostic contract for emcee/DIME ensemble backends",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_new_mcmc",
            "no_posterior_validity",
            "no_final_bgs_code",
            "no_final_bgs_doc",
            "no_active_lamb_cbl_repair",
            "no_full_54_parameter_model",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }

    missing = [rel(path) for path in [LANE_A_BACKEND, B16_BACKEND, LANE_A_RESULT, B16_RESULT] if not path.exists()]
    result["missing_inputs"] = missing
    if missing:
        result["verdict"] = "D117_A1_BLOCKED_MISSING_PARENT_ARTIFACTS"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    lane_a = load_json(LANE_A_RESULT)
    b16 = load_json(B16_RESULT)
    names = lane_a.get("prior_names")
    if not isinstance(names, list) or len(names) != EXPECTED_NDIM:
        names = None

    source_rows, code_evidence = code_contract_sources()
    try:
        site_packages = Path(sys.prefix) / "lib/python3.8/site-packages"
        source_locations = {
            "pydsge_mcmc": ast_source_locations(site_packages / "pydsge/mcmc.py", ["mcmc"]),
            "emcwrap_sampler": ast_source_locations(site_packages / "emcwrap/sampler.py", ["run_mcmc"]),
            "emcwrap_moves": ast_source_locations(site_packages / "emcwrap/moves.py", ["DIMEMove", "update_proposal_dist", "get_proposal"]),
        }
    except Exception as exc:  # noqa: BLE001
        source_locations = {"error": {"message": str(exc)}}
    write_tsv(
        SOURCE_TSV,
        source_rows,
        [
            "role",
            "path",
            "has_integrated_time",
            "has_rhat_gate",
            "has_gelman_reference",
            "has_ensemble_sampler",
            "has_dime_move",
            "has_walker_language",
        ],
    )

    backend_rows: list[dict[str, Any]] = []
    param_rows: list[dict[str, Any]] = []
    for label, backend in [("lane_a_restricted", LANE_A_BACKEND), ("lane_b_b16", B16_BACKEND)]:
        backend_row, rows = backend_diagnostics(label, backend, names)
        backend_rows.append(backend_row)
        param_rows.extend(rows)
    write_tsv(BACKEND_TSV, backend_rows, list(backend_rows[0].keys()))
    write_tsv(
        PARAM_TSV,
        param_rows,
        ["backend_label", "parameter", "walker_split_rhat", "rough_integrated_time", "nsteps_over_50tau", "mean", "sd", "q05", "q50", "q95"],
    )

    local_code_uses_tau = code_evidence.get("pydsge_mcmc") == "integrated_time" and code_evidence.get("emcwrap_sampler") == "integrated_time"
    dime_couples_walkers = code_evidence.get("emcwrap_moves") == "coupled_dime"
    code_has_no_rhat = not any(bool(row["has_rhat_gate"]) for row in source_rows if row["role"] in {"pydsge_mcmc", "emcwrap_sampler", "emcwrap_moves"})
    old_gate_demoted = bool(local_code_uses_tau and dime_couples_walkers and code_has_no_rhat)

    result["code_evidence"] = code_evidence
    result["source_locations"] = source_locations
    result["backend_summaries"] = backend_rows
    result["artifacts"] = {
        "source_tsv": rel(SOURCE_TSV),
        "backend_tsv": rel(BACKEND_TSV),
        "parameter_tsv": rel(PARAM_TSV),
    }
    result["diagnostic_contract_decision"] = {
        "local_code_uses_integrated_time": local_code_uses_tau,
        "dime_couples_walkers": dime_couples_walkers,
        "local_sampler_code_has_no_rhat_gate": code_has_no_rhat,
        "walker_split_rhat_primary_gate_status": "EXPLANATORY_ONLY_DEMOTED" if old_gate_demoted else "NOT_DEMOTED",
    }

    if old_gate_demoted:
        result["verdict"] = "D117_A1_WALKER_RHAT_GATE_DEMOTED_TO_EXPLANATORY_ONLY"
        result["next_frontier"] = "D117_A2_LANE_A_INDEPENDENT_REPLICATE_PREFLIGHT"
    else:
        result["verdict"] = "D117_A1_WALKER_RHAT_GATE_NOT_DEMOTED"
        result["next_frontier"] = "D117_CLOSE_METHOD_GEOMETRY_BLOCKER_OR_CLAUDE_REVIEW"

    NODE_CARD.write_text(
        "# D117 Node A1: Ensemble Diagnostic Contract Audit\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "The old walker-wise split R-hat gate is "
        f"`{result['diagnostic_contract_decision']['walker_split_rhat_primary_gate_status']}`.\n\n"
        f"Next frontier: `{result['next_frontier']}`.\n\n"
        "This is a no-new-MCMC audit. It does not certify posterior validity, final code, "
        "final document, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness.\n",
        encoding="utf-8",
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
