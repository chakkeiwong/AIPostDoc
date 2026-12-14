#!/usr/bin/env python3
"""D46 package-local L68-A pydsge setup/loglike/short mechanics runner."""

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

RESULT_PATH = RUN_DIR / "d46_setup_loglike_short_mcmc_result.json"
LOGPROB_TABLE_PATH = RUN_DIR / "d46_prior_start_logprob_comparison.tsv"
VARIANT_DIFF_PATH = PKG_DIR / "l68a_variant_diff.md"
SOURCE_AUDIT_PATH = PKG_DIR / "source_copy_hash_audit.tsv"
COMPAT_PATH = RUN_DIR / "d46_compatibility_shim_report.tsv"
STEP_LOGPROB_PATH = RUN_DIR / "d46_l68a_step_logprob_summary.tsv"
BACKEND_PATH = OUTPUT_DIR / "d46_l68a_5step_sampler.h5"

OFFICIAL_L68B_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))"
VARIANT_L68A_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))"

N_STARTS = 108
SHORT_MCMC_STEPS = 5
NDIM_EXPECTED = 54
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
    text = LOCAL_L68B_YAML.read_text(encoding="utf-8")
    count = text.count(OFFICIAL_L68B_ROW)
    if count != 1:
        raise RuntimeError(f"expected exactly one official L68-B row, found {count}")
    variant = text.replace(OFFICIAL_L68B_ROW, VARIANT_L68A_ROW, 1)
    LOCAL_L68A_YAML.write_text(variant, encoding="utf-8")

    src_lines = text.splitlines()
    variant_lines = variant.splitlines()
    diff = "\n".join(
        difflib.unified_diff(
            src_lines,
            variant_lines,
            fromfile=str(LOCAL_L68B_YAML),
            tofile=str(LOCAL_L68A_YAML),
            lineterm="",
        )
    )
    diff_lines = [line for line in diff.splitlines() if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))]
    VARIANT_DIFF_PATH.write_text(
        "# D46 L68-A Package-Local YAML Variant Diff\n\n"
        "Source YAML is not edited. The variant replaces exactly the new-bankers net worth row.\n\n"
        "```diff\n" + diff + "\n```\n",
        encoding="utf-8",
    )

    audit_rows = [
        {"artifact": "source_yaml", "path": str(SRC_YAML_PATH), "sha256": sha256(SRC_YAML_PATH)},
        {"artifact": "local_l68b_yaml_copy", "path": str(LOCAL_L68B_YAML), "sha256": sha256(LOCAL_L68B_YAML)},
        {"artifact": "local_l68a_yaml_variant", "path": str(LOCAL_L68A_YAML), "sha256": sha256(LOCAL_L68A_YAML)},
        {"artifact": "source_data", "path": str(SRC_DATA_PATH), "sha256": sha256(SRC_DATA_PATH)},
        {"artifact": "local_data_copy", "path": str(LOCAL_DATA_PATH), "sha256": sha256(LOCAL_DATA_PATH)},
    ]
    with SOURCE_AUDIT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["artifact", "path", "sha256"])
        writer.writeheader()
        writer.writerows(audit_rows)
    return {
        "variant_diff_line_count": len(diff_lines),
        "variant_diff_change_lines": diff_lines,
        "source_yaml_hash": audit_rows[0]["sha256"],
        "local_l68b_yaml_hash": audit_rows[1]["sha256"],
        "local_l68a_yaml_hash": audit_rows[2]["sha256"],
        "source_data_hash": audit_rows[3]["sha256"],
        "local_data_hash": audit_rows[4]["sha256"],
        "source_yaml_unchanged_after_copy": sha256(SRC_YAML_PATH) == audit_rows[0]["sha256"],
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
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": "INSTALLED_IN_PROCESS", "reason": "consistent D37-D43 compatibility"})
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


def row_summary(start: np.ndarray) -> dict[str, float]:
    return {
        "start_min": float(np.nanmin(start)),
        "start_max": float(np.nanmax(start)),
        "start_mean": float(np.nanmean(start)),
        "start_std": float(np.nanstd(start)),
        "start_abs_max": float(np.nanmax(np.abs(start))),
    }


def eval_starts(mod, starts: np.ndarray, branch_id: str) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for idx, start in enumerate(starts):
        row: dict[str, object] = {"branch_id": branch_id, "index": idx}
        row.update(row_summary(start))
        st = time.time()
        try:
            value = mod.lprob(start, linear=None, verbose=False, lprob_seed="set")
            row["status"] = "OK"
            row["log_prob"] = float(value)
            row["finite"] = bool(math.isfinite(float(value)))
        except Exception as exc:  # noqa: BLE001
            row["status"] = f"ERROR:{type(exc).__name__}"
            row["log_prob"] = "NA"
            row["finite"] = False
            row["error"] = str(exc)
            row["traceback_tail"] = " | ".join(traceback.format_exc().splitlines()[-8:])
        row["seconds"] = round(time.time() - st, 6)
        rows.append(row)
    return rows


def summarize_logprob(rows: list[dict[str, object]]) -> dict[str, object]:
    finite = np.array([float(row["log_prob"]) for row in rows if row.get("finite")], dtype=float)
    summary: dict[str, object] = {
        "rows": len(rows),
        "finite_count": int(len(finite)),
        "nonfinite_count": int(len(rows) - len(finite)),
        "error_count": int(sum(1 for row in rows if str(row.get("status", "")).startswith("ERROR"))),
    }
    if len(rows):
        summary["finite_fraction"] = float(len(finite) / len(rows))
    if len(finite):
        summary.update({
            "finite_min": float(np.min(finite)),
            "finite_median": float(np.median(finite)),
            "finite_max": float(np.max(finite)),
            "finite_q05": float(np.quantile(finite, 0.05)),
            "finite_q95": float(np.quantile(finite, 0.95)),
        })
    return summary


def write_logprob_table(rows: list[dict[str, object]]) -> None:
    fieldnames = [
        "branch_id", "index", "status", "finite", "log_prob", "seconds",
        "start_min", "start_max", "start_mean", "start_std", "start_abs_max",
        "error", "traceback_tail",
    ]
    with LOGPROB_TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def collect_finite_starts(mod, target_n: int, batch_n: int = 128, max_attempts: int = 512):
    finite = []
    rejected = []
    attempted = 0
    while len(finite) < target_n and attempted < max_attempts:
        need = min(batch_n, max_attempts - attempted)
        draws = mod.get_par("prior", nsamples=need, full=False, verbose=False)
        for draw in draws:
            idx = attempted
            attempted += 1
            row = {"attempt_index": idx}
            row.update(row_summary(draw))
            try:
                lp = mod.lprob(draw, linear=None, verbose=False, lprob_seed="set")
                row["log_prob"] = float(lp)
                row["finite"] = bool(math.isfinite(float(lp)))
                row["status"] = "OK"
            except Exception as exc:  # noqa: BLE001
                row["log_prob"] = "NA"
                row["finite"] = False
                row["status"] = f"ERROR:{type(exc).__name__}"
                row["error"] = str(exc)
            if row["finite"] and len(finite) < target_n:
                finite.append(draw)
            else:
                rejected.append(row)
            if len(finite) >= target_n:
                break
    return np.asarray(finite), rejected, attempted


def read_accepted_from_hdf(path: Path) -> np.ndarray:
    with h5py.File(path, "r") as handle:
        return np.asarray(handle["mcmc"]["accepted"])


def write_step_logprob_summary(log_prob: np.ndarray) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with STEP_LOGPROB_PATH.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = ["step_index", "finite_count", "total_count", "min", "median", "max"]
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for step_index, step_values in enumerate(log_prob):
            finite_values = step_values[np.isfinite(step_values)]
            row: dict[str, object] = {
                "step_index": step_index,
                "finite_count": int(finite_values.size),
                "total_count": int(step_values.size),
                "min": float(np.min(finite_values)) if finite_values.size else "NA",
                "median": float(np.median(finite_values)) if finite_values.size else "NA",
                "max": float(np.max(finite_values)) if finite_values.size else "NA",
            }
            writer.writerow(row)
            rows.append(row)
    return rows


def run_short_mcmc(mod, starts: np.ndarray) -> dict[str, object]:
    import emcee
    import emcwrap as ew

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if BACKEND_PATH.exists():
        BACKEND_PATH.unlink()
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    mod.path = str(OUTPUT_DIR)
    mod.name = "d46_l68a_5step"
    mod.description = "D46 L68-A 5-step mechanics pilot only"
    st = time.time()
    mod.mcmc(
        starts,
        moves=moves,
        nsteps=SHORT_MCMC_STEPS,
        tune=1,
        backend=str(BACKEND_PATH),
        update_freq=False,
        verbose=False,
        debug=False,
        skip_initial_state_check=True,
    )
    backend = emcee.backends.HDFBackend(str(BACKEND_PATH), read_only=True)
    chain = backend.get_chain()
    log_prob = backend.get_log_prob()
    accepted = read_accepted_from_hdf(BACKEND_PATH)
    finite_count = int(np.isfinite(log_prob).sum())
    total_count = int(log_prob.size)
    accepted_sum = int(np.sum(accepted)) if accepted.size else 0
    return {
        "mcmc_status": "OK",
        "mcmc_seconds": round(time.time() - st, 6),
        "backend_path": str(BACKEND_PATH),
        "backend_exists": BACKEND_PATH.exists(),
        "backend_size_bytes": BACKEND_PATH.stat().st_size if BACKEND_PATH.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_shape": list(log_prob.shape),
        "log_prob_finite_count": finite_count,
        "log_prob_total_count": total_count,
        "log_prob_all_finite": finite_count == total_count,
        "accepted_shape": list(accepted.shape) if accepted.size else [],
        "accepted_sum": accepted_sum,
        "accepted_fraction_over_steps_walkers": round(accepted_sum / (SHORT_MCMC_STEPS * starts.shape[0]), 8),
        "step_logprob_rows": write_step_logprob_summary(log_prob),
    }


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
        "n_starts": N_STARTS,
        "short_mcmc_steps": SHORT_MCMC_STEPS,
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
        result["local_input_status"] = "OK"
        result["local_input_audit"] = ensure_local_inputs()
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

        st = time.time()
        l68b_mod = setup_model(DSGE, LOCAL_L68B_YAML)
        result["l68b_setup_status"] = "OK"
        result["l68b_setup_seconds"] = round(time.time() - st, 6)
        result["l68b_setup_summary"] = summarize_mod(l68b_mod)

        st = time.time()
        l68a_mod = setup_model(DSGE, LOCAL_L68A_YAML)
        result["l68a_setup_status"] = "OK"
        result["l68a_setup_seconds"] = round(time.time() - st, 6)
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
        starts = l68b_mod.get_par("prior", nsamples=N_STARTS, full=False, verbose=False)
        result["shared_prior_start_shape"] = list(starts.shape)
        l68b_rows = eval_starts(l68b_mod, starts, "L68-B_OFFICIAL_YAML_TOTAL_K_B")
        l68a_rows = eval_starts(l68a_mod, starts, "L68-A_VARIANT_BANK_HELD_KB_BB")
        all_rows = l68b_rows + l68a_rows
        write_logprob_table(all_rows)
        result["l68b_logprob_summary"] = summarize_logprob(l68b_rows)
        result["l68a_logprob_summary"] = summarize_logprob(l68a_rows)
        result["logprob_table_path"] = str(LOGPROB_TABLE_PATH)
        result["shared_start_loglike_diagnostic_pass"] = bool(
            result["l68a_logprob_summary"]["finite_count"] >= 100
            and result["l68b_logprob_summary"]["finite_count"] >= 100
        )
        result["loglike_gate_pass"] = bool(
            result["l68a_logprob_summary"]["finite_count"] > 0
            and result["l68b_logprob_summary"]["finite_count"] > 0
            and result["setup_contract_same_ndim"]
            and result["setup_contract_same_npriors"]
            and result["setup_contract_same_observables"]
        )
        result["loglike_gate_note"] = (
            "shared-start finite fraction is diagnostic; executable viability uses "
            "D43-style finite-start filtering for L68-A"
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "logprob", exc)
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    if result.get("loglike_gate_pass"):
        try:
            collect_st = time.time()
            finite_starts, rejected, attempted = collect_finite_starts(l68a_mod, N_STARTS)
            result["l68a_finite_start_collection_status"] = "OK"
            result["l68a_finite_start_collection_seconds"] = round(time.time() - collect_st, 6)
            result["l68a_finite_start_shape"] = list(finite_starts.shape)
            result["l68a_finite_start_attempted"] = int(attempted)
            result["l68a_finite_start_rejected_count"] = int(len(rejected))
            if finite_starts.shape == (N_STARTS, NDIM_EXPECTED):
                result["l68a_short_mcmc"] = run_short_mcmc(l68a_mod, finite_starts)
                result["short_mcmc_gate_pass"] = bool(
                    result["l68a_short_mcmc"]["chain_shape"] == [SHORT_MCMC_STEPS, N_STARTS, NDIM_EXPECTED]
                    and result["l68a_short_mcmc"]["log_prob_shape"] == [SHORT_MCMC_STEPS, N_STARTS]
                    and result["l68a_short_mcmc"]["log_prob_all_finite"]
                    and result["l68a_short_mcmc"]["accepted_sum"] > 0
                )
            else:
                result["short_mcmc_gate_pass"] = False
                result["short_mcmc_skip_reason"] = "unexpected finite start shape"
        except Exception as exc:  # noqa: BLE001
            fail_result(result, "short_mcmc", exc)
            result["short_mcmc_gate_pass"] = False
    else:
        result["short_mcmc_gate_pass"] = False
        result["short_mcmc_skip_reason"] = "loglike gate did not pass"

    result["contract_pass"] = bool(result.get("loglike_gate_pass") and result.get("short_mcmc_gate_pass"))
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
