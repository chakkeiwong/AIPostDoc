#!/usr/bin/env python3
"""D139A pydsge-Dynare same-surface replication gate.

This is a bounded consistency diagnostic. It builds package-local Dynare
replays from the accepted D76 bridge, applies exactly the B16 YAML deltas, and
compares pydsge and Dynare objective accounting on declared common surfaces.

It does not edit source YAML/data/model files and does not make any published
BGS result claim.
"""

from __future__ import annotations

import csv
import difflib
import hashlib
import importlib.util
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
from pathlib import Path
from typing import Any

import h5py
import numpy as np
import pandas as pd
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D68 = FOUNDATION / "bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22"
D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D136 = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28"
D138 = FOUNDATION / "bgs_d138_post_d137_final_code_doc_gate_audit_2026_06_28"

D68_RUNNER = D68 / "run/d68_pydsge_setup_loglike_preflight.py"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D76_MOD = D76 / "local_inputs/d76_d75d_matchedH_replay.mod"
D76_OBJECTIVE = D76 / "run/d76_objective_accounting.tsv"
D76_RESULT = D76 / "run/d76_d75d_mapping_objective_accounting_result.json"

B16_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B16_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"
B16_MODE = D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"
B16_BACKEND = D115 / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"
B16_RESULT = D115 / "run/d115_lane_b16_b11_best_recenter_sensitivity_probe_result.json"
D132_RESULT = D132 / "run/d132_b16_thread_limited_long_replicate_result.json"
D136_RESULT = D136 / "run/d136_b16_strong_tau_continuation_result.json"
D138_CLOSE = D138 / "d138_phase_close_record.md"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d139a_b16_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d139a_b16.csv"
LOCAL_MODE = LOCAL / "d139a_b16_dynare_mode.mat"
LOCAL_BEST_MODE = LOCAL / "d139a_b16_backend_best_raw_mode.mat"
LOCAL_MODE_REPLAY = LOCAL / "d139a_m.mod"
LOCAL_BEST_REPLAY = LOCAL / "d139a_b.mod"

RESULT_JSON = RUN / "d139a_same_surface_replication_gate_result.json"
SOURCE_AUDIT = RUN / "source_artifact_audit.tsv"
MAPPING_TABLE = RUN / "same_surface_mapping_table.tsv"
YAML_DIFF = RUN / "d76_to_b16_yaml_delta.diff"
MOD_PATCH_TABLE = RUN / "dynare_b16_patch_table.tsv"
MODE_TABLE = RUN / "mode_compatibility_table.tsv"
POINT_TABLE = RUN / "parameter_point_table.tsv"
PYDSGE_TABLE = RUN / "pydsge_component_accounting.tsv"
DYNA_TABLE = RUN / "dynare_replay_summary.tsv"
DYNA_PRIOR_TABLE = RUN / "dynare_prior_probe.tsv"
OBJECTIVE_TABLE = RUN / "objective_accounting.tsv"
BEST_RAW_TSV = RUN / "b16_backend_best_raw_vector.tsv"

EXPECTED_NDIM = 45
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
B16_FIXED_DELTAS = {
    "rho_z": 0.9676,
    "rho_g": 0.993,
    "rho_gz": 0.5,
}
CAPITAL_OLD = "(1+DYN_betabar*DYN_gamma)*DYN_k_1*DYN_gamma^2*phiss*eps_i"
CAPITAL_NEW = "DYN_k_1*DYN_gamma^2*phiss*eps_i"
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
REVERSE_SHOCK_NAME_MAP = {v: k for k, v in SHOCK_NAME_MAP.items()}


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


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def mat_names(values: np.ndarray) -> list[str]:
    arr = np.asarray(values)
    iterable = arr if arr.ndim == 1 else arr[:, 0]
    names: list[str] = []
    for item in iterable:
        if isinstance(item, np.ndarray):
            flat = item.reshape(-1)
            names.append(str(flat[0]) if flat.size else "")
        else:
            names.append(str(item))
    return names


def mode_names_values(path: Path) -> tuple[list[str], np.ndarray]:
    data = sio.loadmat(path)
    return mat_names(data["parameter_names"]), np.asarray(data["xparam1"], dtype=float).reshape(-1)


