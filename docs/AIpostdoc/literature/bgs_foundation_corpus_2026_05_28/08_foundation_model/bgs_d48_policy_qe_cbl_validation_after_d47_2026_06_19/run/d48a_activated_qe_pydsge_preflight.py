#!/usr/bin/env python3
"""D48-A activated QE pydsge package-local setup/loglike preflight."""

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

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
LOCAL_INPUT_DIR = PKG_DIR / "local_inputs"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
SRC_YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
SRC_DATA_PATH = SRC_DIR / "BGS_est_data.csv"

LOCAL_DATA_PATH = LOCAL_INPUT_DIR / "BGS_est_data_copy.csv"
LOCAL_L68B_BENCHMARK = LOCAL_INPUT_DIR / "bgs_rnk_exo_l68b_benchmark_copy.yaml"
LOCAL_L68A_BENCHMARK = LOCAL_INPUT_DIR / "bgs_rnk_exo_l68a_benchmark_variant.yaml"
LOCAL_L68B_ACTIVATED = LOCAL_INPUT_DIR / "bgs_rnk_exo_l68b_activated_phi05.yaml"
LOCAL_L68A_ACTIVATED = LOCAL_INPUT_DIR / "bgs_rnk_exo_l68a_activated_phi05.yaml"

RESULT_PATH = RUN_DIR / "d48a_activated_qe_pydsge_preflight_result.json"
LOGPROB_TABLE_PATH = RUN_DIR / "d48a_activated_qe_logprob_table.tsv"
VARIANT_DIFF_PATH = PKG_DIR / "d48a_declared_variant_diffs.md"
SOURCE_AUDIT_PATH = PKG_DIR / "source_copy_hash_audit.tsv"
COMPAT_PATH = RUN_DIR / "d48a_compatibility_shim_report.tsv"

OFFICIAL_L68B_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))"
VARIANT_L68A_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))"
PHI_QEB_BENCHMARK_ROW = "    phi_qeb : 0."
PHI_QEK_BENCHMARK_ROW = "    phi_qek : 0."
PHI_QEB_ACTIVE_ROW = "    phi_qeb : 0.5"
PHI_QEK_ACTIVE_ROW = "    phi_qek : 0.5"

N_SHARED_STARTS = 64
MAX_ATTEMPTS = 256
NDIM_EXPECTED = 54
COMPAT_ROWS: list[dict[str, str]] = []


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def replace_once(text: str, old: str, new: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"expected exactly one occurrence of {old!r}, found {count}")
    return text.replace(old, new, 1)


def diff_change_lines(original: str, modified: str, fromfile: str, tofile: str) -> tuple[str, list[str]]:
    diff = "\n".join(
        difflib.unified_diff(
            original.splitlines(),
            modified.splitlines(),
            fromfile=fromfile,
            tofile=tofile,
            lineterm="",
        )
    )
    changes = [
        line for line in diff.splitlines()
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))
    ]
    return diff, changes


