#!/usr/bin/env python3
"""D47 matched package-local L68-A/L68-B pydsge comparator."""

from __future__ import annotations

import csv
import difflib
import hashlib
import json
import math
import platform
import shutil
import sys
import time
import traceback
import types
from pathlib import Path

import h5py
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
LOCAL_INPUT_DIR = PKG_DIR / "local_inputs"
OUTPUT_DIR = RUN_DIR / "output"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
SRC_YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
SRC_DATA_PATH = SRC_DIR / "BGS_est_data.csv"
LOCAL_L68B_YAML = LOCAL_INPUT_DIR / "bgs_rnk_exo_l68b_official_copy.yaml"
LOCAL_L68A_YAML = LOCAL_INPUT_DIR / "bgs_rnk_exo_l68a_variant.yaml"
LOCAL_DATA_PATH = LOCAL_INPUT_DIR / "BGS_est_data_copy.csv"

RESULT_PATH = RUN_DIR / "d47_matched_l68_comparator_result.json"
COMMON_START_TABLE_PATH = RUN_DIR / "d47_common_start_logprob_table.tsv"
REJECTED_START_TABLE_PATH = RUN_DIR / "d47_rejected_common_start_table.tsv"
BACKEND_SUMMARY_PATH = RUN_DIR / "d47_branch_backend_summary.tsv"
COMPAT_PATH = RUN_DIR / "d47_compatibility_shim_report.tsv"
SOURCE_AUDIT_PATH = PKG_DIR / "source_copy_hash_audit.tsv"
VARIANT_DIFF_PATH = PKG_DIR / "l68a_variant_diff.md"

OFFICIAL_L68B_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))"
VARIANT_L68A_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))"

TARGET_STARTS = 108
NSTEPS = 5
NDIM_EXPECTED = 54
MAX_ATTEMPTS = 512
COMPAT_ROWS: list[dict[str, str]] = []


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_local_inputs() -> dict[str, object]:
    LOCAL_INPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_YAML_PATH, LOCAL_L68B_YAML)
    shutil.copy2(SRC_DATA_PATH, LOCAL_DATA_PATH)
    source_text = LOCAL_L68B_YAML.read_text(encoding="utf-8")
    official_row_count = source_text.count(OFFICIAL_L68B_ROW)
    if official_row_count != 1:
        raise RuntimeError(f"expected exactly one official L68-B row, found {official_row_count}")
    variant_text = source_text.replace(OFFICIAL_L68B_ROW, VARIANT_L68A_ROW, 1)
    LOCAL_L68A_YAML.write_text(variant_text, encoding="utf-8")

    diff = "\n".join(
        difflib.unified_diff(
            source_text.splitlines(),
            variant_text.splitlines(),
            fromfile=str(LOCAL_L68B_YAML),
            tofile=str(LOCAL_L68A_YAML),
            lineterm="",
        )
    )
    diff_change_lines = [
        line for line in diff.splitlines()
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))
    ]
    VARIANT_DIFF_PATH.write_text(
        "# D47 L68-A Package-Local YAML Variant Diff\n\n"
        "Source YAML is not edited. The variant replaces exactly the new-bankers net worth row.\n\n"
        "```diff\n" + diff + "\n```\n",
        encoding="utf-8",
    )

    initial_source_yaml_hash = sha256(SRC_YAML_PATH)
    initial_source_data_hash = sha256(SRC_DATA_PATH)
    rows = [
        {"artifact": "source_yaml_initial", "path": str(SRC_YAML_PATH), "sha256": initial_source_yaml_hash},
        {"artifact": "source_data_initial", "path": str(SRC_DATA_PATH), "sha256": initial_source_data_hash},
        {"artifact": "local_l68b_yaml_copy", "path": str(LOCAL_L68B_YAML), "sha256": sha256(LOCAL_L68B_YAML)},
        {"artifact": "local_l68a_yaml_variant", "path": str(LOCAL_L68A_YAML), "sha256": sha256(LOCAL_L68A_YAML)},
        {"artifact": "local_data_copy", "path": str(LOCAL_DATA_PATH), "sha256": sha256(LOCAL_DATA_PATH)},
    ]
    with SOURCE_AUDIT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["artifact", "path", "sha256"])
        writer.writeheader()
        writer.writerows(rows)
    return {
        "source_yaml_hash_initial": initial_source_yaml_hash,
        "source_data_hash_initial": initial_source_data_hash,
        "local_l68b_yaml_hash": rows[2]["sha256"],
        "local_l68a_yaml_hash": rows[3]["sha256"],
        "local_data_hash": rows[4]["sha256"],
        "variant_diff_change_lines": diff_change_lines,
        "variant_diff_line_count": len(diff_change_lines),
        "one_row_variant_diff": diff_change_lines == ["-" + OFFICIAL_L68B_ROW, "+" + VARIANT_L68A_ROW],
    }


