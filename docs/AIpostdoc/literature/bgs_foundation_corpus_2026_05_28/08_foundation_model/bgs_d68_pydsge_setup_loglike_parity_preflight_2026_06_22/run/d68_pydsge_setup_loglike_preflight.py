#!/usr/bin/env python3
"""D68 package-local pydsge setup/loglike preflight for D63/D64 surfaces."""

from __future__ import annotations

import csv
import difflib
import hashlib
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
import types
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG_DIR = Path(__file__).resolve().parents[1]
RUN_DIR = Path(__file__).resolve().parent
LOCAL_INPUT_DIR = PKG_DIR / "local_inputs"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

SRC_YAML_PATH = SRC_DIR / "bgs_rnk_exo.yaml"
SRC_DATA_PATH = SRC_DIR / "BGS_est_data.csv"
LOCAL_DATA_PATH = LOCAL_INPUT_DIR / "BGS_est_data_d68_copy.csv"

D63_MODE = FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat"
D64_MODE = FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat"

RESULT_PATH = RUN_DIR / "d68_pydsge_setup_loglike_preflight_result.json"
SUMMARY_TABLE_PATH = RUN_DIR / "d68_candidate_setup_summary.tsv"
LOGPROB_TABLE_PATH = RUN_DIR / "d68_candidate_logprob_table.tsv"
RESTRICTION_TABLE_PATH = RUN_DIR / "d68_restriction_mapping.tsv"
MODE_PROJECTION_TABLE_PATH = RUN_DIR / "d68_mode_projection_table.tsv"
COMPAT_PATH = RUN_DIR / "d68_compatibility_shim_report.tsv"
SOURCE_AUDIT_PATH = PKG_DIR / "d68_source_copy_hash_audit.tsv"
VARIANT_DIFF_PATH = PKG_DIR / "d68_declared_variant_diffs.md"

OFFICIAL_L68B_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))"
VARIANT_L68A_ROW = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))"

EXPECTED_OBSERVABLES = [
    "GDP",
    "Cons",
    "Inv",
    "Lab",
    "Infl",
    "Wage",
    "FFR",
    "CB_Bonds_10Y",
    "CBL",
    "CB_Loans",
    "GZSpread",
]

TARGET_FINITE_DRAWS = 4
MAX_DRAW_ATTEMPTS = 80
EXPECTED_NDIM = 43
COMPAT_ROWS: list[dict[str, str]] = []

FIXED_BY_CANDIDATE = {
    "D63": {
        "lamb_cbl": 2.0,
        "mean_spread": 0.5739,
        "mean_term_spread": 0.1975,
        "pac": 1.0,
        "rho_g": 0.8,
        "rho_gz": 0.01,
        "rho_i": 0.5,
        "rho_w": 0.7,
        "rho_z": 0.7,
        "theta": 0.95,
        "zeta_w": 0.7,
    },
    "D64": {
        "LEV": 1.298515716540152,
        "lamb_cbl": 2.0,
        "mean_spread": 0.5739,
        "mean_term_spread": 0.1975,
        "phi_y": 0.01788098939115143,
        "rho_g": 0.8,
        "rho_gz": 0.01,
        "rho_i": 0.5,
        "rho_w": 0.7,
        "rho_z": 0.7,
        "zeta_w": 0.7,
    },
}

ACTIVE_START_OVERRIDES = {
    "D63": {
        "LEV": 2.0,
        "phi_y": 0.125,
    },
    "D64": {
        "pac": 0.572,
        "theta": 0.823,
    },
}

SHOCK_NAME_MAP = {
    "e_z": "sig_z",
    "e_u": "sig_u",
    "e_g": "sig_g",
    "e_i": "sig_i",
    "e_r": "sig_r",
    "e_p": "sig_p",
    "e_w": "sig_w",
    "e_lk": "sig_lk",
    "e_qe_b": "sig_qe_b",
    "e_qe_k": "sig_qe_k",
    "e_cbl": "sig_cbl",
}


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


def git_commit(root: Path) -> str:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(root),
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return proc.stdout.strip()
    except Exception as exc:  # noqa: BLE001
        return f"UNKNOWN:{type(exc).__name__}:{exc}"


