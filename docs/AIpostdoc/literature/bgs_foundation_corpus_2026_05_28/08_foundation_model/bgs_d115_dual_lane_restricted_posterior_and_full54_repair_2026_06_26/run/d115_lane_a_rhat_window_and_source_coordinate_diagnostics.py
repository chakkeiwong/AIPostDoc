#!/usr/bin/env python3
"""D115-A2 R-hat window and source-coordinate diagnostics for Lane A.

This script analyzes the completed D115-A1 HDF backend. It does not rerun MCMC
and does not change the model. The goal is to localize whether the D115-A1
posterior-gate failure is mainly early-window drift/root-coordinate accounting
or persistent restricted-posterior geometry.
"""

from __future__ import annotations

import csv
import importlib.util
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

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115_A1_RESULT = RUN / "d115_lane_a_restricted_dime_posterior_protocol_result.json"
D115_A1_BACKEND = RUN / "output/d115_lane_a_restricted_dime_96w512.h5"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_d115_lane_a.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d115_lane_a.csv"
LOCAL_MODE = LOCAL / "d115_lane_a_d75d_mode.mat"

RESULT_JSON = RUN / "d115_lane_a_rhat_window_and_source_coordinate_diagnostics_result.json"
WINDOW_RHAT_TSV = RUN / "d115_lane_a_window_rhat.tsv"
SOURCE_COORD_TSV = RUN / "d115_lane_a_source_coordinate_window_rhat.tsv"
WINDOW_SUMMARY_TSV = RUN / "d115_lane_a_window_summary.tsv"
TOP_OFFENDERS_TSV = RUN / "d115_lane_a_window_top_offenders.tsv"
NODE_CARD = PKG / "node_cards/d115_node_a2_rhat_window_and_source_coordinate_diagnostics.md"

