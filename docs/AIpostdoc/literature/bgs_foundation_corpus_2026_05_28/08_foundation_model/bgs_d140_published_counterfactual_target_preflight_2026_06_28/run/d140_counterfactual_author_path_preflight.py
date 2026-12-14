#!/usr/bin/env python3
"""D140 source-faithful BGS author counterfactual preflight.

This diagnostic follows the computational core of the public author
`counterfactuals.py` script without plotting and without running MCMC.  It
loads the public `bgs_final0_meta.npz` and `bgs_final0_res.npz` files, inspects
their structure, and then attempts the author counterfactual sequence:
baseline, no CBL, no QE-bond, no QE-capital.  The script is deliberately
package-local and evidence-producing; failure is recorded as a structured
blocker rather than interpreted as a paper error.
"""

from __future__ import annotations

import argparse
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
import types
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = PKG / "output"
AUTHOR_CODE = PKG / "author_code_witnesses"
RESULT_JSON = RUN / "counterfactual_preflight_result.json"
SUMMARY_TSV = RUN / "counterfactual_summary_stats.tsv"
SHAPE_TSV = RUN / "author_output_shape_table.tsv"
DEPENDENCY_TSV = RUN / "author_code_dependency_table_d140.tsv"
AVAILABILITY_TSV = RUN / "large_output_availability_table_d140.tsv"
COMPAT_TSV = RUN / "d140_compatibility_shim_report.tsv"

META = OUTPUT / "bgs_final0_meta.npz"
RES = OUTPUT / "bgs_final0_res.npz"
SAMPLER = OUTPUT / "bgs_final0_sampler.h5"

PY38 = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")
TARGET_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]
TARGET_OBSERVABLES = ["Infl", "GZSpread"]
FACTORS = np.array([1.0, 1.0, 1.0, 4.0, 4.0, 4.0])
PAPER_HEADLINE = {
    "Infl": -0.9,
    "i": 8.0,
    "c": -1.2,
}

COMPAT_ROWS: list[dict[str, str]] = []


def rel(path: Path) -> str:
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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def jsonable(obj: Any) -> Any:
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.generic):
        return obj.item()
    return str(obj)


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or f"UNKNOWN:{proc.stderr.strip()}"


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
        COMPAT_ROWS.append({"shim": "numba.cache_removed", "status": "INSTALLED", "reason": "historical pydsge/grgrlib import compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "numba.cache_removed", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def install_compat_shims() -> None:
    try:
        import grgrlib.generic as generic

        core = types.ModuleType("grgrlib.core")
        for name in ["map2arr", "timeprint"]:
            if hasattr(generic, name):
                setattr(core, name, getattr(generic, name))
        sys.modules.setdefault("grgrlib.core", core)
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": "INSTALLED_OR_PRESENT", "reason": "historical pydsge import compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})

    try:
        import grgrlib.njitted as njitted
        import scipy.stats as ss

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
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": "INSTALLED", "reason": "sympy assumption compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def write_compat_report() -> None:
    write_tsv(COMPAT_TSV, COMPAT_ROWS, ["shim", "status", "reason"])


def availability_rows() -> list[dict[str, Any]]:
    rows = []
    for role, path, expected in [
        ("author_meta", META, "required"),
        ("author_res", RES, "required"),
        ("author_sampler", SAMPLER, "not_required_for_counterfactual_preflight"),
    ]:
        rows.append(
            {
                "role": role,
                "path": rel(path),
                "required_status": expected,
                "exists": path.exists(),
                "size_bytes": path.stat().st_size if path.exists() else "",
                "sha256": sha256(path) if path.exists() else "",
            }
        )
    write_tsv(AVAILABILITY_TSV, rows, ["role", "path", "required_status", "exists", "size_bytes", "sha256"])
    return rows


def dependency_rows() -> list[dict[str, Any]]:
    rows = [
        {
            "author_script": "counterfactuals.py",
            "operation": "DSGE.load(bgs_final0_meta.npz, force_parse=False)",
            "input_artifact": rel(META),
            "local_status": "present" if META.exists() else "missing",
            "claim_relevance": "loads estimated model used for Figure-2-style counterfactuals",
        },
        {
            "author_script": "counterfactuals.py",
            "operation": "mod0.load_estim()",
            "input_artifact": rel(META),
            "local_status": "runtime_checked_by_script",
            "claim_relevance": "initializes OBC estimation/filter machinery for stored posterior draws",
        },
        {
            "author_script": "counterfactuals.py",
            "operation": "mod0.load_rdict()",
            "input_artifact": rel(RES),
            "local_status": "present" if RES.exists() else "missing",
            "claim_relevance": "loads stored posterior parameter draws, initial states, and residual shocks",
        },
        {
            "author_script": "counterfactuals.py",
            "operation": "simulate baseline and masks e_cbl, e_qe_b, e_qe_k",
            "input_artifact": "in-memory model plus stored result dictionary",
            "local_status": "runtime_checked_by_script",
            "claim_relevance": "computes direct counterfactual quantities behind LSAP headline claims",
        },
        {
            "author_script": "counterfactuals.py",
            "operation": "plot PDFs",
            "input_artifact": "matplotlib/latex output",
            "local_status": "intentionally_skipped",
            "claim_relevance": "not required for numeric preflight; numeric arrays are the target",
        },
    ]
    write_tsv(DEPENDENCY_TSV, rows, ["author_script", "operation", "input_artifact", "local_status", "claim_relevance"])
    return rows