def write_tsv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-40:]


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
        COMPAT_ROWS.append({
            "shim": "numba.cache_false_for_import_preflight",
            "status": "INSTALLED_IN_PROCESS",
            "reason": "same compatibility repair used by D38/D48 for historical pydsge/grgrlib stack",
        })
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
    write_tsv(COMPAT_PATH, COMPAT_ROWS, ["shim", "status", "reason"])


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


def l68a_text_from_source() -> str:
    source = SRC_YAML_PATH.read_text(encoding="utf-8")
    count = source.count(OFFICIAL_L68B_ROW)
    if count != 1:
        raise RuntimeError(f"expected one L68-B row occurrence, found {count}")
    return source.replace(OFFICIAL_L68B_ROW, VARIANT_L68A_ROW, 1)


def value_text(value: float) -> str:
    return f"{value:.15g}"


def calibration_value(text: str, name: str) -> str:
    pattern = re.compile(rf"^(\s{{4}}{re.escape(name)}\s*:\s*)(.*?)(\s*(?:#.*)?)$", re.M)
    match = pattern.search(text)
    if not match:
        return "MISSING"
    return match.group(2).strip()


def set_calibration_value(text: str, name: str, value: float) -> str:
    pattern = re.compile(rf"^(\s{{4}}{re.escape(name)}\s*:\s*)(.*?)(\s*(?:#.*)?)$", re.M)

    def repl(match: re.Match[str]) -> str:
        return f"{match.group(1)}{value_text(value)}{match.group(3)}"

    new_text, count = pattern.subn(repl, text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one calibration row for {name}, found {count}")
    return new_text


def prior_row(text: str, name: str) -> str:
    pattern = re.compile(rf"^\s{{4}}{re.escape(name)}[ \t]*:[ \t]*\[.*?\][ \t]*(?:#.*)?$", re.M)
    match = pattern.search(text)
    return match.group(0).strip() if match else "MISSING"


def remove_prior_row(text: str, name: str) -> str:
    pattern = re.compile(rf"^\s{{4}}{re.escape(name)}[ \t]*:[ \t]*\[.*?\][ \t]*(?:#.*)?\n?", re.M)
    new_text, count = pattern.subn("", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one prior row for {name}, found {count}")
    return new_text


def parse_prior_names_from_text(text: str) -> list[str]:
    match = re.search(r"^estimation:\s*$", text, re.M)
    if not match:
        raise RuntimeError("estimation section not found")
    prior_match = re.search(r"^\s{2}prior:\s*$", text[match.start():], re.M)
    if not prior_match:
        raise RuntimeError("prior section not found")
    start = match.start() + prior_match.end()
    tail = text[start:]
    rows: list[str] = []
    for line in tail.splitlines():
        if line and not line.startswith(" ") and not line.startswith("#"):
            break
        row_match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*\[", line)
        if row_match:
            rows.append(row_match.group(1))
    return rows


def apply_candidate_restriction(candidate: str, base_text: str) -> tuple[str, list[dict[str, Any]]]:
    text = base_text
    rows: list[dict[str, Any]] = []

    for name, fixed_value in FIXED_BY_CANDIDATE[candidate].items():
        old_param = calibration_value(text, name)
        old_prior = prior_row(text, name)
        text = set_calibration_value(text, name, fixed_value)
        text = remove_prior_row(text, name)
        rows.append({
            "candidate": candidate,
            "parameter": name,
            "action": "fixed_remove_from_prior_set_calibration",
            "old_calibration": old_param,
            "new_calibration": fixed_value,
            "old_prior": old_prior,
            "new_prior": "REMOVED",
        })

    for name, start_value in ACTIVE_START_OVERRIDES[candidate].items():
        old_param = calibration_value(text, name)
        old_prior = prior_row(text, name)
        text = set_calibration_value(text, name, start_value)
        rows.append({
            "candidate": candidate,
            "parameter": name,
            "action": "active_start_calibration_override_keep_prior",
            "old_calibration": old_param,
            "new_calibration": start_value,
            "old_prior": old_prior,
            "new_prior": old_prior,
        })

    return text, rows


def ensure_local_inputs() -> dict[str, Any]:
    LOCAL_INPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_DATA_PATH, LOCAL_DATA_PATH)

    source_text = SRC_YAML_PATH.read_text(encoding="utf-8")
    l68a_text = l68a_text_from_source()

    restriction_rows: list[dict[str, Any]] = []
    variant_info: dict[str, Any] = {}
    diff_sections = [
        "# D68 Declared Package-Local Variant Diffs",
        "",
        "Source YAML/data are not edited. D68 variants start from the L68-A corrected net-worth row and then impose D63/D64 restricted estimation surfaces.",
        "",
    ]

    for candidate in ["D63", "D64"]:
        modified_text, rows = apply_candidate_restriction(candidate, l68a_text)
        restriction_rows.extend(rows)
        path = LOCAL_INPUT_DIR / f"bgs_rnk_exo_l68a_{candidate.lower()}_restricted.yaml"
        path.write_text(modified_text, encoding="utf-8")
        diff = "\n".join(
            difflib.unified_diff(
                source_text.splitlines(),
                modified_text.splitlines(),
                fromfile=rel(SRC_YAML_PATH),
                tofile=rel(path),
                lineterm="",
            )
        )
        prior_names = parse_prior_names_from_text(modified_text)
        variant_info[candidate] = {
            "yaml_path": str(path),
            "sha256": sha256(path),
            "prior_count": len(prior_names),
            "prior_names": prior_names,
            "fixed_removed": sorted(FIXED_BY_CANDIDATE[candidate].keys()),
            "active_start_overrides": ACTIVE_START_OVERRIDES[candidate],
            "declared_fixed_removed_count": len(FIXED_BY_CANDIDATE[candidate]),
            "expected_prior_count": EXPECTED_NDIM,
            "declared_diff_scope": "L68-A row plus candidate fixed-row removals/calibration overrides",
        }
        diff_sections.append(f"## {candidate}")
        diff_sections.append("")
        diff_sections.append("```diff")
        diff_sections.append(diff)
        diff_sections.append("```")
        diff_sections.append("")

    VARIANT_DIFF_PATH.write_text("\n".join(diff_sections), encoding="utf-8")
    write_tsv(
        RESTRICTION_TABLE_PATH,
        restriction_rows,
        ["candidate", "parameter", "action", "old_calibration", "new_calibration", "old_prior", "new_prior"],
    )
    audit_rows = [
        {"artifact": "source_yaml_initial", "path": str(SRC_YAML_PATH), "sha256": sha256(SRC_YAML_PATH)},
        {"artifact": "source_data_initial", "path": str(SRC_DATA_PATH), "sha256": sha256(SRC_DATA_PATH)},
        {"artifact": "local_data_copy", "path": str(LOCAL_DATA_PATH), "sha256": sha256(LOCAL_DATA_PATH)},
    ]
    for candidate, info in variant_info.items():
        audit_rows.append({"artifact": f"{candidate.lower()}_restricted_yaml", "path": info["yaml_path"], "sha256": info["sha256"]})
    write_tsv(SOURCE_AUDIT_PATH, audit_rows, ["artifact", "path", "sha256"])
    return {
        "source_yaml_hash_initial": sha256(SRC_YAML_PATH),
        "source_data_hash_initial": sha256(SRC_DATA_PATH),
        "local_data_hash": sha256(LOCAL_DATA_PATH),
        "variant_info": variant_info,
        "restriction_table_path": str(RESTRICTION_TABLE_PATH),
        "variant_diff_path": str(VARIANT_DIFF_PATH),
    }


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def read_mode(path: Path) -> dict[str, float]:
    data = sio.loadmat(path)
    names = mat_names(data["parameter_names"])
    values = data["xparam1"].reshape(-1)
    mapped: dict[str, float] = {}
    for name, value in zip(names, values):
        mapped[SHOCK_NAME_MAP.get(name, name)] = float(value)
    return mapped


def project_mode(candidate: str, prior_names: list[str]) -> tuple[list[float], list[dict[str, Any]], bool]:
    mode_map = read_mode(D63_MODE if candidate == "D63" else D64_MODE)
    rows: list[dict[str, Any]] = []
    vector: list[float] = []
    complete = True
    for index, name in enumerate(prior_names):
        if name in mode_map:
            value: Any = mode_map[name]
            status = "mapped_from_dynare_mode"
            vector.append(float(value))
        else:
            value = "MISSING"
            status = "missing_from_dynare_mode"
            complete = False
        rows.append({
            "candidate": candidate,
            "prior_index": index,
            "pydsge_prior_name": name,
            "dynare_mode_value": value,
            "projection_status": status,
        })
    return vector, rows, complete


def setup_model(DSGE, yaml_path: Path):
    mod = DSGE.read(str(yaml_path))
    data = read_bgs_data()
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1973Q1", end="2019Q4")
    mod.prep_estim(N=350, seed=0, verbose=False)
    obs_cov = mod.create_obs_cov(1e-1)
    ffr_index = mod.observables.index("FFR")
    obs_cov[ffr_index, ffr_index] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded, zlb


def logprob(mod, draw: np.ndarray) -> tuple[str, Any, bool, str]:
    try:
        value = mod.lprob(draw, linear=None, verbose=False, lprob_seed="set")
        finite = bool(math.isfinite(float(value)))
        return "OK", float(value), finite, ""
    except Exception as exc:  # noqa: BLE001
        return f"ERROR:{type(exc).__name__}", "NA", False, str(exc)


def collect_logprob_rows(candidate: str, mod, mode_vector: list[float], mode_complete: bool) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    finite_prior = 0
    attempts = 0

    if mode_complete:
        status, value, finite, error = logprob(mod, np.asarray(mode_vector, dtype=float))
        rows.append({
            "candidate": candidate,
            "draw_type": "projected_dynare_mode",
            "draw_index": 0,
            "status": status,
            "log_prob": value,
            "finite": finite,
            "error": error,
        })

    while finite_prior < TARGET_FINITE_DRAWS and attempts < MAX_DRAW_ATTEMPTS:
        batch_n = min(16, MAX_DRAW_ATTEMPTS - attempts)
        draws = mod.get_par("prior", nsamples=batch_n, full=False, verbose=False)
        for draw in draws:
            attempts += 1
            status, value, finite, error = logprob(mod, draw)
            rows.append({
                "candidate": candidate,
                "draw_type": "restricted_prior_draw",
                "draw_index": attempts,
                "status": status,
                "log_prob": value,
                "finite": finite,
                "error": error,
            })
            if finite:
                finite_prior += 1
            if finite_prior >= TARGET_FINITE_DRAWS or attempts >= MAX_DRAW_ATTEMPTS:
                break

    return rows, {
        "target_finite_prior_draws": TARGET_FINITE_DRAWS,
        "max_draw_attempts": MAX_DRAW_ATTEMPTS,
        "prior_draw_attempts": attempts,
        "finite_prior_draws": finite_prior,
        "finite_prior_draw_gate_pass": finite_prior >= TARGET_FINITE_DRAWS,
        "projected_dynare_mode_gate_pass": bool(
            any(row["draw_type"] == "projected_dynare_mode" and row["finite"] for row in rows)
        ) if mode_complete else False,
        "projected_dynare_mode_complete": mode_complete,
    }


def summarize_mod(candidate: str, mod, loaded, zlb: float, get_ll_status: str, get_ll_value: Any) -> dict[str, Any]:
    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    return {
        "candidate": candidate,
        "ndim": int(getattr(mod, "ndim", -1)),
        "npriors": len(getattr(mod, "prior", {})),
        "prior_names": prior_names,
        "observables": list(getattr(mod, "observables", []) or []),
        "n_observables": len(getattr(mod, "observables", []) or []),
        "loaded_data_shape": list(getattr(loaded, "shape", [])),
        "elb_level": zlb,
        "get_ll_status": get_ll_status,
        "get_ll_value": get_ll_value,
        "get_ll_finite": bool(isinstance(get_ll_value, float) and math.isfinite(get_ll_value)),
        "parameter_values_for_fixed_names": {
            name: float(mod.get_par(name)) for name in FIXED_BY_CANDIDATE[candidate]
        },
        "parameter_values_for_active_start_names": {
            name: float(mod.get_par(name)) for name in ACTIVE_START_OVERRIDES[candidate]
        },
    }


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D68",
        "role": "bounded_pydsge_setup_loglike_preflight_not_posterior",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": git_commit(ROOT),
        "command": "timeout 1800 conda run -n bgs-pydsge-py38 python " + str(Path(__file__)),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "source_yaml_path": str(SRC_YAML_PATH),
        "source_data_path": str(SRC_DATA_PATH),
        "non_claims": [
            "no_source_edit",
            "no_mcmc",
            "no_posterior_validity",
            "no_convergence",
            "no_pydsge_dynare_likelihood_equivalence",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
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

    setup_rows: list[dict[str, Any]] = []
    logprob_rows: list[dict[str, Any]] = []
    projection_rows: list[dict[str, Any]] = []
    candidate_results: dict[str, Any] = {}

    try:
        from pydsge import DSGE
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "pydsge_import", exc)
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return
    result["pydsge_import_status"] = "OK"

    variant_info = result["local_input_audit"]["variant_info"]
    for candidate in ["D63", "D64"]:
        candidate_started = time.time()
        candidate_result: dict[str, Any] = {
            "candidate": candidate,
            "yaml_path": variant_info[candidate]["yaml_path"],
        }
        try:
            yaml_path = Path(variant_info[candidate]["yaml_path"])
            mod, loaded, zlb = setup_model(DSGE, yaml_path)
            try:
                ll_value = mod.get_ll(verbose=False)
                get_ll_status = "OK"
                get_ll_value: Any = float(ll_value)
            except Exception as exc:  # noqa: BLE001
                get_ll_status = f"ERROR:{type(exc).__name__}"
                get_ll_value = str(exc)

            summary = summarize_mod(candidate, mod, loaded, zlb, get_ll_status, get_ll_value)
            mode_vector, rows, complete = project_mode(candidate, summary["prior_names"])
            projection_rows.extend(rows)
            rows_lp, lp_summary = collect_logprob_rows(candidate, mod, mode_vector, complete)
            logprob_rows.extend(rows_lp)

            candidate_result.update(summary)
            candidate_result.update(lp_summary)
            candidate_result["setup_status"] = "OK"
            candidate_result["setup_seconds"] = round(time.time() - candidate_started, 6)
            candidate_result["dimension_gate_pass"] = summary["ndim"] == EXPECTED_NDIM and summary["npriors"] == EXPECTED_NDIM
            candidate_result["observable_gate_pass"] = summary["observables"] == EXPECTED_OBSERVABLES
            candidate_result["get_ll_gate_pass"] = summary["get_ll_finite"]
            candidate_result["fixed_parameter_gate_pass"] = all(
                math.isclose(candidate_result["parameter_values_for_fixed_names"][name], value, rel_tol=0.0, abs_tol=1e-10)
                for name, value in FIXED_BY_CANDIDATE[candidate].items()
            )
            candidate_result["active_start_parameter_gate_pass"] = all(
                math.isclose(candidate_result["parameter_values_for_active_start_names"][name], value, rel_tol=0.0, abs_tol=1e-10)
                for name, value in ACTIVE_START_OVERRIDES[candidate].items()
            )
            candidate_result["active_start_parameter_status"] = (
                "EXPLANATORY_ONLY_POST_PREP_ESTIM_RESETS_ACTIVE_PARAMETERS_TO_PRIOR_MEAN"
                if not candidate_result["active_start_parameter_gate_pass"]
                else "MATCHED_AFTER_PREP_ESTIM"
            )
            candidate_result["candidate_preflight_gate_pass"] = bool(
                candidate_result["dimension_gate_pass"]
                and candidate_result["observable_gate_pass"]
                and candidate_result["get_ll_gate_pass"]
                and candidate_result["finite_prior_draw_gate_pass"]
                and candidate_result["projected_dynare_mode_gate_pass"]
                and candidate_result["fixed_parameter_gate_pass"]
            )
        except Exception as exc:  # noqa: BLE001
            fail_result(candidate_result, "candidate_setup_or_logprob", exc)
            candidate_result["setup_status"] = "ERROR"
            candidate_result["setup_seconds"] = round(time.time() - candidate_started, 6)
            candidate_result["candidate_preflight_gate_pass"] = False

        candidate_results[candidate] = candidate_result
        setup_rows.append({
            "candidate": candidate,
            "setup_status": candidate_result.get("setup_status"),
            "ndim": candidate_result.get("ndim", "NA"),
            "npriors": candidate_result.get("npriors", "NA"),
            "n_observables": candidate_result.get("n_observables", "NA"),
            "loaded_data_shape": candidate_result.get("loaded_data_shape", "NA"),
            "get_ll_status": candidate_result.get("get_ll_status", "NA"),
            "get_ll_value": candidate_result.get("get_ll_value", "NA"),
            "dimension_gate_pass": candidate_result.get("dimension_gate_pass", False),
            "observable_gate_pass": candidate_result.get("observable_gate_pass", False),
            "fixed_parameter_gate_pass": candidate_result.get("fixed_parameter_gate_pass", False),
            "active_start_parameter_gate_pass": candidate_result.get("active_start_parameter_gate_pass", False),
            "active_start_parameter_status": candidate_result.get("active_start_parameter_status", "NA"),
            "finite_prior_draw_gate_pass": candidate_result.get("finite_prior_draw_gate_pass", False),
            "projected_dynare_mode_gate_pass": candidate_result.get("projected_dynare_mode_gate_pass", False),
            "candidate_preflight_gate_pass": candidate_result.get("candidate_preflight_gate_pass", False),
        })

    write_tsv(
        SUMMARY_TABLE_PATH,
        setup_rows,
        [
            "candidate",
            "setup_status",
            "ndim",
            "npriors",
            "n_observables",
            "loaded_data_shape",
            "get_ll_status",
            "get_ll_value",
            "dimension_gate_pass",
            "observable_gate_pass",
            "fixed_parameter_gate_pass",
            "active_start_parameter_gate_pass",
            "active_start_parameter_status",
            "finite_prior_draw_gate_pass",
            "projected_dynare_mode_gate_pass",
            "candidate_preflight_gate_pass",
        ],
    )
    write_tsv(
        LOGPROB_TABLE_PATH,
        logprob_rows,
        ["candidate", "draw_type", "draw_index", "status", "log_prob", "finite", "error"],
    )
    write_tsv(
        MODE_PROJECTION_TABLE_PATH,
        projection_rows,
        ["candidate", "prior_index", "pydsge_prior_name", "dynare_mode_value", "projection_status"],
    )

    result["candidate_results"] = candidate_results
    result["summary_table_path"] = str(SUMMARY_TABLE_PATH)
    result["logprob_table_path"] = str(LOGPROB_TABLE_PATH)
    result["mode_projection_table_path"] = str(MODE_PROJECTION_TABLE_PATH)
    result["all_candidates_preflight_gate_pass"] = all(
        candidate_results[candidate].get("candidate_preflight_gate_pass", False)
        for candidate in ["D63", "D64"]
    )
    result["source_yaml_hash_final"] = sha256(SRC_YAML_PATH)
    result["source_data_hash_final"] = sha256(SRC_DATA_PATH)
    result["source_yaml_unchanged"] = result["source_yaml_hash_final"] == result["local_input_audit"]["source_yaml_hash_initial"]
    result["source_data_unchanged"] = result["source_data_hash_final"] == result["local_input_audit"]["source_data_hash_initial"]
    if result["all_candidates_preflight_gate_pass"]:
        result["verdict"] = "D68_PYDSGE_RESTRICTED_SETUP_LOGLIKE_PREFLIGHT_PASS_WITH_EQUIVALENCE_NONCERTIFICATE"
    elif any(candidate_results[c].get("setup_status") == "ERROR" for c in candidate_results):
        result["verdict"] = "D68_PYDSGE_RESTRICTED_SETUP_BLOCKED"
    elif not all(candidate_results[c].get("dimension_gate_pass", False) for c in candidate_results):
        result["verdict"] = "D68_YAML_RESTRICTION_SEMANTICS_BLOCKED"
    else:
        result["verdict"] = "D68_PYDSGE_RESTRICTED_LOGLIKE_BLOCKED_OR_MISMATCHED"
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