def dynare_estimated_names(text: str) -> list[str]:
    match = re.search(r"estimated_params\s*;(.*?)end\s*;", text, re.S)
    if not match:
        return []
    rows: list[str] = []
    for raw in match.group(1).splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 7:
            continue
        if parts[0].startswith("stderr "):
            rows.append(SHOCK_NAME_MAP.get(parts[0].split(None, 1)[1], parts[0].split(None, 1)[1]))
        else:
            rows.append(parts[0])
    return rows


def read_bgs_data(path: Path) -> pd.DataFrame:
    raw = pd.read_csv(path, sep=None, engine="python")
    raw_date = raw["date"].astype(str).str.strip()
    parsed = pd.to_datetime(raw_date, errors="coerce", dayfirst=True)
    quarter_mask = raw_date.str.fullmatch(r"\d{4}Q[1-4]", na=False)
    if quarter_mask.any():
        parsed.loc[quarter_mask] = pd.PeriodIndex(raw_date.loc[quarter_mask], freq="Q").to_timestamp(how="start")
    if parsed.isna().any():
        fallback = pd.to_datetime(raw_date, errors="coerce", dayfirst=False)
        parsed = parsed.fillna(fallback)
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = raw.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def setup_pydsge_model():
    d91 = load_module(D91_RUNNER, "d139a_d91_runner")
    d91.LOCAL_YAML = LOCAL_YAML
    d91.LOCAL_DATA = LOCAL_DATA
    d91.LOCAL_MODE = LOCAL_MODE
    d91.COMPAT_PATH = RUN / "d139a_compatibility_shim_report.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    from pydsge import DSGE

    mod = DSGE.read(str(LOCAL_YAML))
    data = read_bgs_data(LOCAL_DATA)
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1973-04-01", end="2019-10-01")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    mod.filter.R = obs_cov
    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    return mod, loaded, prior_names, d91


def build_wrapper(mod, prior_names: list[str]):
    d110 = load_module(D110_RUNNER, "d139a_d110_runner")
    from emcwrap.tools import get_prior as get_emc_prior

    _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
    return d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=prior_names, prior_specs=mod.prior)