def ensure_local_inputs() -> dict[str, object]:
    LOCAL_INPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_YAML_PATH, LOCAL_L68B_BENCHMARK)
    shutil.copy2(SRC_DATA_PATH, LOCAL_DATA_PATH)

    source_text = LOCAL_L68B_BENCHMARK.read_text(encoding="utf-8")
    l68a_text = replace_once(source_text, OFFICIAL_L68B_ROW, VARIANT_L68A_ROW)
    l68b_active_text = replace_once(
        replace_once(source_text, PHI_QEB_BENCHMARK_ROW, PHI_QEB_ACTIVE_ROW),
        PHI_QEK_BENCHMARK_ROW,
        PHI_QEK_ACTIVE_ROW,
    )
    l68a_active_text = replace_once(
        replace_once(l68a_text, PHI_QEB_BENCHMARK_ROW, PHI_QEB_ACTIVE_ROW),
        PHI_QEK_BENCHMARK_ROW,
        PHI_QEK_ACTIVE_ROW,
    )

    LOCAL_L68A_BENCHMARK.write_text(l68a_text, encoding="utf-8")
    LOCAL_L68B_ACTIVATED.write_text(l68b_active_text, encoding="utf-8")
    LOCAL_L68A_ACTIVATED.write_text(l68a_active_text, encoding="utf-8")

    diffs = []
    expected = {}
    for name, modified, path, expected_lines in [
        (
            "L68-A benchmark",
            l68a_text,
            LOCAL_L68A_BENCHMARK,
            ["-" + OFFICIAL_L68B_ROW, "+" + VARIANT_L68A_ROW],
        ),
        (
            "L68-B activated",
            l68b_active_text,
            LOCAL_L68B_ACTIVATED,
            [
                "-" + PHI_QEB_BENCHMARK_ROW,
                "+" + PHI_QEB_ACTIVE_ROW,
                "-" + PHI_QEK_BENCHMARK_ROW,
                "+" + PHI_QEK_ACTIVE_ROW,
            ],
        ),
        (
            "L68-A activated",
            l68a_active_text,
            LOCAL_L68A_ACTIVATED,
            [
                "-" + OFFICIAL_L68B_ROW,
                "+" + VARIANT_L68A_ROW,
                "-" + PHI_QEB_BENCHMARK_ROW,
                "+" + PHI_QEB_ACTIVE_ROW,
                "-" + PHI_QEK_BENCHMARK_ROW,
                "+" + PHI_QEK_ACTIVE_ROW,
            ],
        ),
    ]:
        diff, changes = diff_change_lines(source_text, modified, str(LOCAL_L68B_BENCHMARK), str(path))
        diffs.append(f"## {name}\n\n```diff\n{diff}\n```\n")
        declared_diff_only = sorted(changes) == sorted(expected_lines) and len(changes) == len(expected_lines)
        expected[name] = {
            "path": str(path),
            "change_lines": changes,
            "expected_change_lines": expected_lines,
            "declared_diff_only": declared_diff_only,
            "sha256": sha256(path),
        }
    VARIANT_DIFF_PATH.write_text(
        "# D48-A Declared Package-Local Variant Diffs\n\n"
        "Source YAML is not edited. Activated variants are non-benchmark diagnostics.\n\n"
        + "\n".join(diffs),
        encoding="utf-8",
    )

    rows = [
        {"artifact": "source_yaml_initial", "path": str(SRC_YAML_PATH), "sha256": sha256(SRC_YAML_PATH)},
        {"artifact": "source_data_initial", "path": str(SRC_DATA_PATH), "sha256": sha256(SRC_DATA_PATH)},
        {"artifact": "local_l68b_benchmark", "path": str(LOCAL_L68B_BENCHMARK), "sha256": sha256(LOCAL_L68B_BENCHMARK)},
        {"artifact": "local_l68a_benchmark", "path": str(LOCAL_L68A_BENCHMARK), "sha256": sha256(LOCAL_L68A_BENCHMARK)},
        {"artifact": "local_l68b_activated", "path": str(LOCAL_L68B_ACTIVATED), "sha256": sha256(LOCAL_L68B_ACTIVATED)},
        {"artifact": "local_l68a_activated", "path": str(LOCAL_L68A_ACTIVATED), "sha256": sha256(LOCAL_L68A_ACTIVATED)},
        {"artifact": "local_data_copy", "path": str(LOCAL_DATA_PATH), "sha256": sha256(LOCAL_DATA_PATH)},
    ]
    with SOURCE_AUDIT_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["artifact", "path", "sha256"])
        writer.writeheader()
        writer.writerows(rows)

    return {
        "source_yaml_hash_initial": rows[0]["sha256"],
        "source_data_hash_initial": rows[1]["sha256"],
        "variant_diffs": expected,
        "all_declared_diffs_only": all(item["declared_diff_only"] for item in expected.values()),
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
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": "INSTALLED_IN_PROCESS", "reason": "consistent D37-D48 compatibility"})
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
        "phi_qeb": float(mod.get_par("phi_qeb")),
        "phi_qek": float(mod.get_par("phi_qek")),
    }


def logprob(mod, draw: np.ndarray) -> tuple[str, object, bool, str]:
    try:
        value = mod.lprob(draw, linear=None, verbose=False, lprob_seed="set")
        finite = bool(math.isfinite(float(value)))
        return "OK", float(value), finite, ""
    except Exception as exc:  # noqa: BLE001
        return f"ERROR:{type(exc).__name__}", "NA", False, str(exc)


def eval_shared_draws(mods: dict[str, object], seed_mod) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    attempts = 0
    accepted = 0
    while accepted < N_SHARED_STARTS and attempts < MAX_ATTEMPTS:
        batch = seed_mod.get_par("prior", nsamples=min(64, MAX_ATTEMPTS - attempts), full=False, verbose=False)
        for draw in batch:
            row: dict[str, object] = {"attempt_index": attempts, "accepted_index": accepted}
            all_finite = True
            for branch_id, mod in mods.items():
                status, lp, finite, error = logprob(mod, draw)
                row[f"{branch_id}_status"] = status
                row[f"{branch_id}_log_prob"] = lp
                row[f"{branch_id}_finite"] = finite
                row[f"{branch_id}_error"] = error
                all_finite = all_finite and finite
            row["common_finite_all_branches"] = all_finite
            attempts += 1
            rows.append(row)
            if all_finite:
                accepted += 1
            if accepted >= N_SHARED_STARTS:
                break
    return rows


