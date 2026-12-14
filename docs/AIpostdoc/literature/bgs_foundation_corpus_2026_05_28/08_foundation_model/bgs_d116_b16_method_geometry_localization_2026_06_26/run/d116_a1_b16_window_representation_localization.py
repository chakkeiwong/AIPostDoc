#!/usr/bin/env python3
"""D116-A1 no-new-MCMC localization of the D115-B16 backend.

This script reads the B16 recentered DIME backend and asks whether the R-hat
failure is an early-window effect, a root-label coordinate artifact, a
localized offender block, or persistent posterior/method geometry.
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
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"

B5_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"
B5_MODE = D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"
B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
B17_RESULT = D115 / "run/d115_lane_b17_sorted_root_transform_quotient_audit_result.json"

RESULT_JSON = RUN / "d116_a1_b16_window_representation_localization_result.json"
WINDOW_SUMMARY_TSV = RUN / "d116_a1_window_summary.tsv"
RAW_RHAT_TSV = RUN / "d116_a1_raw_sorted_window_rhat.tsv"
ORIG_COORD_RHAT_TSV = RUN / "d116_a1_original_coordinate_window_rhat.tsv"
CANON_COORD_RHAT_TSV = RUN / "d116_a1_canonical_coordinate_window_rhat.tsv"
SOURCE_COORD_RHAT_TSV = RUN / "d116_a1_source_coordinate_window_rhat.tsv"
TOP_OFFENDERS_TSV = RUN / "d116_a1_top_offenders_by_representation.tsv"
NODE_CARD = NODE_CARDS / "d116_node_a1_b16_window_representation_localization.md"

EXPECTED_NDIM = 45
PASS_RHAT_MAX = 1.20
WINDOWS = [
    ("full", 0.0, 1.0),
    ("drop25", 0.25, 1.0),
    ("drop50", 0.50, 1.0),
    ("last25", 0.75, 1.0),
    ("first50", 0.0, 0.50),
]
ROOT_COORDS = {"rootb1", "rootb2", "rootk1", "rootk2"}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-60:]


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


def window_slice(n_steps: int, start_frac: float, end_frac: float) -> slice:
    start = int(math.floor(n_steps * start_frac))
    end = int(math.floor(n_steps * end_frac))
    start = max(0, min(start, n_steps - 2))
    end = max(start + 2, min(end, n_steps))
    return slice(start, end)


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d116_a1_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, names, loaded


def canonical_coord(wrapper, sorted_raw: np.ndarray) -> np.ndarray:
    flat = sorted_raw.reshape(-1, sorted_raw.shape[-1])
    canon = np.asarray([wrapper.raw_to_coord(row) for row in flat], dtype=float)
    return canon.reshape(sorted_raw.shape)


def rhat_rows_for_representation(
    values: np.ndarray,
    names: list[str],
    representation: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    rhat_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    top_rows: list[dict[str, Any]] = []
    n_steps = values.shape[0]
    for window_id, start_frac, end_frac in WINDOWS:
        sl = window_slice(n_steps, start_frac, end_frac)
        window_rhats: list[tuple[str, float]] = []
        for idx, name in enumerate(names):
            rhat = split_rhat(values[sl, :, idx])
            window_rhats.append((name, rhat))
            rhat_rows.append({"representation": representation, "window": window_id, "parameter": name, "split_rhat": rhat})
        finite = [value for _, value in window_rhats if math.isfinite(value)]
        top = sorted(window_rhats, key=lambda item: item[1] if math.isfinite(item[1]) else -math.inf, reverse=True)[:15]
        for rank, (name, value) in enumerate(top, start=1):
            top_rows.append({"representation": representation, "window": window_id, "rank": rank, "parameter": name, "split_rhat": value})
        summary_rows.append(
            {
                "representation": representation,
                "window": window_id,
                "split_rhat_max": max(finite) if finite else math.nan,
                "split_rhat_above_1p1_count": int(sum(1 for value in finite if value > 1.1)),
                "split_rhat_above_1p2_count": int(sum(1 for value in finite if value > PASS_RHAT_MAX)),
                "top10": ",".join(name for name, _ in top[:10]),
            }
        )
    return rhat_rows, summary_rows, top_rows


def source_coordinate_rows(source_series: dict[str, np.ndarray]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    coord_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    top_rows: list[dict[str, Any]] = []
    n_steps = next(iter(source_series.values())).shape[0]
    for window_id, start_frac, end_frac in WINDOWS:
        sl = window_slice(n_steps, start_frac, end_frac)
        window_rhats: list[tuple[str, float]] = []
        for name, series in source_series.items():
            rhat = split_rhat(series[sl, :])
            window_rhats.append((name, rhat))
            coord_rows.append({"representation": "source_root_coeff", "window": window_id, "parameter": name, "split_rhat": rhat})
        finite = [value for _, value in window_rhats if math.isfinite(value)]
        top = sorted(window_rhats, key=lambda item: item[1] if math.isfinite(item[1]) else -math.inf, reverse=True)
        for rank, (name, value) in enumerate(top, start=1):
            top_rows.append({"representation": "source_root_coeff", "window": window_id, "rank": rank, "parameter": name, "split_rhat": value})
        summary_rows.append(
            {
                "representation": "source_root_coeff",
                "window": window_id,
                "split_rhat_max": max(finite) if finite else math.nan,
                "split_rhat_above_1p1_count": int(sum(1 for value in finite if value > 1.1)),
                "split_rhat_above_1p2_count": int(sum(1 for value in finite if value > PASS_RHAT_MAX)),
                "top10": ",".join(name for name, _ in top[:10]),
            }
        )
    return coord_rows, summary_rows, top_rows


def logprob_summary(log_prob: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    n_steps = log_prob.shape[0]
    for window_id, start_frac, end_frac in WINDOWS:
        sl = window_slice(n_steps, start_frac, end_frac)
        lp = log_prob[sl, :]
        rows.append(
            {
                "representation": "log_prob",
                "window": window_id,
                "split_rhat_max": "",
                "split_rhat_above_1p1_count": "",
                "split_rhat_above_1p2_count": "",
                "top10": "",
                "start_step": sl.start,
                "end_step": sl.stop,
                "n_steps": sl.stop - sl.start,
                "log_prob_finite_count": int(np.isfinite(lp).sum()),
                "log_prob_total_count": int(lp.size),
                "log_prob_min": float(np.nanmin(lp)),
                "log_prob_max": float(np.nanmax(lp)),
            }
        )
    return rows


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D116-A1",
        "objective": "no-new-MCMC B16 window and representation localization",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "pass_thresholds": {"split_rhat_max": PASS_RHAT_MAX},
        "non_claims": [
            "no_new_mcmc_runtime",
            "post_hoc_backend_localization_only",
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
    try:
        missing = [rel(path) for path in (D91_RUNNER, D110_RUNNER, B5_YAML, B5_DATA, B5_MODE, B16_RESULT, B16_BACKEND, B17_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D116_A1_BLOCKED_MISSING_D115_ARTIFACTS"
            result["missing"] = missing
            return
        b16 = json.loads(B16_RESULT.read_text(encoding="utf-8"))
        b17 = json.loads(B17_RESULT.read_text(encoding="utf-8"))
        result["b16_verdict"] = b16.get("verdict")
        result["b17_verdict"] = b17.get("verdict")
        d91 = load_module(D91_RUNNER, "d116_a1_d91_runner")
        d110 = load_module(D110_RUNNER, "d116_a1_d110_runner")
        wrapper, names, loaded = setup_wrapper(d91, d110)
        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
            "prior_names": ",".join(names),
        }
        with h5py.File(B16_BACKEND, "r") as handle:
            coord_chain = np.asarray(handle["mcmc/chain"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
            accepted = np.asarray(handle["mcmc/accepted"])
        if coord_chain.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
            result["verdict"] = "D116_A1_BLOCKED_B16_BACKEND_GATE_FAILED"
            result["backend_shape"] = list(coord_chain.shape)
            return
        raw_sorted, source_series = wrapper.raw_chain_from_coord_chain(coord_chain)
        canon_coord = canonical_coord(wrapper, raw_sorted)

        raw_rows, raw_summary, raw_top = rhat_rows_for_representation(raw_sorted, names, "raw_sorted")
        orig_rows, orig_summary, orig_top = rhat_rows_for_representation(coord_chain, names, "original_coord")
        canon_rows, canon_summary, canon_top = rhat_rows_for_representation(canon_coord, names, "canonical_coord")
        source_rows, source_summary, source_top = source_coordinate_rows(source_series)
        summary_rows = raw_summary + orig_summary + canon_summary + source_summary + logprob_summary(log_prob)
        summary_fields = [
            "representation",
            "window",
            "split_rhat_max",
            "split_rhat_above_1p1_count",
            "split_rhat_above_1p2_count",
            "top10",
            "start_step",
            "end_step",
            "n_steps",
            "log_prob_finite_count",
            "log_prob_total_count",
            "log_prob_min",
            "log_prob_max",
        ]
        write_tsv(WINDOW_SUMMARY_TSV, summary_rows, summary_fields)
        write_tsv(RAW_RHAT_TSV, raw_rows, ["representation", "window", "parameter", "split_rhat"])
        write_tsv(ORIG_COORD_RHAT_TSV, orig_rows, ["representation", "window", "parameter", "split_rhat"])
        write_tsv(CANON_COORD_RHAT_TSV, canon_rows, ["representation", "window", "parameter", "split_rhat"])
        write_tsv(SOURCE_COORD_RHAT_TSV, source_rows, ["representation", "window", "parameter", "split_rhat"])
        write_tsv(TOP_OFFENDERS_TSV, raw_top + orig_top + canon_top + source_top, ["representation", "window", "rank", "parameter", "split_rhat"])

        def max_for(rep: str, window: str) -> float:
            for row in summary_rows:
                if row["representation"] == rep and row["window"] == window:
                    value = row["split_rhat_max"]
                    return float(value) if value != "" else math.nan
            return math.nan

        full_raw = max_for("raw_sorted", "full")
        drop50_raw = max_for("raw_sorted", "drop50")
        last25_raw = max_for("raw_sorted", "last25")
        full_source = max_for("source_root_coeff", "full")
        drop50_source = max_for("source_root_coeff", "drop50")
        full_canon = max_for("canonical_coord", "full")
        last25_canon = max_for("canonical_coord", "last25")
        full_orig = max_for("original_coord", "full")
        accepted_total = int(np.asarray(accepted).sum())
        result["summary"] = {
            "backend": rel(B16_BACKEND),
            "chain_shape": list(coord_chain.shape),
            "accepted_moves": accepted_total,
            "acceptance_fraction": float(accepted_total / max(1, coord_chain.shape[0] * coord_chain.shape[1])),
            "full_raw_rhat_max": full_raw,
            "drop50_raw_rhat_max": drop50_raw,
            "last25_raw_rhat_max": last25_raw,
            "full_original_coord_rhat_max": full_orig,
            "full_canonical_coord_rhat_max": full_canon,
            "last25_canonical_coord_rhat_max": last25_canon,
            "full_source_coord_rhat_max": full_source,
            "drop50_source_coord_rhat_max": drop50_source,
            "log_prob_max": float(np.nanmax(log_prob)),
            "log_prob_min": float(np.nanmin(log_prob)),
        }
        result["artifacts"] = {
            "window_summary_tsv": rel(WINDOW_SUMMARY_TSV),
            "raw_rhat_tsv": rel(RAW_RHAT_TSV),
            "original_coord_rhat_tsv": rel(ORIG_COORD_RHAT_TSV),
            "canonical_coord_rhat_tsv": rel(CANON_COORD_RHAT_TSV),
            "source_coord_rhat_tsv": rel(SOURCE_COORD_RHAT_TSV),
            "top_offenders_tsv": rel(TOP_OFFENDERS_TSV),
        }
        raw_pass = math.isfinite(drop50_raw) and drop50_raw <= PASS_RHAT_MAX and math.isfinite(last25_raw) and last25_raw <= PASS_RHAT_MAX
        source_pass = math.isfinite(drop50_source) and drop50_source <= PASS_RHAT_MAX
        canonical_better = math.isfinite(full_canon) and math.isfinite(full_orig) and full_canon <= full_orig - 0.05
        late_worse = math.isfinite(last25_raw) and math.isfinite(full_raw) and last25_raw > full_raw + 0.25
        result["decision"] = {
            "raw_late_windows_pass": raw_pass,
            "source_drop50_pass": source_pass,
            "canonical_materially_better_than_original": canonical_better,
            "late_window_worse_than_full": late_worse,
        }
        if raw_pass and source_pass:
            result["verdict"] = "D116_A1_B16_LOCALIZATION_NOMINATES_LONGER_CONFIRMATORY_RUNG"
            result["next_frontier"] = "D116_A2_BOUNDED_CONFIRMATORY_RUNTIME"
        elif canonical_better:
            result["verdict"] = "D116_A1_B16_LOCALIZATION_NOMINATES_CANONICAL_COORDINATE_METHOD_NODE"
            result["next_frontier"] = "D116_A2_CANONICAL_COORDINATE_METHOD_PRECHECK"
        elif late_worse:
            result["verdict"] = "D116_A1_B16_LOCALIZATION_PERSISTENT_DRIFT_OR_MULTIMODAL_GEOMETRY"
            result["next_frontier"] = "D116_CLOSE_OR_SAMPLER_METHOD_DECISION"
        else:
            result["verdict"] = "D116_A1_B16_LOCALIZATION_PERSISTENT_METHOD_GEOMETRY_BLOCKER"
            result["next_frontier"] = "D116_CLOSE_METHOD_GEOMETRY_BLOCKER"

        NODE_CARD.write_text(
            "# D116 Node A1: B16 Window And Representation Localization\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Full raw max R-hat: `{full_raw}`. Drop50 raw max R-hat: `{drop50_raw}`. Last25 raw max R-hat: `{last25_raw}`.\n\n"
            f"Full canonical-coordinate max R-hat: `{full_canon}`. Full source-coordinate max R-hat: `{full_source}`.\n\n"
            "This node is post-hoc localization only. It does not certify posterior validity, "
            "final code/doc readiness, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d116_a1", exc)
        result["verdict"] = "D116_A1_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D116_A1_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