def inspect_npz(path: Path, role: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    z = np.load(path, allow_pickle=True)
    for key in z.files:
        arr = z[key]
        rows.append(
            {
                "role": role,
                "file": rel(path),
                "key": key,
                "shape": "x".join(map(str, arr.shape)),
                "dtype": str(arr.dtype),
                "size": arr.size,
            }
        )
    return rows


def load_author_model(result: dict[str, Any]):
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    install_numba_cache_shim()
    install_compat_shims()

    from pydsge import DSGE

    install_pydsge_symbol_shim()
    write_compat_report()

    mod0 = DSGE.load(str(META), force_parse=False)
    result["model_name"] = str(mod0.name)
    result["model_path"] = str(mod0.path)
    result["data_shape"] = list(getattr(mod0, "data").shape)
    result["data_index_start"] = str(mod0.data.index[0])
    result["data_index_end"] = str(mod0.data.index[-1])
    result["observables"] = list(getattr(mod0, "observables", []))
    mod0.debug = True
    mod0.load_estim(verbose=False)
    result["load_estim_status"] = "OK"
    result["ndim"] = int(getattr(mod0, "ndim"))
    result["shocks"] = list(getattr(mod0, "shocks", []))
    result["lks"] = list(map(int, getattr(mod0, "lks", [])))
    return mod0


def slice_source(source: dict[str, Any], sample_cap: int | None) -> dict[str, Any]:
    if sample_cap is None:
        return source
    sliced = {}
    for key, value in source.items():
        arr = np.asarray(value)
        if arr.shape and arr.shape[0] >= sample_cap:
            sliced[key] = arr[:sample_cap]
        else:
            sliced[key] = value
    return sliced


def finite_stat(arr: np.ndarray, reducer: str) -> float:
    with np.errstate(invalid="ignore"):
        value = np.nanmax(arr) if reducer == "max" else np.nanmin(arr)
    return float(value) if math.isfinite(float(value)) else math.nan


def summarize_delta(label: str, delta: np.ndarray, mod0, date_index, rows: list[dict[str, Any]]) -> None:
    vix = mod0.vix(TARGET_VARIABLES)
    start = int(np.nanargmax(np.isfinite(delta[..., 0]).any(axis=0))) if delta.ndim == 3 else 0
    for idx, variable in enumerate(TARGET_VARIABLES):
        series = FACTORS[idx] * np.mean(delta, axis=0)[:, vix[idx]]
        max_pos = int(np.nanargmax(series))
        min_pos = int(np.nanargmin(series))
        rows.append(
            {
                "component": label,
                "target_type": "state",
                "target": variable,
                "scale_factor": FACTORS[idx],
                "mean_max": finite_stat(series, "max"),
                "mean_max_date": str(date_index[max_pos]) if len(date_index) > max_pos else "",
                "mean_min": finite_stat(series, "min"),
                "mean_min_date": str(date_index[min_pos]) if len(date_index) > min_pos else "",
                "mean_start": float(series[start]) if len(series) > start else math.nan,
                "mean_end": float(series[-1]) if len(series) else math.nan,
            }
        )


def summarize_obs_delta(label: str, delta: np.ndarray, mod0, date_index, rows: list[dict[str, Any]]) -> None:
    oix = mod0.oix(TARGET_OBSERVABLES)
    for idx, observable in enumerate(TARGET_OBSERVABLES):
        series = 4.0 * np.mean(delta, axis=0)[:, oix[idx]]
        max_pos = int(np.nanargmax(series))
        min_pos = int(np.nanargmin(series))
        rows.append(
            {
                "component": label,
                "target_type": "observable",
                "target": observable,
                "scale_factor": 4.0,
                "mean_max": finite_stat(series, "max"),
                "mean_max_date": str(date_index[max_pos]) if len(date_index) > max_pos else "",
                "mean_min": finite_stat(series, "min"),
                "mean_min_date": str(date_index[min_pos]) if len(date_index) > min_pos else "",
                "mean_start": float(series[0]) if len(series) else math.nan,
                "mean_end": float(series[-1]) if len(series) else math.nan,
            }
        )


def run_counterfactual(mod0, source: dict[str, Any], sample_cap: int | None, result: dict[str, Any]) -> list[dict[str, Any]]:
    epsd0 = slice_source(source, sample_cap)
    result["sample_cap"] = sample_cap if sample_cap is not None else "full"
    result["sample_count"] = int(np.asarray(epsd0["pars"]).shape[0])
    result["result_shapes_used"] = {key: list(np.asarray(value).shape) for key, value in epsd0.items()}

    s = mod0.data.index.slice_indexer("2004Q4", "2020")
    result["paper_window_slice"] = [int(s.start or 0), int(s.stop or len(mod0.data.index)), s.step]
    result["paper_window_start"] = str(mod0.data.index[s][0])
    result["paper_window_end"] = str(mod0.data.index[s][-1])

    pars0 = epsd0["pars"]
    sim0, _, flags0 = mod0.simulate(epsd0, verbose=False)
    msk = mod0.mask
    msk["e_r"]["2007Q4":] = 0
    sim1, _, flags1 = mod0.simulate(epsd0, msk, verbose=False)
    msk = mod0.mask
    msk["e_cbl"][:] = 0
    sim2, _, flags2 = mod0.simulate(epsd0, msk, verbose=False)
    msk["e_qe_b"][:] = 0
    sim3, _, flags3 = mod0.simulate(source=epsd0, mask=msk, pars=pars0, verbose=False)
    msk["e_qe_k"][:] = 0
    sim4, _, flags4 = mod0.simulate(source=epsd0, mask=msk, pars=pars0, verbose=False)

    result["simulate_status"] = "OK"
    result["simulation_shapes"] = {
        "sim0": list(sim0.shape),
        "sim1_no_monetary_after_2007q4": list(sim1.shape),
        "sim2_no_cbl": list(sim2.shape),
        "sim3_no_cbl_no_qeb": list(sim3.shape),
        "sim4_no_cbl_no_qeb_no_qek": list(sim4.shape),
    }
    result["simulation_flag_counts"] = {
        "sim0": int(np.asarray(flags0).sum()),
        "sim1_no_monetary_after_2007q4": int(np.asarray(flags1).sum()),
        "sim2_no_cbl": int(np.asarray(flags2).sum()),
        "sim3_no_cbl_no_qeb": int(np.asarray(flags3).sum()),
        "sim4_no_cbl_no_qeb_no_qek": int(np.asarray(flags4).sum()),
    }

    oim0 = mod0.obs(sim0, pars=pars0)
    oim2 = mod0.obs(sim2, pars=pars0)
    oim3 = mod0.obs(sim3, pars=pars0)
    oim4 = mod0.obs(sim4, pars=pars0)
    result["observable_simulation_shapes"] = {
        "oim0": list(oim0.shape),
        "oim2": list(oim2.shape),
        "oim3": list(oim3.shape),
        "oim4": list(oim4.shape),
    }

    rows: list[dict[str, Any]] = []
    full_dates = mod0.data.index
    summarize_delta("CBL_author_state_sim0_minus_sim2", sim0 - sim2, mod0, full_dates, rows)
    summarize_delta("QEB_author_state_sim2_minus_sim3", sim2 - sim3, mod0, full_dates, rows)
    summarize_delta("QEK_author_state_sim3_minus_sim4", sim3 - sim4, mod0, full_dates, rows)
    summarize_delta("ALL_author_state_sim0_minus_sim4", sim0 - sim4, mod0, full_dates, rows)
    summarize_obs_delta("CBL_author_obs_oim0_minus_oim2", oim0 - oim2, mod0, full_dates, rows)
    summarize_obs_delta("QEB_author_obs_oim2_minus_oim3", oim2 - oim3, mod0, full_dates, rows)
    summarize_obs_delta("QEK_author_obs_oim3_minus_oim4", oim3 - oim4, mod0, full_dates, rows)
    summarize_obs_delta("ALL_author_obs_oim0_minus_oim4", oim0 - oim4, mod0, full_dates, rows)

    rows_window: list[dict[str, Any]] = []
    window_dates = mod0.data.index[s]
    summarize_delta("CBL_author_state_window_sim0_minus_sim2", (sim0 - sim2)[:, s, :], mod0, window_dates, rows_window)
    summarize_delta("QEB_author_state_window_sim2_minus_sim3", (sim2 - sim3)[:, s, :], mod0, window_dates, rows_window)
    summarize_delta("QEK_author_state_window_sim3_minus_sim4", (sim3 - sim4)[:, s, :], mod0, window_dates, rows_window)
    summarize_delta("ALL_author_state_window_sim0_minus_sim4", (sim0 - sim4)[:, s, :], mod0, window_dates, rows_window)
    summarize_obs_delta("CBL_author_obs_window_oim0_minus_oim2", (oim0 - oim2)[:, s, :], mod0, window_dates, rows_window)
    summarize_obs_delta("QEB_author_obs_window_oim2_minus_oim3", (oim2 - oim3)[:, s, :], mod0, window_dates, rows_window)
    summarize_obs_delta("QEK_author_obs_window_oim3_minus_oim4", (oim3 - oim4)[:, s, :], mod0, window_dates, rows_window)
    summarize_obs_delta("ALL_author_obs_window_oim0_minus_oim4", (oim0 - oim4)[:, s, :], mod0, window_dates, rows_window)
    for row in rows_window:
        row["window"] = "2004Q4_to_2020"
    for row in rows:
        row["window"] = "full_data_index"
    rows.extend(rows_window)

    headline_rows = []
    for target, paper_value in PAPER_HEADLINE.items():
        candidates = [row for row in rows if row["target"] == target and row["component"].startswith("ALL_") and row["window"] == "2004Q4_to_2020"]
        for row in candidates:
            headline_rows.append(
                {
                    "target": target,
                    "paper_headline_value": paper_value,
                    "local_mean_max": row["mean_max"],
                    "local_mean_max_date": row["mean_max_date"],
                    "local_mean_min": row["mean_min"],
                    "local_mean_min_date": row["mean_min_date"],
                    "component": row["component"],
                    "interpretation_status": "numeric_preflight_only_requires_paper_figure_mapping_before_claim",
                }
            )
    result["headline_candidate_rows"] = headline_rows
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample-cap", type=int, default=50, help="Number of author stored draws to use; <=0 means full.")
    parser.add_argument("--metadata-only", action="store_true", help="Only inspect files and load model/result dictionary.")
    args = parser.parse_args()

    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D140",
        "goal": "source-faithful author counterfactual preflight for BGS headline QE claims",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(),
        "non_claims": [
            "no_source_yaml_data_model_edit",
            "no_unbounded_mcmc",
            "no_published_paper_error_claim",
            "no_final_bgs_truth_claim",
            "no_headline_replication_claim_until_numeric_output_is_mapped_to_paper_figure_and_units",
        ],
    }

    try:
        dependency_rows()
        availability = availability_rows()
        result["artifact_availability"] = availability
        missing_required = [row for row in availability if row["required_status"] == "required" and not row["exists"]]
        if missing_required:
            result["verdict"] = "D140_COUNTERFACTUAL_TARGET_BLOCKED_BY_AUTHOR_OUTPUT_GAP"
            result["missing_required_artifacts"] = missing_required
            return

        shape_rows = inspect_npz(META, "author_meta") + inspect_npz(RES, "author_res")
        write_tsv(SHAPE_TSV, shape_rows, ["role", "file", "key", "shape", "dtype", "size"])
        result["npz_keys"] = {
            "meta": [row["key"] for row in shape_rows if row["role"] == "author_meta"],
            "res": [row["key"] for row in shape_rows if row["role"] == "author_res"],
        }

        mod0 = load_author_model(result)
        epsd0 = mod0.load_rdict()
        result["load_rdict_status"] = "OK"
        result["result_shapes_loaded"] = {key: list(np.asarray(value).shape) for key, value in epsd0.items()}
        result["result_flag_sum"] = int(np.asarray(epsd0.get("flags", [])).sum())

        if args.metadata_only:
            result["verdict"] = "D140_AUTHOR_OUTPUT_METADATA_AND_MODEL_LOAD_PASS"
            return

        sample_cap = None if args.sample_cap <= 0 else args.sample_cap
        rows = run_counterfactual(mod0, epsd0, sample_cap, result)
        fields = [
            "window",
            "component",
            "target_type",
            "target",
            "scale_factor",
            "mean_max",
            "mean_max_date",
            "mean_min",
            "mean_min_date",
            "mean_start",
            "mean_end",
        ]
        write_tsv(SUMMARY_TSV, rows, fields)
        result["summary_tsv"] = rel(SUMMARY_TSV)
        result["verdict"] = "D140_COUNTERFACTUAL_TARGET_REPRODUCTION_PREFLIGHT_READY"
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d140_preflight", exc)
        result["verdict"] = "D140_COUNTERFACTUAL_TARGET_BLOCKED_WITH_EXACT_RUNTIME_ERROR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=jsonable) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