def write_logprob_table(rows: list[dict[str, object]], branch_ids: list[str]) -> None:
    fieldnames = ["attempt_index", "accepted_index", "common_finite_all_branches"]
    for branch_id in branch_ids:
        fieldnames.extend([
            f"{branch_id}_status",
            f"{branch_id}_log_prob",
            f"{branch_id}_finite",
            f"{branch_id}_error",
        ])
    with LOGPROB_TABLE_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def summarize_logprob(rows: list[dict[str, object]], branch_id: str) -> dict[str, object]:
    values = [float(row[f"{branch_id}_log_prob"]) for row in rows if row.get(f"{branch_id}_finite")]
    out: dict[str, object] = {
        "finite_count": len(values),
        "rows": len(rows),
    }
    if rows:
        out["finite_fraction"] = len(values) / len(rows)
    if values:
        arr = np.asarray(values, dtype=float)
        out.update({
            "min": float(np.min(arr)),
            "median": float(np.median(arr)),
            "max": float(np.max(arr)),
        })
    return out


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
        "n_shared_starts": N_SHARED_STARTS,
        "max_attempts": MAX_ATTEMPTS,
        "non_claims": [
            "no_source_edit",
            "no_mcmc",
            "no_posterior",
            "no_convergence",
            "no_counterfactual",
            "no_shock_extraction",
            "no_benchmark_endogenous_qe_validation",
            "no_policy_qe_transmission_validation",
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

    branch_paths = {
        "l68b_benchmark": LOCAL_L68B_BENCHMARK,
        "l68a_benchmark": LOCAL_L68A_BENCHMARK,
        "l68b_activated": LOCAL_L68B_ACTIVATED,
        "l68a_activated": LOCAL_L68A_ACTIVATED,
    }

    try:
        from pydsge import DSGE

        mods = {}
        summaries = {}
        for branch_id, path in branch_paths.items():
            st = time.time()
            mod = setup_model(DSGE, path)
            mods[branch_id] = mod
            summaries[branch_id] = summarize_mod(mod)
            summaries[branch_id]["setup_seconds"] = round(time.time() - st, 6)
        result["setup_status"] = "OK"
        result["setup_summaries"] = summaries
        result["setup_contract_same_ndim"] = all(summary["ndim"] == NDIM_EXPECTED for summary in summaries.values())
        result["setup_contract_same_observables"] = len({tuple(summary["observables"]) for summary in summaries.values()}) == 1
        result["activation_contract_pass"] = (
            summaries["l68b_benchmark"]["phi_qeb"] == 0.0
            and summaries["l68b_benchmark"]["phi_qek"] == 0.0
            and summaries["l68a_benchmark"]["phi_qeb"] == 0.0
            and summaries["l68a_benchmark"]["phi_qek"] == 0.0
            and summaries["l68b_activated"]["phi_qeb"] == 0.5
            and summaries["l68b_activated"]["phi_qek"] == 0.5
            and summaries["l68a_activated"]["phi_qeb"] == 0.5
            and summaries["l68a_activated"]["phi_qek"] == 0.5
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "setup", exc)
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    try:
        rows = eval_shared_draws(mods, mods["l68b_benchmark"])
        branch_ids = list(branch_paths.keys())
        write_logprob_table(rows, branch_ids)
        result["logprob_table_path"] = str(LOGPROB_TABLE_PATH)
        result["logprob_rows"] = len(rows)
        result["common_finite_all_count"] = sum(1 for row in rows if row["common_finite_all_branches"])
        result["logprob_summaries"] = {
            branch_id: summarize_logprob(rows, branch_id) for branch_id in branch_ids
        }
        result["logprob_smoke_gate_pass"] = result["common_finite_all_count"] >= N_SHARED_STARTS
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "logprob", exc)
        result["logprob_smoke_gate_pass"] = False

    result["source_yaml_hash_final"] = sha256(SRC_YAML_PATH)
    result["source_data_hash_final"] = sha256(SRC_DATA_PATH)
    result["source_yaml_unchanged"] = result["source_yaml_hash_final"] == result["local_input_audit"]["source_yaml_hash_initial"]
    result["source_data_unchanged"] = result["source_data_hash_final"] == result["local_input_audit"]["source_data_hash_initial"]
    result["contract_pass"] = bool(
        result["local_input_audit"]["all_declared_diffs_only"]
        and result.get("setup_contract_same_ndim")
        and result.get("setup_contract_same_observables")
        and result.get("activation_contract_pass")
        and result.get("logprob_smoke_gate_pass")
        and result.get("source_yaml_unchanged")
        and result.get("source_data_unchanged")
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
