#!/usr/bin/env python3
"""D115-B17 sorted-root transform quotient audit.

This no-new-MCMC audit checks whether the B16 best-point round-trip gap is
only the expected high/low sorting of the QE root pairs, or whether the
current target/log-Jacobian accounting is asymmetric enough to invalidate the
diagnostics.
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
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
B5_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = LOCAL / "BGS_est_data_d115_lane_b5.csv"
B5_MODE = LOCAL / "d115_lane_b5_d75d_mode.mat"
B11_BACKEND = RUN / "output/d115_lane_b11_phi0_rholk095_phiss8_dime_64w256.h5"
B16_BACKEND = RUN / "output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
B16_RESULT = RUN / "d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"

RESULT_JSON = RUN / "d115_lane_b17_sorted_root_transform_quotient_audit_result.json"
SUMMARY_TSV = RUN / "d115_lane_b17_transform_quotient_summary.tsv"
PARAM_DIFF_TSV = RUN / "d115_lane_b17_original_vs_canonical_coord_diffs.tsv"
TARGET_TSV = RUN / "d115_lane_b17_target_invariance_probe.tsv"
PRIOR_TSV = RUN / "d115_lane_b17_root_prior_symmetry.tsv"
RHAT_TSV = RUN / "d115_lane_b17_canonical_coordinate_rhat.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b17_sorted_root_transform_quotient_audit.md"

EXPECTED_NDIM = 45
TARGET_TOL = 1e-8
NONROOT_TOL = 1e-10
ROOT_COORDS = {"rootb1", "rootb2", "rootk1", "rootk2"}
BACKENDS = [
    ("B11", B11_BACKEND),
    ("B16", B16_BACKEND),
]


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


def setup_model(d91, d110):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    d91.COMPAT_PATH = RUN / "d115_lane_b17_compatibility.tsv"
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


def canonical_coord(wrapper, raw_sorted: np.ndarray) -> np.ndarray:
    flat = raw_sorted.reshape(-1, raw_sorted.shape[-1])
    canon = np.asarray([wrapper.raw_to_coord(row) for row in flat], dtype=float)
    return canon.reshape(raw_sorted.shape)


def analyze_backend(wrapper, names: list[str], label: str, path: Path) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    with h5py.File(path, "r") as handle:
        coord = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
    if coord.shape[-1] != EXPECTED_NDIM or not np.isfinite(log_prob).all():
        raise RuntimeError(f"{label} backend failed finite/dimension gate")
    unsorted_raw = wrapper.bptrans(coord, True)
    sorted_raw, root_series = wrapper.raw_chain_from_coord_chain(coord)
    canon = canonical_coord(wrapper, sorted_raw)
    diff = canon - coord
    abs_diff = np.abs(diff)
    root_indices = [names.index(name) for name in ROOT_COORDS]
    nonroot_indices = [idx for idx, name in enumerate(names) if name not in ROOT_COORDS]

    param_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        param_rows.append(
            {
                "variant": label,
                "parameter": name,
                "max_abs_original_minus_canonical_coord": float(np.nanmax(abs_diff[:, :, idx])),
                "mean_abs_original_minus_canonical_coord": float(np.nanmean(abs_diff[:, :, idx])),
                "canonical_split_rhat": split_rhat(canon[:, :, idx]),
                "original_coord_split_rhat": split_rhat(coord[:, :, idx]),
                "sorted_raw_split_rhat": split_rhat(sorted_raw[:, :, idx]),
            }
        )

    target_rows: list[dict[str, Any]] = []
    flat_coord = coord.reshape(-1, coord.shape[-1])
    flat_canon = canon.reshape(-1, canon.shape[-1])
    flat_log = log_prob.reshape(-1)
    probe_indices = [0, len(flat_coord) // 4, len(flat_coord) // 2, int(np.nanargmax(flat_log)), len(flat_coord) - 1]
    seen: set[int] = set()
    for probe in probe_indices:
        if probe in seen:
            continue
        seen.add(probe)
        original_target = float(wrapper.target(flat_coord[probe]))
        canonical_target = float(wrapper.target(flat_canon[probe]))
        target_rows.append(
            {
                "variant": label,
                "flat_index": int(probe),
                "backend_log_prob": float(flat_log[probe]),
                "original_target": original_target,
                "canonical_target": canonical_target,
                "canonical_minus_original_target": canonical_target - original_target,
                "original_minus_backend": original_target - float(flat_log[probe]),
            }
        )

    b1, b2 = names.index("rootb1"), names.index("rootb2")
    k1, k2 = names.index("rootk1"), names.index("rootk2")
    bond_swap = np.asarray(unsorted_raw[:, :, b1] < unsorted_raw[:, :, b2])
    capital_swap = np.asarray(unsorted_raw[:, :, k1] < unsorted_raw[:, :, k2])
    summary = {
        "variant": label,
        "backend": rel(path),
        "chain_shape": json.dumps(list(coord.shape)),
        "log_prob_min": float(np.nanmin(log_prob)),
        "log_prob_max": float(np.nanmax(log_prob)),
        "max_abs_coord_gap_all": float(np.nanmax(abs_diff)),
        "max_abs_coord_gap_root_slots": float(np.nanmax(abs_diff[:, :, root_indices])),
        "max_abs_coord_gap_nonroot_slots": float(np.nanmax(abs_diff[:, :, nonroot_indices])),
        "bond_root_swap_fraction": float(np.mean(bond_swap)),
        "capital_root_swap_fraction": float(np.mean(capital_swap)),
        "bond_root_any_swap": bool(np.any(bond_swap)),
        "capital_root_any_swap": bool(np.any(capital_swap)),
        "canonical_coord_rhat_max": max(row["canonical_split_rhat"] for row in param_rows if math.isfinite(row["canonical_split_rhat"])),
        "original_coord_rhat_max": max(row["original_coord_split_rhat"] for row in param_rows if math.isfinite(row["original_coord_split_rhat"])),
        "sorted_raw_rhat_max": max(row["sorted_raw_split_rhat"] for row in param_rows if math.isfinite(row["sorted_raw_split_rhat"])),
    }
    rhat_rows = [
        {
            "variant": label,
            "coordinate": key,
            "split_rhat": split_rhat(value),
        }
        for key, value in root_series.items()
    ]
    return summary, param_rows, target_rows, rhat_rows


def root_prior_rows(wrapper, names: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for pair, left, right in [("bond", "rootb1", "rootb2"), ("capital", "rootk1", "rootk2")]:
        left_spec = wrapper.prior_specs[left]
        right_spec = wrapper.prior_specs[right]
        rows.append(
            {
                "pair": pair,
                "left": left,
                "right": right,
                "left_spec": json.dumps(left_spec, default=json_default),
                "right_spec": json.dumps(right_spec, default=json_default),
                "specs_equal": left_spec == right_spec,
            }
        )
    return rows


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B17",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "sorted-root transform quotient audit after B16 round-trip anomaly",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "thresholds": {"target_tolerance": TARGET_TOL, "nonroot_coord_tolerance": NONROOT_TOL},
        "non_claims": [
            "no_new_mcmc_runtime",
            "transform_accounting_only",
            "no_posterior_validity",
            "no_optimized_mode",
            "no_final_parameter_default",
            "no_active_lamb_cbl_repair",
            "no_full_54_parameter_model",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D91_RUNNER, D110_RUNNER, B5_YAML, B5_DATA, B5_MODE, B11_BACKEND, B16_BACKEND, B16_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B17_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        d91 = load_module(D91_RUNNER, "d115_b17_d91_runner")
        d110 = load_module(D110_RUNNER, "d115_b17_d110_runner")
        wrapper, names, loaded = setup_model(d91, d110)
        result["setup"] = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": EXPECTED_NDIM,
            "n_priors": len(names),
            "prior_names": ",".join(names),
        }
        prior_rows = root_prior_rows(wrapper, names)
        write_tsv(PRIOR_TSV, prior_rows, ["pair", "left", "right", "left_spec", "right_spec", "specs_equal"])
        summary_rows: list[dict[str, Any]] = []
        param_rows: list[dict[str, Any]] = []
        target_rows: list[dict[str, Any]] = []
        rhat_rows: list[dict[str, Any]] = []
        for label, path in BACKENDS:
            summary, params, targets, rhats = analyze_backend(wrapper, names, label, path)
            summary_rows.append(summary)
            param_rows.extend(params)
            target_rows.extend(targets)
            rhat_rows.extend(rhats)
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "variant",
                "backend",
                "chain_shape",
                "log_prob_min",
                "log_prob_max",
                "max_abs_coord_gap_all",
                "max_abs_coord_gap_root_slots",
                "max_abs_coord_gap_nonroot_slots",
                "bond_root_swap_fraction",
                "capital_root_swap_fraction",
                "bond_root_any_swap",
                "capital_root_any_swap",
                "canonical_coord_rhat_max",
                "original_coord_rhat_max",
                "sorted_raw_rhat_max",
            ],
        )
        write_tsv(PARAM_DIFF_TSV, param_rows, ["variant", "parameter", "max_abs_original_minus_canonical_coord", "mean_abs_original_minus_canonical_coord", "canonical_split_rhat", "original_coord_split_rhat", "sorted_raw_split_rhat"])
        write_tsv(TARGET_TSV, target_rows, ["variant", "flat_index", "backend_log_prob", "original_target", "canonical_target", "canonical_minus_original_target", "original_minus_backend"])
        write_tsv(RHAT_TSV, rhat_rows, ["variant", "coordinate", "split_rhat"])
        result["summary_rows"] = summary_rows
        result["prior_rows"] = prior_rows
        result["target_rows"] = target_rows
        result["artifacts"] = {
            "summary_tsv": rel(SUMMARY_TSV),
            "param_diff_tsv": rel(PARAM_DIFF_TSV),
            "target_tsv": rel(TARGET_TSV),
            "prior_tsv": rel(PRIOR_TSV),
            "canonical_rhat_tsv": rel(RHAT_TSV),
        }
        prior_symmetric = all(bool(row["specs_equal"]) for row in prior_rows)
        nonroot_ok = all(float(row["max_abs_coord_gap_nonroot_slots"]) <= NONROOT_TOL for row in summary_rows)
        target_ok = all(abs(float(row["canonical_minus_original_target"])) <= TARGET_TOL for row in target_rows)
        root_gap_only = all(float(row["max_abs_coord_gap_all"]) == float(row["max_abs_coord_gap_root_slots"]) for row in summary_rows)
        result["gates"] = {
            "prior_symmetric": prior_symmetric,
            "nonroot_canonical_gap_ok": nonroot_ok,
            "target_invariance_ok": target_ok,
            "root_gap_only": root_gap_only,
        }
        if prior_symmetric and nonroot_ok and target_ok and root_gap_only:
            result["verdict"] = "D115_B17_ROUNDTRIP_GAP_EXPECTED_SORTED_ROOT_QUOTIENT_GEOMETRY"
            result["next_frontier"] = "D115_PHASE_CLOSE_METHOD_GEOMETRY_BLOCKER"
        else:
            result["verdict"] = "D115_B17_SORTED_ROOT_TRANSFORM_ACCOUNTING_BUG_OR_ASYMMETRY"
            result["next_frontier"] = "LANE_B_EXPAND_NOW_TRANSFORM_ACCOUNTING_REPAIR"
        NODE_CARD.write_text(
            "# D115 Node B17: Sorted-Root Transform Quotient Audit\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Gates: `{json.dumps(result['gates'], sort_keys=True)}`.\n\n"
            f"Summary artifact: `{rel(SUMMARY_TSV)}`.\n\n"
            "This is a no-new-MCMC transform accounting audit. It does not certify "
            "posterior validity, optimized modes, final defaults, active `lamb_cbl`, "
            "full-54 truth, shock extraction, or counterfactual readiness.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b17", exc)
        result["verdict"] = "D115_B17_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B17_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