def install_numba_cache_shim() -> None:
    try:
        import numba

        original_njit = numba.njit
        original_vectorize = numba.vectorize

        def njit_no_cache(*args, **kwargs):
            kwargs.pop("cache", None)
            return original_njit(*args, **kwargs)

        def vectorize_no_cache(*args, **kwargs):
            kwargs.pop("cache", None)
            return original_vectorize(*args, **kwargs)

        numba.njit = njit_no_cache
        numba.vectorize = vectorize_no_cache
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": "INSTALLED_IN_PROCESS", "reason": "consistent D37-D46 compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def install_compat_shims() -> None:
    try:
        import grgrlib.generic as generic

        core = types.ModuleType("grgrlib.core")
        for name in ["map2arr", "timeprint"]:
            if hasattr(generic, name):
                setattr(core, name, getattr(generic, name))
        sys.modules.setdefault("grgrlib.core", core)
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": "INSTALLED_IN_PROCESS", "reason": "historical pydsge import compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})

    try:
        import scipy.stats as ss
        import grgrlib.njitted as njitted

        if not hasattr(njitted, "mvn_logpdf"):
            def mvn_logpdf(x, mean, cov):
                return ss.multivariate_normal(mean=mean, cov=cov).logpdf(np.asarray(x))

            njitted.mvn_logpdf = mvn_logpdf
        COMPAT_ROWS.append({"shim": "grgrlib.njitted.mvn_logpdf", "status": "INSTALLED_OR_PRESENT", "reason": "emcwrap compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "grgrlib.njitted.mvn_logpdf", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def install_pydsge_symbol_shim() -> None:
    try:
        import pydsge.symbols as symbols

        def date(self):
            return self.assumptions0.get("date", getattr(self, "_assumptions", {}).get("date", 0))

        def exp_date(self):
            return self.assumptions0.get("exp_date", getattr(self, "_assumptions", {}).get("exp_date", 0))

        symbols.TSymbol.date = property(date)
        symbols.TSymbol.exp_date = property(exp_date)
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": "INSTALLED_IN_PROCESS", "reason": "SymPy assumption compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def write_compat_report() -> None:
    with COMPAT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["shim", "status", "reason"])
        writer.writeheader()
        writer.writerows(COMPAT_ROWS)


def read_bgs_data() -> pd.DataFrame:
    data = pd.read_csv(LOCAL_DATA_PATH, sep=";")
    parsed = pd.to_datetime(data["date"], dayfirst=True)
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = data.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def setup_model(DSGE, yaml_path: Path):
    mod = DSGE.read(str(yaml_path))
    data = read_bgs_data()
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    mod.load_data(data, start="1973Q1", end="2019Q4")
    mod.prep_estim(N=350, seed=0, verbose=False)
    obs_cov = mod.create_obs_cov(1e-1)
    ffr_index = mod.observables.index("FFR")
    obs_cov[ffr_index, ffr_index] /= 1e1
    mod.filter.R = obs_cov
    return mod


def summarize_mod(mod) -> dict[str, object]:
    return {
        "ndim": int(getattr(mod, "ndim")),
        "npriors": len(getattr(mod, "priors", [])),
        "observables": list(getattr(mod, "observables", [])),
        "n_observables": len(getattr(mod, "observables", [])),
    }


def start_summary(start: np.ndarray) -> dict[str, float]:
    return {
        "start_min": float(np.nanmin(start)),
        "start_max": float(np.nanmax(start)),
        "start_mean": float(np.nanmean(start)),
        "start_std": float(np.nanstd(start)),
        "start_abs_max": float(np.nanmax(np.abs(start))),
    }


def logprob(mod, draw: np.ndarray) -> tuple[str, object, bool, str]:
    try:
        value = mod.lprob(draw, linear=None, verbose=False, lprob_seed="set")
        finite = bool(math.isfinite(float(value)))
        return "OK", float(value), finite, ""
    except Exception as exc:  # noqa: BLE001
        return f"ERROR:{type(exc).__name__}", "NA", False, str(exc)


def summarize_values(values: list[float]) -> dict[str, object]:
    arr = np.asarray(values, dtype=float)
    out: dict[str, object] = {"count": int(arr.size)}
    if arr.size:
        out.update({
            "min": float(np.min(arr)),
            "median": float(np.median(arr)),
            "max": float(np.max(arr)),
            "q05": float(np.quantile(arr, 0.05)),
            "q95": float(np.quantile(arr, 0.95)),
        })
    return out


def collect_common_finite_starts(l68a_mod, l68b_mod) -> tuple[np.ndarray, list[dict[str, object]], list[dict[str, object]]]:
    accepted: list[np.ndarray] = []
    accepted_rows: list[dict[str, object]] = []
    rejected_rows: list[dict[str, object]] = []
    attempts = 0
    while len(accepted) < TARGET_STARTS and attempts < MAX_ATTEMPTS:
        batch_n = min(128, MAX_ATTEMPTS - attempts)
        draws = l68b_mod.get_par("prior", nsamples=batch_n, full=False, verbose=False)
        for draw in draws:
            attempt_index = attempts
            attempts += 1
            l68b_status, l68b_lp, l68b_finite, l68b_error = logprob(l68b_mod, draw)
            l68a_status, l68a_lp, l68a_finite, l68a_error = logprob(l68a_mod, draw)
            row: dict[str, object] = {
                "attempt_index": attempt_index,
                "accepted_common_start_index": len(accepted) if l68a_finite and l68b_finite and len(accepted) < TARGET_STARTS else "NA",
                "l68b_status": l68b_status,
                "l68b_log_prob": l68b_lp,
                "l68b_finite": l68b_finite,
                "l68b_error": l68b_error,
                "l68a_status": l68a_status,
                "l68a_log_prob": l68a_lp,
                "l68a_finite": l68a_finite,
                "l68a_error": l68a_error,
            }
            row.update(start_summary(draw))
            if l68a_finite and l68b_finite and len(accepted) < TARGET_STARTS:
                row["common_accepted"] = True
                row["l68a_minus_l68b_log_prob"] = float(l68a_lp) - float(l68b_lp)
                accepted.append(draw)
                accepted_rows.append(row)
            else:
                row["common_accepted"] = False
                row["l68a_minus_l68b_log_prob"] = "NA"
                rejected_rows.append(row)
            if len(accepted) >= TARGET_STARTS:
                break
    return np.asarray(accepted), accepted_rows, rejected_rows


def write_common_start_tables(accepted_rows: list[dict[str, object]], rejected_rows: list[dict[str, object]]) -> None:
    fieldnames = [
        "attempt_index", "accepted_common_start_index", "common_accepted",
        "l68b_status", "l68b_log_prob", "l68b_finite", "l68b_error",
        "l68a_status", "l68a_log_prob", "l68a_finite", "l68a_error",
        "l68a_minus_l68b_log_prob",
        "start_min", "start_max", "start_mean", "start_std", "start_abs_max",
    ]
    with COMMON_START_TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(accepted_rows)
    with REJECTED_START_TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rejected_rows)