EXPECTED_NDIM = 45
PASS_RHAT_MAX = 1.20
WINDOWS = [
    ("full", 0.0, 1.0),
    ("drop25", 0.25, 1.0),
    ("drop50", 0.50, 1.0),
    ("last25", 0.75, 1.0),
    ("first50", 0.0, 0.50),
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
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def setup_wrapper(d110):
    d91 = load_module(D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py", "d115_a2_d91_runner")
    d91.LOCAL_YAML = LOCAL_YAML
    d91.LOCAL_DATA = LOCAL_DATA
    d91.LOCAL_MODE = LOCAL_MODE
    d91.COMPAT_PATH = RUN / "d115_lane_a2_compatibility_shim_report.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from pydsge import DSGE
    from emcwrap.tools import get_prior as get_emc_prior

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, {
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
        "ndim": int(getattr(mod, "ndim")),
        "n_priors": len(names),
        "projection_complete": projection_complete,
        "projection_missing": projection_missing,
        "raw_mode_logprob": float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")),
    }


def window_slice(n_steps: int, start_frac: float, end_frac: float) -> slice:
    start = int(math.floor(n_steps * start_frac))
    end = int(math.floor(n_steps * end_frac))
    start = max(0, min(start, n_steps - 2))
    end = max(start + 2, min(end, n_steps))
    return slice(start, end)


def compute_window_rows(d110, raw_chain: np.ndarray, log_prob: np.ndarray, names: list[str]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    rhat_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    top_rows: list[dict[str, Any]] = []
    n_steps = raw_chain.shape[0]
    for window_id, start_frac, end_frac in WINDOWS:
        sl = window_slice(n_steps, start_frac, end_frac)
        window_rhats: list[tuple[str, float]] = []
        for idx, name in enumerate(names):
            rhat = d110.split_rhat(raw_chain[sl, :, idx])
            window_rhats.append((name, rhat))
            rhat_rows.append({"window": window_id, "parameter": name, "split_rhat": rhat})
        finite = [value for _, value in window_rhats if math.isfinite(value)]
        top = sorted(window_rhats, key=lambda item: item[1] if math.isfinite(item[1]) else -math.inf, reverse=True)[:15]
        for rank, (name, value) in enumerate(top, start=1):
            top_rows.append({"window": window_id, "rank": rank, "parameter": name, "split_rhat": value})
        lp = log_prob[sl, :]
        summary_rows.append(
            {
                "window": window_id,
                "start_step": sl.start,
                "end_step": sl.stop,
                "n_steps": sl.stop - sl.start,
                "log_prob_finite_count": int(np.isfinite(lp).sum()),
                "log_prob_total_count": int(lp.size),
                "log_prob_min": float(np.nanmin(lp)),
                "log_prob_max": float(np.nanmax(lp)),
                "split_rhat_max": max(finite) if finite else math.nan,
                "split_rhat_above_1p1_count": int(sum(1 for value in finite if value > 1.1)),
                "split_rhat_above_1p2_count": int(sum(1 for value in finite if value > PASS_RHAT_MAX)),
                "top10": ",".join(name for name, _ in top[:10]),
            }
        )
    return rhat_rows, summary_rows, top_rows


def compute_source_coord_rows(d110, coord_series: dict[str, np.ndarray]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    coord_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    n_steps = next(iter(coord_series.values())).shape[0]
    for window_id, start_frac, end_frac in WINDOWS:
        sl = window_slice(n_steps, start_frac, end_frac)
        values: list[float] = []
        for name, series in coord_series.items():
            rhat = d110.split_rhat(series[sl, :])
            values.append(rhat)
            coord_rows.append({"window": window_id, "source_coordinate": name, "split_rhat": rhat})
        finite = [value for value in values if math.isfinite(value)]
        summary_rows.append(
            {
                "window": window_id,
                "source_coordinate_split_rhat_max": max(finite) if finite else math.nan,
                "source_coordinate_split_rhat_above_1p2_count": int(sum(1 for value in finite if value > PASS_RHAT_MAX)),
            }
        )
    return coord_rows, summary_rows


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D115-A2",
        "lane": "Lane A restricted posterior protocol",
        "objective": "localize D115-A1 R-hat failure by burn-in windows and source coordinates",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "pass_thresholds": {"post_burn_split_rhat_max": PASS_RHAT_MAX},
        "non_claims": [
            "post_hoc_chain_analysis_only",
            "no_new_mcmc_runtime",
            "no_posterior_validity_claim",
            "no_full_54_parameter_model",
            "no_active_lamb_cbl_repair",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        if not D115_A1_RESULT.exists() or not D115_A1_BACKEND.exists():
            result["verdict"] = "D115_A2_BLOCKED_MISSING_A1_ARTIFACT"
            result["missing"] = {"a1_result": not D115_A1_RESULT.exists(), "a1_backend": not D115_A1_BACKEND.exists()}
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        a1 = json.loads(D115_A1_RESULT.read_text(encoding="utf-8"))
        result["d115_a1_verdict"] = a1.get("verdict")
        result["d115_a1_summary"] = a1.get("summary", {})

        d110 = load_module(D110_RUNNER, "d115_a2_d110_runner")
        wrapper, names, setup = setup_wrapper(d110)
        result["setup"] = setup
        if setup["ndim"] != EXPECTED_NDIM or setup["n_priors"] != EXPECTED_NDIM or not setup["projection_complete"]:
            result["verdict"] = "D115_A2_BLOCKED_SETUP_GATE_FAILED"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        with h5py.File(D115_A1_BACKEND, "r") as handle:
            coord_chain = np.asarray(handle["mcmc/chain"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
            accepted = np.asarray(handle["mcmc/accepted"])
        raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(coord_chain)
        result["backend"] = {
            "path": rel(D115_A1_BACKEND),
            "chain_shape": list(coord_chain.shape),
            "log_prob_shape": list(log_prob.shape),
            "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
            "accepted_moves": int(np.asarray(accepted).sum()),
        }
        if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
            result["verdict"] = "D115_A2_BLOCKED_BACKEND_GATE_FAILED"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        rhat_rows, window_summary_rows, top_rows = compute_window_rows(d110, raw_chain, log_prob, names)
        coord_rows, coord_summary_rows = compute_source_coord_rows(d110, coord_series)
        coord_summary_by_window = {row["window"]: row for row in coord_summary_rows}
        for row in window_summary_rows:
            row.update(coord_summary_by_window.get(row["window"], {}))
        write_tsv(WINDOW_RHAT_TSV, rhat_rows, ["window", "parameter", "split_rhat"])
        write_tsv(SOURCE_COORD_TSV, coord_rows, ["window", "source_coordinate", "split_rhat"])
        write_tsv(WINDOW_SUMMARY_TSV, window_summary_rows, list(window_summary_rows[0].keys()))
        write_tsv(TOP_OFFENDERS_TSV, top_rows, ["window", "rank", "parameter", "split_rhat"])

        summaries = {row["window"]: row for row in window_summary_rows}
        post = summaries["drop50"]
        last = summaries["last25"]
        post_raw_pass = float(post["split_rhat_max"]) <= PASS_RHAT_MAX
        post_source_pass = float(post["source_coordinate_split_rhat_max"]) <= PASS_RHAT_MAX
        last_raw_pass = float(last["split_rhat_max"]) <= PASS_RHAT_MAX
        last_source_pass = float(last["source_coordinate_split_rhat_max"]) <= PASS_RHAT_MAX
        result["window_summaries"] = window_summary_rows
        result["decision"] = {
            "drop50_raw_pass": post_raw_pass,
            "drop50_source_coordinate_pass": post_source_pass,
            "last25_raw_pass": last_raw_pass,
            "last25_source_coordinate_pass": last_source_pass,
        }
        if post_raw_pass and post_source_pass and last_raw_pass and last_source_pass:
            result["verdict"] = "D115_LANE_A_RHAT_FAILURE_LOCALIZED_TO_EARLY_WINDOW_NOMINATE_CONFIRMATORY_RUNG"
            result["next_frontier"] = "LANE_A_EXPAND_NOW_BOUNDED_CONFIRMATORY_POSTERIOR_RUNG"
        else:
            result["verdict"] = "D115_LANE_A_POSTERIOR_MIXING_BLOCKED_BY_PERSISTENT_GEOMETRY"
            result["next_frontier"] = "LANE_A_RECORD_BLOCKER_THEN_PROCEED_TO_LANE_B"

        NODE_CARD.write_text(
            "# D115 Node A2: R-hat Window And Source-Coordinate Diagnostics\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Drop-50 raw max split R-hat: `{post['split_rhat_max']}`.\n\n"
            f"Drop-50 source-coordinate max split R-hat: `{post['source_coordinate_split_rhat_max']}`.\n\n"
            f"Last-25 raw max split R-hat: `{last['split_rhat_max']}`.\n\n"
            f"Last-25 source-coordinate max split R-hat: `{last['source_coordinate_split_rhat_max']}`.\n\n"
            "This is Lane A only and does not certify posterior validity, full-54 BGS, "
            "active `lamb_cbl`, or final BGS truth.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_a2", exc)
        result["verdict"] = "D115_A2_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_A_EXPAND_NOW_A2_REPAIR"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