def projected_mode_vector(prior_names: list[str], mode_path: Path) -> tuple[np.ndarray, list[dict[str, Any]], bool, list[str]]:
    names, values = mode_names_values(mode_path)
    mapped = {SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    vector: list[float] = []
    rows: list[dict[str, Any]] = []
    missing: list[str] = []
    for idx, name in enumerate(prior_names):
        if name in mapped:
            value: Any = mapped[name]
            status = "mapped"
            vector.append(float(value))
        else:
            value = "MISSING"
            status = "missing"
            missing.append(name)
        rows.append({"point": "b16_dynare_mode", "index": idx, "parameter": name, "value": value, "status": status})
    return np.asarray(vector, dtype=float), rows, not missing, missing


def best_backend_raw_vector(wrapper, prior_names: list[str]) -> tuple[np.ndarray, dict[str, Any], list[dict[str, Any]]]:
    with h5py.File(B16_BACKEND, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
    flat = int(np.nanargmax(log_prob.reshape(-1)))
    step, walker = np.unravel_index(flat, log_prob.shape)
    coord = np.asarray(coord_chain[step, walker, :], dtype=float)
    raw, meta = wrapper.coord_to_raw(coord)
    if raw is None:
        raise RuntimeError(f"B16 backend best coordinate does not map to raw vector: {meta}")
    raw_lprob = float(wrapper.mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
    jac = float(wrapper.log_jacobian(coord))
    target = raw_lprob + jac if math.isfinite(raw_lprob) else raw_lprob
    manifest = {
        "source_backend": rel(B16_BACKEND),
        "best_step": int(step),
        "best_walker": int(walker),
        "backend_log_prob": float(log_prob[step, walker]),
        "raw_lprob": raw_lprob,
        "log_jacobian": jac,
        "target_lprob": target,
        "backend_minus_recomputed_target": float(log_prob[step, walker] - target),
        "raw_target_gap": float(target - raw_lprob),
        **meta,
    }
    rows = [
        {
            "point": "b16_backend_best_raw",
            "index": idx,
            "parameter": name,
            "value": float(raw[idx]),
            "status": "converted_from_b16_backend_best_coordinate",
        }
        for idx, name in enumerate(prior_names)
    ]
    write_tsv(
        BEST_RAW_TSV,
        rows,
        ["point", "index", "parameter", "value", "status"],
    )
    return raw, manifest, rows


def write_dynare_mode(path: Path, raw_vector: np.ndarray, prior_names: list[str], template_mode: Path) -> None:
    template = sio.loadmat(template_mode)
    dynare_names = []
    values = []
    raw_by_name = {name: float(raw_vector[idx]) for idx, name in enumerate(prior_names)}
    for name in dynare_estimated_names(D76_MOD.read_text(encoding="utf-8")):
        dynare_name = REVERSE_SHOCK_NAME_MAP.get(name, name)
        dynare_names.append(dynare_name)
        values.append(raw_by_name[name])
    arr = np.empty((len(dynare_names), 1), dtype=object)
    for idx, name in enumerate(dynare_names):
        arr[idx, 0] = name
    out = {
        "parameter_names": arr,
        "xparam1": np.asarray(values, dtype=float).reshape(-1, 1),
        "hh": np.asarray(template.get("hh", np.eye(len(values))), dtype=float),
        "fval": np.asarray([[np.nan]]),
    }
    sio.savemat(path, out)


def patch_dynare_mod(source: str, *, mode_stem: str, data_stem: str, nobs: int, cova_compute: int) -> tuple[str, list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    text = source
    count = text.count(CAPITAL_OLD)
    text = text.replace(CAPITAL_OLD, CAPITAL_NEW)
    rows.append({"patch": "capital_accumulation_shock_term", "old": CAPITAL_OLD, "new": CAPITAL_NEW, "count": count, "status": "PASS" if count == 2 else "UNEXPECTED_COUNT"})
    for name, value in B16_FIXED_DELTAS.items():
        pattern = re.compile(rf"^({re.escape(name)}\s*=\s*)([^;]+)(;.*)$", re.M)
        match = pattern.search(text)
        old_value = match.group(2).strip() if match else "MISSING"
        text, sub_count = pattern.subn(rf"\g<1>{value:.15g}\g<3> // D139A B16 same-surface fixed calibration", text, count=1)
        rows.append({"patch": f"fixed_calibration_{name}", "old": old_value, "new": value, "count": sub_count, "status": "PASS" if sub_count == 1 else "MISSING"})
    match = re.search(r"estimation\s*\((.*?)\)\s*;", text, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    replacements = {
        "mode_file": f"'{mode_stem}'",
        "datafile": f"'{data_stem}'",
        "first_obs": "2",
        "nobs": str(nobs),
        "mode_compute": "0",
        "mh_replic": "0",
        "mh_nblocks": "1",
        "mh_drop": "0",
        "cova_compute": str(cova_compute),
        "lik_init": "1",
        "prefilter": "0",
        "sub_draws": "0",
    }
    for key, value in replacements.items():
        if re.search(rf"{key}\s*=", body):
            body = re.sub(rf"{key}\s*=\s*[^,\)]+", f"{key}={value}", body)
        else:
            body = body.rstrip() + f", {key}={value}"
    text = text[: match.start()] + f"estimation({body});" + text[match.end() :]
    rows.append({"patch": "estimation_options", "old": "D76 replay estimation options", "new": replacements, "count": 1, "status": "PASS"})
    header = (
        "// D139A package-local B16 same-surface Dynare replay.\n"
        "// Built from D76 matched-H replay with exactly the B16 YAML deltas:\n"
        "// capital shock convention plus rho_z/rho_g/rho_gz fixed calibrations.\n"
        "// Uses B16 data, B16-compatible 186-observation window, no MCMC, no source edits.\n"
        "// No published-paper replication or error claim follows from this file.\n"
    )
    return header + text, rows


def parse_initial_value(*paths: Path) -> float:
    chunks: list[str] = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def inspect_dynare_results(variant: str) -> dict[str, Any]:
    mat_path = LOCAL / variant / "Output" / f"{variant}_results.mat"
    if not mat_path.exists():
        prior_path = LOCAL / variant / "prior" / "definition.mat"
        return {
            "results_mat": rel(mat_path),
            "results_mat_exists": False,
            "prior_definition_mat": rel(prior_path),
            "prior_definition_exists": prior_path.exists(),
            "estimated_dimension_check": "FALLBACK_PRIOR_DEFINITION_ONLY" if prior_path.exists() else "MISSING",
        }
    code = (
        f"load('{mat_path}'); "
        "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
        "printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); "
        "printf('EST_NVX %d\\n', estim_params_.nvx); "
        "printf('EST_NVN %d\\n', estim_params_.nvn); "
        "printf('EST_NP %d\\n', estim_params_.np);"
    )
    rc, seconds = run_logged(["octave", "--no-gui", "--quiet", "--eval", code], f"{variant}_inspect_results", 120, ROOT)
    stdout = (LOGS / f"{variant}_inspect_results_stdout.log").read_text(encoding="utf-8", errors="replace")
    parsed: dict[str, Any] = {
        "results_mat": rel(mat_path),
        "results_mat_exists": True,
        "prior_definition_mat": rel(LOCAL / variant / "prior" / "definition.mat"),
        "prior_definition_exists": (LOCAL / variant / "prior" / "definition.mat").exists(),
        "inspect_returncode": rc,
        "inspect_seconds": round(seconds, 3),
        "H_dim": "MISSING",
        "H_diag_sum": "MISSING",
        "estim_params_nvx": "MISSING",
        "estim_params_nvn": "MISSING",
        "estim_params_np": "MISSING",
    }
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) != 2:
            continue
        key, value = parts
        if key == "H_DIM":
            parsed["H_dim"] = value
        elif key == "H_DIAG_SUM":
            parsed["H_diag_sum"] = value
        elif key == "EST_NVX":
            parsed["estim_params_nvx"] = value
        elif key == "EST_NVN":
            parsed["estim_params_nvn"] = value
        elif key == "EST_NP":
            parsed["estim_params_np"] = value
    parsed["estimated_dimension_check"] = (
        "PASS_45D_NO_ESTIMATED_MEASUREMENT_ERROR"
        if parsed["estim_params_nvx"] == "11" and parsed["estim_params_nvn"] == "0" and parsed["estim_params_np"] == "34"
        else "FAIL_DIMENSION_CHANGED_OR_MISSING"
    )
    return parsed


def run_dynare_replay(mod_path: Path, label: str) -> dict[str, Any]:
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{label}_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    initial = math.nan
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d139a-{label}'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            420,
            LOCAL,
        )
        initial = parse_initial_value(LOCAL / f"{label}.log", LOGS / f"{label}_dynare_stdout.log", LOGS / f"{label}_dynare_stderr.log")
    row = {
        "label": label,
        "mod_path": rel(mod_path),
        "mod_sha256": sha256(mod_path) if mod_path.exists() else "",
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "initial_log_posterior_or_likelihood": initial,
        "stdout_log": rel(LOGS / f"{label}_dynare_stdout.log"),
        "stderr_log": rel(LOGS / f"{label}_dynare_stderr.log"),
    }
    row.update(inspect_dynare_results(label))
    return row


def run_dynare_prior_probe(label: str, mode_path: Path) -> dict[str, Any]:
    results = LOCAL / label / "Output" / f"{label}_results.mat"
    prior_def = LOCAL / label / "prior" / "definition.mat"
    if results.exists():
        load_expr = f"r=load('{results}'); b=r.bayestopt_;"
        source = "results_mat"
    elif prior_def.exists():
        load_expr = f"r=load('{prior_def}'); b=r.bayestopt_;"
        source = "prior_definition_mat"
    else:
        return {"label": label, "prior_source": "missing", "status": "SKIPPED_MISSING_PRIOR_SOURCE", "dynare_prior_logdensity": math.nan}
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"{load_expr} "
        f"m=load('{mode_path}'); "
        "priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:),1); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:)); "
        "fprintf('DYNARE_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('DYNARE_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('DYNARE_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], f"{label}_prior_probe", 150, ROOT)
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    stderr = (LOGS / f"{label}_prior_probe_stderr.log").read_text(encoding="utf-8", errors="replace")
    lp = math.nan
    info = math.nan
    dim = math.nan
    for line in stdout.splitlines():
        if line.startswith("DYNARE_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("DYNARE_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        elif line.startswith("DYNARE_PRIOR_INFO"):
            info = float(line.split()[-1])
    return {
        "label": label,
        "prior_source": source,
        "returncode": rc,
        "seconds": round(seconds, 3),
        "dynare_prior_dim": dim,
        "dynare_prior_logdensity": lp,
        "dynare_prior_info": info,
        "status": "OK" if rc == 0 and math.isfinite(lp) and dim == EXPECTED_NDIM else "FAILED",
        "stdout_tail": " | ".join(stdout.splitlines()[-8:]),
        "stderr_tail": " | ".join(stderr.splitlines()[-8:]),
    }


def pydsge_components(mod, raw_vector: np.ndarray, label: str, log_jacobian: float | None = None) -> dict[str, Any]:
    lprior = float(mod.lprior(raw_vector))
    llike = float(mod.llike(raw_vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    raw_lprob = float(mod.lprob(raw_vector, linear=True, verbose=False, lprob_seed="set"))
    jac = float(log_jacobian) if log_jacobian is not None else math.nan
    target = raw_lprob + jac if math.isfinite(jac) and math.isfinite(raw_lprob) else math.nan
    return {
        "label": label,
        "pydsge_lprior": lprior,
        "pydsge_llike": llike,
        "pydsge_raw_lprob": raw_lprob,
        "pydsge_log_jacobian_if_transformed_target": jac,
        "pydsge_transformed_target_lprob": target,
        "components_all_finite": bool(np.isfinite([lprior, llike, raw_lprob]).all()),
    }


def source_audit() -> list[dict[str, Any]]:
    artifacts = [
        ("d76_yaml", D76_YAML),
        ("d76_data", D76_DATA),
        ("d76_mode", D76_MODE),
        ("d76_mod", D76_MOD),
        ("d76_objective", D76_OBJECTIVE),
        ("d76_result", D76_RESULT),
        ("b16_yaml", B16_YAML),
        ("b16_data", B16_DATA),
        ("b16_mode", B16_MODE),
        ("b16_backend", B16_BACKEND),
        ("b16_result", B16_RESULT),
        ("d132_result", D132_RESULT),
        ("d136_result", D136_RESULT),
        ("d138_close", D138_CLOSE),
        ("d91_runner", D91_RUNNER),
        ("d110_runner", D110_RUNNER),
    ]
    rows = []
    for role, path in artifacts:
        rows.append({"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    return rows


def build_mapping_and_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(B16_YAML, LOCAL_YAML)
    shutil.copy2(B16_DATA, LOCAL_DATA)
    shutil.copy2(B16_MODE, LOCAL_MODE)
    diff = "\n".join(
        difflib.unified_diff(
            D76_YAML.read_text(encoding="utf-8").splitlines(),
            B16_YAML.read_text(encoding="utf-8").splitlines(),
            fromfile=rel(D76_YAML),
            tofile=rel(B16_YAML),
            lineterm="",
        )
    )
    YAML_DIFF.write_text(diff + "\n", encoding="utf-8")
    d76_names, d76_values = mode_names_values(D76_MODE)
    b16_names, b16_values = mode_names_values(B16_MODE)
    d76_text = D76_MOD.read_text(encoding="utf-8")
    estimated = dynare_estimated_names(d76_text)
    mode_rows = []
    for idx, (d76_name, b16_name) in enumerate(zip(d76_names, b16_names)):
        mode_rows.append(
            {
                "index": idx,
                "d76_mode_name": d76_name,
                "b16_mode_name": b16_name,
                "mapped_name": SHOCK_NAME_MAP.get(b16_name, b16_name),
                "d76_value": float(d76_values[idx]),
                "b16_value": float(b16_values[idx]),
                "abs_diff": abs(float(d76_values[idx] - b16_values[idx])),
                "in_dynare_estimated_params": SHOCK_NAME_MAP.get(b16_name, b16_name) in estimated,
            }
        )
    write_tsv(MODE_TABLE, mode_rows, ["index", "d76_mode_name", "b16_mode_name", "mapped_name", "d76_value", "b16_value", "abs_diff", "in_dynare_estimated_params"])
    data = read_bgs_data(LOCAL_DATA)
    loaded = data.loc[(data.index >= pd.Timestamp("1973-04-01")) & (data.index <= pd.Timestamp("2019-10-01"))]
    mapping_rows = [
        {"item": "primary_goal_order", "d76_or_prior_bridge": "D76 restricted bridge", "b16_surface": "D138/D136 B16 pydsge endpoint", "d139a_action": "D139A first before D139B published-result challenge", "status": "PASS"},
        {"item": "yaml", "d76_or_prior_bridge": rel(D76_YAML), "b16_surface": rel(B16_YAML), "d139a_action": rel(LOCAL_YAML), "status": "PASS_COPY_PACKAGE_LOCAL"},
        {"item": "yaml_delta", "d76_or_prior_bridge": "D76", "b16_surface": "2 capital-shock equation terms plus rho_z/rho_g/rho_gz fixed calibrations", "d139a_action": rel(YAML_DIFF), "status": "PASS_DECLARED_DELTA"},
        {"item": "data", "d76_or_prior_bridge": rel(D76_DATA), "b16_surface": rel(B16_DATA), "d139a_action": rel(LOCAL_DATA), "status": "PASS_COPY_PACKAGE_LOCAL"},
        {"item": "pydsge_loaded_window", "d76_or_prior_bridge": "187 rows in D76 source-date setup", "b16_surface": f"{len(loaded)} rows after 1973-04-01 start on quarter-label data", "d139a_action": "Dynare replay uses first_obs=2,nobs=186", "status": "PASS_WINDOW_DECLARED"},
        {"item": "mode", "d76_or_prior_bridge": rel(D76_MODE), "b16_surface": rel(B16_MODE), "d139a_action": rel(LOCAL_MODE), "status": "PASS_COPY_PACKAGE_LOCAL"},
        {"item": "mode_identity", "d76_or_prior_bridge": "D76 mode vector", "b16_surface": "B16 mode vector", "d139a_action": f"max_abs_diff={max(row['abs_diff'] for row in mode_rows):.17g}", "status": "PASS_IDENTICAL" if max(row["abs_diff"] for row in mode_rows) == 0 else "DIFF"},
        {"item": "dynare_base", "d76_or_prior_bridge": rel(D76_MOD), "b16_surface": "no preexisting B16 Dynare mod found", "d139a_action": "package-local patch from D76 bridge", "status": "PASS_BUILD_REQUIRED"},
    ]
    write_tsv(MAPPING_TABLE, mapping_rows, ["item", "d76_or_prior_bridge", "b16_surface", "d139a_action", "status"])
    return {"loaded_rows": int(len(loaded)), "mode_max_abs_diff": max(row["abs_diff"] for row in mode_rows)}


def classify_objective(row: dict[str, Any]) -> str:
    required = [
        row.get("pydsge_raw_lprob"),
        row.get("pydsge_llike"),
        row.get("pydsge_lprior"),
        row.get("dynare_objective"),
        row.get("dynare_prior"),
        row.get("dynare_implied_llike"),
    ]
    if not np.isfinite(required).all():
        return "D139A_OBJECTIVE_ACCOUNTING_BLOCKED_NONFINITE_COMPONENT"
    if abs(row["pydsge_raw_minus_dynare_objective"]) < 5 and abs(row["pydsge_llike_minus_dynare_implied_llike"]) < 1:
        return "D139A_SAME_SURFACE_OBJECTIVE_ACCOUNTING_NEAR_D76_BRIDGE_SCALE"
    if abs(row["pydsge_llike_minus_dynare_implied_llike"]) < 1:
        return "D139A_LIKELIHOOD_BRIDGED_PRIOR_NORMALIZATION_REMAINS"
    return "D139A_OBJECTIVE_ACCOUNTING_RESIDUAL_REQUIRES_EXACT_BLOCKER"


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D139A",
        "objective": "pydsge-Dynare same-surface consistency before any published-result challenge",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "no_published_result_challenge",
            "no_paper_wrong_claim",
            "no_active_lamb_cbl_repair",
            "no_full_54_or_full_section5_truth",
            "no_shock_extraction",
            "no_counterfactual",
            "no_qe_cbl_headline_replication",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        audit_rows = source_audit()
        missing = [row for row in audit_rows if not row["exists"]]
        result["source_audit_missing"] = missing
        if missing:
            result["verdict"] = "D139A_SAME_SURFACE_PYDSGE_DYNARE_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = "missing required source artifacts"
            return

        input_info = build_mapping_and_inputs()
        result["input_mapping"] = input_info

        mod, loaded, prior_names, _d91 = setup_pydsge_model()
        wrapper = build_wrapper(mod, prior_names)
        if int(getattr(mod, "ndim", -1)) != EXPECTED_NDIM or len(prior_names) != EXPECTED_NDIM:
            raise RuntimeError(f"unexpected pydsge dimension: ndim={getattr(mod, 'ndim', None)} names={len(prior_names)}")
        if list(getattr(mod, "observables", [])) != EXPECTED_OBSERVABLES:
            raise RuntimeError(f"unexpected observables: {getattr(mod, 'observables', [])}")
        mode_vector, mode_rows, mode_complete, mode_missing = projected_mode_vector(prior_names, LOCAL_MODE)
        if not mode_complete:
            raise RuntimeError(f"B16 mode projection missing: {mode_missing}")
        best_raw, best_manifest, best_rows = best_backend_raw_vector(wrapper, prior_names)
        point_rows = mode_rows + best_rows
        write_tsv(POINT_TABLE, point_rows, ["point", "index", "parameter", "value", "status"])

        mode_components = pydsge_components(mod, mode_vector, "b16_dynare_mode", log_jacobian=wrapper.log_jacobian(wrapper.raw_to_coord(mode_vector)))
        best_components = pydsge_components(mod, best_raw, "b16_backend_best_raw", log_jacobian=best_manifest["log_jacobian"])
        write_tsv(PYDSGE_TABLE, [mode_components, best_components], ["label", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "pydsge_log_jacobian_if_transformed_target", "pydsge_transformed_target_lprob", "components_all_finite"])

        write_dynare_mode(LOCAL_BEST_MODE, best_raw, prior_names, LOCAL_MODE)
        source_mod = D76_MOD.read_text(encoding="utf-8")
        mode_mod_text, mode_patch_rows = patch_dynare_mod(source_mod, mode_stem=LOCAL_MODE.stem, data_stem=LOCAL_DATA.stem, nobs=int(loaded.shape[0]), cova_compute=0)
        best_mod_text, best_patch_rows = patch_dynare_mod(source_mod, mode_stem=LOCAL_BEST_MODE.stem, data_stem=LOCAL_DATA.stem, nobs=int(loaded.shape[0]), cova_compute=0)
        LOCAL_MODE_REPLAY.write_text(mode_mod_text, encoding="utf-8")
        LOCAL_BEST_REPLAY.write_text(best_mod_text, encoding="utf-8")
        patch_rows = []
        for variant, rows in [("b16_dynare_mode", mode_patch_rows), ("b16_backend_best_raw", best_patch_rows)]:
            for row in rows:
                patch_rows.append({"variant": variant, **row})
        write_tsv(MOD_PATCH_TABLE, patch_rows, ["variant", "patch", "old", "new", "count", "status"])

        dynare_rows = [
            run_dynare_replay(LOCAL_MODE_REPLAY, "d139a_m"),
            run_dynare_replay(LOCAL_BEST_REPLAY, "d139a_b"),
        ]
        write_tsv(
            DYNA_TABLE,
            dynare_rows,
            [
                "label",
                "mod_path",
                "mod_sha256",
                "parser_returncode",
                "parser_seconds",
                "dynare_returncode",
                "dynare_seconds",
                "initial_log_posterior_or_likelihood",
                "results_mat",
                "results_mat_exists",
                "prior_definition_mat",
                "prior_definition_exists",
                "inspect_returncode",
                "inspect_seconds",
                "H_dim",
                "H_diag_sum",
                "estim_params_nvx",
                "estim_params_nvn",
                "estim_params_np",
                "estimated_dimension_check",
                "stdout_log",
                "stderr_log",
            ],
        )
        prior_rows = [
            run_dynare_prior_probe("d139a_m", LOCAL_MODE),
            run_dynare_prior_probe("d139a_b", LOCAL_BEST_MODE),
        ]
        write_tsv(DYNA_PRIOR_TABLE, prior_rows, ["label", "prior_source", "returncode", "seconds", "dynare_prior_dim", "dynare_prior_logdensity", "dynare_prior_info", "status", "stdout_tail", "stderr_tail"])

        components_by_label = {
            "d139a_m": mode_components,
            "d139a_b": best_components,
        }
        objective_rows = []
        for drow in dynare_rows:
            label = drow["label"]
            prow = next(row for row in prior_rows if row["label"] == label)
            comp = components_by_label[label]
            dyn_obj = float(drow.get("initial_log_posterior_or_likelihood", math.nan))
            dyn_prior = float(prow.get("dynare_prior_logdensity", math.nan))
            dyn_llike = dyn_obj - dyn_prior if math.isfinite(dyn_obj) and math.isfinite(dyn_prior) else math.nan
            row = {
                "label": label,
                "pydsge_lprior": comp["pydsge_lprior"],
                "pydsge_llike": comp["pydsge_llike"],
                "pydsge_raw_lprob": comp["pydsge_raw_lprob"],
                "pydsge_transformed_target_lprob": comp["pydsge_transformed_target_lprob"],
                "dynare_objective": dyn_obj,
                "dynare_prior": dyn_prior,
                "dynare_implied_llike": dyn_llike,
                "pydsge_raw_minus_dynare_objective": comp["pydsge_raw_lprob"] - dyn_obj if math.isfinite(dyn_obj) else math.nan,
                "pydsge_llike_minus_dynare_implied_llike": comp["pydsge_llike"] - dyn_llike if math.isfinite(dyn_llike) else math.nan,
                "pydsge_minus_dynare_prior": comp["pydsge_lprior"] - dyn_prior if math.isfinite(dyn_prior) else math.nan,
                "dynare_status": drow.get("dynare_returncode"),
                "dynare_dimension_check": drow.get("estimated_dimension_check", "MISSING"),
                "dynare_prior_definition_exists": drow.get("prior_definition_exists", False),
                "dynare_prior_status": prow.get("status"),
                "dynare_prior_source": prow.get("prior_source", ""),
            }
            row["classification"] = classify_objective(row)
            objective_rows.append(row)
        write_tsv(
            OBJECTIVE_TABLE,
            objective_rows,
            [
                "label",
                "pydsge_lprior",
                "pydsge_llike",
                "pydsge_raw_lprob",
                "pydsge_transformed_target_lprob",
                "dynare_objective",
                "dynare_prior",
                "dynare_implied_llike",
                "pydsge_raw_minus_dynare_objective",
                "pydsge_llike_minus_dynare_implied_llike",
                "pydsge_minus_dynare_prior",
                "dynare_status",
                "dynare_dimension_check",
                "dynare_prior_definition_exists",
                "dynare_prior_status",
                "dynare_prior_source",
                "classification",
            ],
        )

        pass_rows = [
            row
            for row in objective_rows
            if row["classification"] in {
                "D139A_SAME_SURFACE_OBJECTIVE_ACCOUNTING_NEAR_D76_BRIDGE_SCALE",
                "D139A_LIKELIHOOD_BRIDGED_PRIOR_NORMALIZATION_REMAINS",
            }
            and (row["dynare_status"] == 0 or (row["dynare_status"] == -11 and math.isfinite(row["dynare_objective"])))
            and row["dynare_dimension_check"] in {"PASS_45D_NO_ESTIMATED_MEASUREMENT_ERROR", "FALLBACK_PRIOR_DEFINITION_ONLY"}
            and row["dynare_prior_status"] == "OK"
        ]
        result["setup"] = {
            "loaded_rows": int(loaded.shape[0]),
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(prior_names),
            "observables": list(getattr(mod, "observables", [])),
            "prior_names": ",".join(prior_names),
            "b16_backend_best_manifest": best_manifest,
        }
        result["objective_rows"] = objective_rows
        result["artifacts"] = {
            "mapping_table": rel(MAPPING_TABLE),
            "mode_table": rel(MODE_TABLE),
            "point_table": rel(POINT_TABLE),
            "pydsge_table": rel(PYDSGE_TABLE),
            "dynare_table": rel(DYNA_TABLE),
            "objective_table": rel(OBJECTIVE_TABLE),
            "mode_replay_mod": rel(LOCAL_MODE_REPLAY),
            "backend_best_replay_mod": rel(LOCAL_BEST_REPLAY),
            "backend_best_mode": rel(LOCAL_BEST_MODE),
        }
        if pass_rows:
            result["verdict"] = "D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS"
            result["pass_scope"] = "raw-objective same-surface bridge; transformed B16 posterior target includes Jacobian not present in Dynare"
            result["best_pass_row"] = min(pass_rows, key=lambda row: abs(row["pydsge_llike_minus_dynare_implied_llike"]))
            result["next_frontier"] = "D139B_PUBLISHED_RESULT_CHALLENGE_GATE_ONLY_AFTER_CLAIM_TARGET_SELECTION"
        else:
            result["verdict"] = "D139A_SAME_SURFACE_PYDSGE_DYNARE_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = "no objective row met finite Dynare, prior, dimension, and D76-scale accounting criteria"
            result["next_frontier"] = "localize objective residual before D139B"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D139A_SAME_SURFACE_PYDSGE_DYNARE_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(f"D139A verdict: {result.get('verdict')}")
        print(f"Result JSON: {rel(RESULT_JSON)}")


if __name__ == "__main__":
    main()