def read_accepted_from_hdf(path: Path) -> np.ndarray:
    with h5py.File(path, "r") as handle:
        return np.asarray(handle["mcmc"]["accepted"])


def summarize_backend(branch_id: str, backend_path: Path, chain: np.ndarray, log_prob: np.ndarray, accepted: np.ndarray, seconds: float) -> dict[str, object]:
    finite = log_prob[np.isfinite(log_prob)]
    accepted_sum = int(np.sum(accepted)) if accepted.size else 0
    return {
        "branch_id": branch_id,
        "mcmc_seconds": round(seconds, 6),
        "backend_path": str(backend_path),
        "backend_exists": backend_path.exists(),
        "backend_size_bytes": backend_path.stat().st_size if backend_path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_shape": list(log_prob.shape),
        "log_prob_finite_count": int(finite.size),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": int(finite.size) == int(log_prob.size),
        "log_prob_min": float(np.min(finite)) if finite.size else "NA",
        "log_prob_median": float(np.median(finite)) if finite.size else "NA",
        "log_prob_max": float(np.max(finite)) if finite.size else "NA",
        "accepted_shape": list(accepted.shape) if accepted.size else [],
        "accepted_sum": accepted_sum,
        "accepted_fraction_over_steps_walkers": round(accepted_sum / (NSTEPS * TARGET_STARTS), 8),
        "mechanics_gate_pass": bool(
            list(chain.shape) == [NSTEPS, TARGET_STARTS, NDIM_EXPECTED]
            and list(log_prob.shape) == [NSTEPS, TARGET_STARTS]
            and int(finite.size) == int(log_prob.size)
            and accepted_sum > 0
        ),
    }


def run_branch_mcmc(branch_id: str, mod, starts: np.ndarray) -> dict[str, object]:
    import emcee
    import emcwrap as ew

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    backend_path = OUTPUT_DIR / f"d47_{branch_id.lower()}_5step_sampler.h5"
    if backend_path.exists():
        backend_path.unlink()
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    mod.path = str(OUTPUT_DIR)
    mod.name = f"d47_{branch_id.lower()}_5step"
    mod.description = "D47 matched L68 branch 5-step mechanics pilot only"
    started = time.time()
    mod.mcmc(
        starts,
        moves=moves,
        nsteps=NSTEPS,
        tune=1,
        backend=str(backend_path),
        update_freq=False,
        verbose=False,
        debug=False,
        skip_initial_state_check=True,
    )
    seconds = time.time() - started
    backend = emcee.backends.HDFBackend(str(backend_path), read_only=True)
    chain = backend.get_chain()
    log_prob_arr = backend.get_log_prob()
    accepted = read_accepted_from_hdf(backend_path)
    return summarize_backend(branch_id, backend_path, chain, log_prob_arr, accepted, seconds)


def write_backend_summary(rows: list[dict[str, object]]) -> None:
    fieldnames = [
        "branch_id", "mcmc_seconds", "backend_path", "backend_exists", "backend_size_bytes",
        "chain_shape", "log_prob_shape", "log_prob_finite_count", "log_prob_total_count",
        "log_prob_all_finite", "log_prob_min", "log_prob_median", "log_prob_max",
        "accepted_shape", "accepted_sum", "accepted_fraction_over_steps_walkers",
        "mechanics_gate_pass",
    ]
    with BACKEND_SUMMARY_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def fail_result(result: dict[str, object], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


def main() -> None:
    started = time.time()
    result: dict[str, object] = {
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "source_yaml_path": str(SRC_YAML_PATH),
        "source_data_path": str(SRC_DATA_PATH),
        "local_l68b_yaml_path": str(LOCAL_L68B_YAML),
        "local_l68a_yaml_path": str(LOCAL_L68A_YAML),
        "local_data_path": str(LOCAL_DATA_PATH),
        "target_starts": TARGET_STARTS,
        "nsteps": NSTEPS,
        "max_attempts": MAX_ATTEMPTS,
        "non_claims": [
            "no_source_edit",
            "no_posterior",
            "no_convergence",
            "no_counterfactual",
            "no_shock_extraction",
            "no_branch_truth",
            "no_final_bgs_model",
            "no_headline_qe_claim",
        ],
    }

    try:
        result["local_input_audit"] = ensure_local_inputs()
        result["local_input_status"] = "OK"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "local_input", exc)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    install_numba_cache_shim()
    install_compat_shims()
    install_pydsge_symbol_shim()
    write_compat_report()

    try:
        from pydsge import DSGE

        setup_started = time.time()
        l68b_mod = setup_model(DSGE, LOCAL_L68B_YAML)
        result["l68b_setup_status"] = "OK"
        result["l68b_setup_seconds"] = round(time.time() - setup_started, 6)
        result["l68b_setup_summary"] = summarize_mod(l68b_mod)

        setup_started = time.time()
        l68a_mod = setup_model(DSGE, LOCAL_L68A_YAML)
        result["l68a_setup_status"] = "OK"
        result["l68a_setup_seconds"] = round(time.time() - setup_started, 6)
        result["l68a_setup_summary"] = summarize_mod(l68a_mod)
        result["setup_contract_same_ndim"] = result["l68a_setup_summary"]["ndim"] == result["l68b_setup_summary"]["ndim"] == NDIM_EXPECTED
        result["setup_contract_same_npriors"] = result["l68a_setup_summary"]["npriors"] == result["l68b_setup_summary"]["npriors"]
        result["setup_contract_same_observables"] = result["l68a_setup_summary"]["observables"] == result["l68b_setup_summary"]["observables"]
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "setup", exc)
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        collect_started = time.time()
        common_starts, accepted_rows, rejected_rows = collect_common_finite_starts(l68a_mod, l68b_mod)
        write_common_start_tables(accepted_rows, rejected_rows)
        l68a_lp = [float(row["l68a_log_prob"]) for row in accepted_rows]
        l68b_lp = [float(row["l68b_log_prob"]) for row in accepted_rows]
        diff_lp = [float(row["l68a_minus_l68b_log_prob"]) for row in accepted_rows]
        result["common_start_collection_status"] = "OK"
        result["common_start_collection_seconds"] = round(time.time() - collect_started, 6)
        result["common_start_shape"] = list(common_starts.shape)
        result["common_start_attempts"] = int(len(accepted_rows) + len(rejected_rows))
        result["common_start_rejected_count"] = int(len(rejected_rows))
        result["common_start_table_path"] = str(COMMON_START_TABLE_PATH)
        result["rejected_common_start_table_path"] = str(REJECTED_START_TABLE_PATH)
        result["common_start_l68a_logprob_summary"] = summarize_values(l68a_lp)
        result["common_start_l68b_logprob_summary"] = summarize_values(l68b_lp)
        result["common_start_l68a_minus_l68b_logprob_summary"] = summarize_values(diff_lp)
        result["common_start_gate_pass"] = common_starts.shape == (TARGET_STARTS, NDIM_EXPECTED)
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "common_start_collection", exc)
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    backend_rows: list[dict[str, object]] = []
    if result.get("common_start_gate_pass"):
        for branch_id, mod in [("L68A", l68a_mod), ("L68B", l68b_mod)]:
            try:
                backend_rows.append(run_branch_mcmc(branch_id, mod, common_starts))
            except Exception as exc:  # noqa: BLE001
                fail_result(result, f"{branch_id.lower()}_mcmc", exc)
                backend_rows.append({
                    "branch_id": branch_id,
                    "mechanics_gate_pass": False,
                    "mcmc_status": f"ERROR:{type(exc).__name__}",
                    "error": str(exc),
                })
        write_backend_summary(backend_rows)
        result["backend_summary_path"] = str(BACKEND_SUMMARY_PATH)
        result["backend_rows"] = backend_rows
        result["matched_runtime_gate_pass"] = bool(
            len(backend_rows) == 2
            and all(bool(row.get("mechanics_gate_pass")) for row in backend_rows)
        )
    else:
        result["matched_runtime_gate_pass"] = False
        result["matched_runtime_skip_reason"] = "common start gate failed"

    result["source_yaml_hash_final"] = sha256(SRC_YAML_PATH)
    result["source_data_hash_final"] = sha256(SRC_DATA_PATH)
    result["source_yaml_unchanged"] = result["source_yaml_hash_final"] == result["local_input_audit"]["source_yaml_hash_initial"]
    result["source_data_unchanged"] = result["source_data_hash_final"] == result["local_input_audit"]["source_data_hash_initial"]
    result["contract_pass"] = bool(
        result["local_input_audit"].get("one_row_variant_diff")
        and result.get("setup_contract_same_ndim")
        and result.get("setup_contract_same_npriors")
        and result.get("setup_contract_same_observables")
        and result.get("common_start_gate_pass")
        and result.get("matched_runtime_gate_pass")
        and result.get("source_yaml_unchanged")
        and result.get("source_data_unchanged")
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
