#!/usr/bin/env python3
"""D102 QE root source-transform runtime diagnostic."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import shutil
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
LOGS = RUN / "logs"
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D90 = FOUNDATION / "bgs_d90_d75d_restricted_posterior_protocol_2026_06_25"
D94 = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26"
D99 = FOUNDATION / "bgs_d99_loan_quality_10x_scale_sensitivity_and_rholk_siglk_geometry_preflight_2026_06_26"
D100 = FOUNDATION / "bgs_d100_qe_bond_root_measurement_audit_2026_06_26"
D101 = FOUNDATION / "bgs_d101_qe_root_source_transform_parameterization_preflight_2026_06_26"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D90_RUNNER = D90 / "run/d90_d75d_restricted_posterior_protocol.py"
D91_RUNNER = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D90_MOD = D90 / "local_inputs/d900320_b1grid1_d75d_j0p1.mod"
D92_RUNNER = FOUNDATION / "bgs_d92_reconstructed_prior_transform_author_dime_diagnostic_2026_06_26/run/d92_reconstructed_prior_transform_author_dime_diagnostic.py"
D93_RUNNER = FOUNDATION / "bgs_d93_mode_centered_transformed_dime_diagnostic_2026_06_26/run/d93_mode_centered_transformed_dime_diagnostic.py"
D94_WATCHED = D94 / "run/d94_watched_parameter_summary.tsv"
D94_DATA = D94 / "local_inputs/BGS_est_data_d94_copy.csv"
D99_SUMMARY = D99 / "run/d99_variant_smoke_summary.tsv"
D100_RESULT = D100 / "run/d100_qe_bond_root_measurement_audit_result.json"
D101_RESULT = D101 / "run/d101_qe_root_source_transform_parameterization_preflight_result.json"

RESULT_JSON = RUN / "d102_qe_root_source_transform_runtime_diagnostic_result.json"
SOURCE_AUDIT = RUN / "d102_source_artifact_audit.tsv"
SUMMARY_TSV = RUN / "d102_variant_summary.tsv"
WATCHED_TSV = RUN / "d102_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d102_smoke_rhat.tsv"
STARTS_TSV = RUN / "d102_start_diagnostics.tsv"
TRANSFORM_TSV = RUN / "d102_coordinate_transform_summary.tsv"
NODE_CARD = NODE_CARDS / "d102_node_001_qe_root_source_transform_runtime_diagnostic.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
TARGET_STEPS = 128
RADIUS = 0.06
SEED = 10200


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("d76_yaml", D76_YAML),
        ("d76_data", D76_DATA),
        ("d76_mode", D76_MODE),
        ("d90_runner", D90_RUNNER),
        ("d90_mod", D90_MOD),
        ("d94_watched", D94_WATCHED),
        ("d94_data", D94_DATA),
        ("d99_summary", D99_SUMMARY),
        ("d100_result", D100_RESULT),
        ("d101_result", D101_RESULT),
    ]
    rows = [{"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""} for role, path in artifacts]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def watched(name: str) -> dict[str, float]:
    for row in read_tsv(D94_WATCHED):
        if row.get("parameter") == name:
            return {
                "raw_mean": float(row["raw_mean"]),
                "raw_sd": float(row["raw_sd"]),
                "raw_min": float(row["raw_min"]),
                "raw_max": float(row["raw_max"]),
                "smoke_split_rhat": float(row["smoke_split_rhat"]),
            }
    return {}


def parse_yaml_scalar(name: str) -> float | None:
    import re

    pattern = re.compile(rf"^\s*{re.escape(name)}\s*:\s*([-+0-9.eE]+)")
    for line in D76_YAML.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.search(line)
        if match:
            return float(match.group(1))
    return None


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


def coordinate_transform(root1: float, root2: float, mode: str) -> tuple[float, float, float]:
    if mode == "source_transform":
        rho1 = root1 + root2
        rho2 = -root1 * root2
        jac = abs(root1 - root2)
    elif mode == "sorted_root":
        high = max(root1, root2)
        low = min(root1, root2)
        rho1 = high + low
        rho2 = -high * low
        jac = abs(high - low)
    else:
        rho1 = root1
        rho2 = root2
        jac = 1.0
    return rho1, rho2, jac


def transform_log_jacobian(root1: float, root2: float, mode: str) -> float:
    _, _, jac = coordinate_transform(root1, root2, mode)
    return math.log(max(jac, 1e-12))


def setup_model(d91_runner):
    d91_runner.install_numba_cache_shim()
    d91_runner.install_compat_shims()
    d91_runner.install_pydsge_symbol_shim()
    from pydsge import DSGE
    mod = DSGE.read(str(D76_YAML))
    data = d91_runner.read_bgs_data()
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1973-04-01", end="2019-10-01")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded


def prior_names(mod) -> list[str]:
    return list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())


def mode_projection(d91_runner, mod, names: list[str]) -> np.ndarray:
    import scipy.io as sio

    data = sio.loadmat(D76_MODE)
    dynare_names = d91_runner.mat_names(data["parameter_names"])
    values = np.asarray(data["xparam1"]).reshape(-1)
    mapped = {d91_runner.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(dynare_names, values)}
    vector = []
    for name in names:
        if name not in mapped:
            raise RuntimeError(f"mode projection missing {name}")
        vector.append(mapped[name])
    return np.asarray(vector, dtype=float)


def make_primitive_transformer(prior_names: list[str], mode: str):
    rho1_idx = prior_names.index("rootb1")
    rho2_idx = prior_names.index("rootb2")

    def to_raw(values: np.ndarray) -> np.ndarray:
        values = np.asarray(values, dtype=float)
        out = values.copy()
        if mode == "source_transform":
            root1 = values[rho1_idx]
            root2 = values[rho2_idx]
        elif mode == "sorted_root":
            root1 = max(values[rho1_idx], values[rho2_idx])
            root2 = min(values[rho1_idx], values[rho2_idx])
        else:
            root1 = values[rho1_idx]
            root2 = values[rho2_idx]
        out[rho1_idx] = root1
        out[rho2_idx] = root2
        return out

    def to_z(values: np.ndarray) -> np.ndarray:
        values = np.asarray(values, dtype=float)
        out = values.copy()
        root1 = values[rho1_idx]
        root2 = values[rho2_idx]
        rho1, rho2, _ = coordinate_transform(root1, root2, mode)
        out[rho1_idx] = rho1
        out[rho2_idx] = rho2
        return out

    return to_raw, to_z


def mode_centered_starts(mod, bptrans, base_raw: np.ndarray, target_n: int, radius: float, seed: int, mode: str) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = np.random.default_rng(seed)
    starts: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    attempts = 0
    raw0 = np.asarray(base_raw, dtype=float)
    while len(starts) < target_n and attempts < target_n * 40:
        draw = raw0 + rng.normal(loc=0.0, scale=radius, size=len(raw0))
        attempts += 1
        raw = bptrans(draw, True)
        root1 = raw[prior_index_cache["rootb1"]]
        root2 = raw[prior_index_cache["rootb2"]]
        rho1, rho2, jac = coordinate_transform(root1, root2, mode)
        finite = bool(np.isfinite(root1) and np.isfinite(root2) and np.isfinite(rho1) and np.isfinite(rho2) and np.isfinite(jac) and jac > 0)
        rows.append({
            "attempt_index": attempts,
            "accepted_start_index": len(starts) if finite else "",
            "finite": finite,
            "rootb1": root1,
            "rootb2": root2,
            "rho_qe_b1": rho1,
            "rho_qe_b2": rho2,
            "jacobian": jac,
            "log_abs_jacobian": math.log(max(jac, 1e-12)),
            "raw_min": float(np.nanmin(raw)),
            "raw_max": float(np.nanmax(raw)),
            "z_min": float(np.nanmin(draw)),
            "z_max": float(np.nanmax(draw)),
        })
        if finite:
            starts.append(draw)
    return np.asarray(starts, dtype=float), rows


def transformed_target(mod, bptrans, prior_names: list[str], mode: str, z: np.ndarray) -> float:
    try:
        raw = bptrans(np.asarray(z, dtype=float), True)
        root1 = raw[prior_index_cache["rootb1"]]
        root2 = raw[prior_index_cache["rootb2"]]
        rho1, rho2, jac = coordinate_transform(root1, root2, mode)
        if not (np.isfinite(root1) and np.isfinite(root2) and np.isfinite(rho1) and np.isfinite(rho2) and jac > 0):
            return -np.inf
        raw[prior_index_cache["rootb1"]] = root1
        raw[prior_index_cache["rootb2"]] = root2
        val = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        if math.isfinite(val):
            val += math.log(max(jac, 1e-12))
        return val
    except Exception:
        return -np.inf


def summarize_hdf(path: Path, bptrans, prior_names: list[str], mode: str, variant: str) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    raw_chain = bptrans(chain, True)
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    flat_z = chain.reshape(-1, chain.shape[-1])
    root1_idx = prior_index_cache["rootb1"]
    root2_idx = prior_index_cache["rootb2"]
    rho1_rows = []
    root_rows = []
    for idx, name in enumerate(prior_names):
        series = raw_chain[:, :, idx]
        root_rows.append({"variant": variant, "parameter": name, "smoke_split_rhat": split_rhat(series)})
    rho_series1 = np.array([[coordinate_transform(raw_chain[c, w, root1_idx], raw_chain[c, w, root2_idx], mode)[0] for w in range(chain.shape[1])] for c in range(chain.shape[0])])
    rho_series2 = np.array([[coordinate_transform(raw_chain[c, w, root1_idx], raw_chain[c, w, root2_idx], mode)[1] for w in range(chain.shape[1])] for c in range(chain.shape[0])])
    rho1_rhat = split_rhat(rho_series1)
    rho2_rhat = split_rhat(rho_series2)
    source_root_rhat = max(rho1_rhat, rho2_rhat)
    summary = {
        "variant": variant,
        "mode": mode,
        "backend_path": rel(path),
        "backend_exists": path.exists(),
        "backend_size_bytes": path.stat().st_size if path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "mean_abs_delta_z_per_step": float(np.nanmean(np.abs(np.diff(chain, axis=0)))) if chain.shape[0] > 1 else math.nan,
        "raw_min": float(np.nanmin(flat_raw)),
        "raw_max": float(np.nanmax(flat_raw)),
        "z_min": float(np.nanmin(flat_z)),
        "z_max": float(np.nanmax(flat_z)),
        "rho_qe_b1_smoke_rhat": rho1_rhat,
        "rho_qe_b2_smoke_rhat": rho2_rhat,
        "source_root_smoke_rhat_max": source_root_rhat,
        "smoke_rhat_above_1p1_count": int(sum(1 for row in root_rows if math.isfinite(row["smoke_split_rhat"]) and row["smoke_split_rhat"] > 1.1)),
    }
    watched_rows = []
    for name in ["rootb1", "rootb2", "rho_lk", "sig_lk", "LEV", "pac", "theta", "phi_y", "rho_p"]:
        if name not in prior_names:
            continue
        idx = prior_names.index(name)
        series = raw_chain[:, :, idx]
        watched_rows.append({
            "variant": variant,
            "parameter": name,
            "raw_mean": float(np.nanmean(series)),
            "raw_sd": float(np.nanstd(series)),
            "raw_min": float(np.nanmin(series)),
            "raw_max": float(np.nanmax(series)),
            "smoke_split_rhat": split_rhat(series),
        })
    return summary, watched_rows, root_rows


def main() -> None:
    started = time.time()
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D102",
        "objective": "QE root source-transform runtime diagnostic",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_source_yaml_or_model_edit",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_final_code_doc_gate_pass",
        ],
    }
    audit = source_artifact_audit()
    result["source_artifact_audit"] = audit
    if audit["missing"]:
        result["verdict"] = "D102_QE_ROOT_SOURCE_TRANSFORM_RUNTIME_DIAGNOSTIC_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = f"missing inputs: {audit['missing']}"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    d91 = load_module(D91_RUNNER, "d102_d91_runner")
    d92 = load_module(D92_RUNNER, "d102_d92_runner")
    d93 = load_module(D93_RUNNER, "d102_d93_runner")
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    write_tsv(TRANSFORM_TSV, [{"status": "using_source_transform", "mode": "source_transform", "entry": "D101"}], ["status", "mode", "entry"])

    from pydsge import DSGE
    import emcwrap as ew
    from emcwrap.tools import get_prior as get_emc_prior

    mod, loaded = setup_model(d91)
    names = prior_names(mod)
    global prior_index_cache
    prior_index_cache = {name: idx for idx, name in enumerate(names)}
    raw_mode = mode_projection(d91, mod, names)
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)

    mode_file = D101_RESULT
    d101 = read_json(mode_file)
    d101_source = d101.get("source_transform", {})
    d101_sorted = d101.get("sorted_transform", {})
    mode = "source_transform"
    if d101.get("verdict") == "D101_SORTED_ROOT_BACKUP_NOMINATED_FOR_LONGER_PROTOCOL":
        mode = "sorted_root"

    z_mode = bptrans(raw_mode, False)
    roundtrip = bptrans(z_mode, True)
    roundtrip_max_abs = float(np.nanmax(np.abs(roundtrip - raw_mode)))
    source_root1 = raw_mode[prior_index_cache["rootb1"]]
    source_root2 = raw_mode[prior_index_cache["rootb2"]]
    rho1, rho2, jac = coordinate_transform(source_root1, source_root2, mode)
    result["coordinate_transform"] = {
        "mode": mode,
        "rootb1": source_root1,
        "rootb2": source_root2,
        "rho_qe_b1": rho1,
        "rho_qe_b2": rho2,
        "jacobian": jac,
        "log_abs_jacobian": math.log(max(jac, 1e-12)),
        "roundtrip_max_abs": roundtrip_max_abs,
        "source_transform_improvement_from_D101": d101.get("source_rhat_improvement"),
        "sorted_transform_improvement_from_D101": d101.get("sorted_rhat_improvement"),
    }

    # Start at the projected mode with a small coordinate perturbation.
    rng = np.random.default_rng(SEED)
    start_rows: list[dict[str, Any]] = []
    starts: list[np.ndarray] = []
    attempts = 0
    while len(starts) < N_WALKERS and attempts < N_WALKERS * 40:
        draw = z_mode + rng.normal(loc=0.0, scale=RADIUS, size=len(z_mode))
        attempts += 1
        raw = bptrans(draw, True)
        root1 = raw[prior_index_cache["rootb1"]]
        root2 = raw[prior_index_cache["rootb2"]]
        rho1_draw, rho2_draw, jac_draw = coordinate_transform(root1, root2, mode)
        finite = bool(np.isfinite(raw).all() and np.isfinite(rho1_draw) and np.isfinite(rho2_draw) and jac_draw > 0)
        start_rows.append({
            "attempt_index": attempts,
            "finite": finite,
            "rootb1": root1,
            "rootb2": root2,
            "rho_qe_b1": rho1_draw,
            "rho_qe_b2": rho2_draw,
            "jacobian": jac_draw,
            "raw_min": float(np.nanmin(raw)),
            "raw_max": float(np.nanmax(raw)),
            "z_min": float(np.nanmin(draw)),
            "z_max": float(np.nanmax(draw)),
        })
        if finite:
            starts.append(draw)
    write_tsv(STARTS_TSV, start_rows, ["attempt_index", "finite", "rootb1", "rootb2", "rho_qe_b1", "rho_qe_b2", "jacobian", "raw_min", "raw_max", "z_min", "z_max"])
    if len(starts) != N_WALKERS:
        result["verdict"] = "D102_QE_ROOT_SOURCE_TRANSFORM_RUNTIME_DIAGNOSTIC_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = f"constructed only {len(starts)} finite starts out of {N_WALKERS}"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    def target(z):
        try:
            raw = bptrans(np.asarray(z, dtype=float), True)
            root1 = raw[prior_index_cache["rootb1"]]
            root2 = raw[prior_index_cache["rootb2"]]
            rho1_t, rho2_t, jac_t = coordinate_transform(root1, root2, mode)
            if not (np.isfinite(raw).all() and np.isfinite(rho1_t) and np.isfinite(rho2_t) and jac_t > 0):
                return -np.inf
            lp = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
            if math.isfinite(lp):
                lp += math.log(max(jac_t, 1e-12))
            return lp
        except Exception:
            return -np.inf

    backend_path = OUTPUT / "d102_source_transform_mode_centered_jacobian_64w128.h5"
    if backend_path.exists():
        backend_path.unlink()
    backend = __import__("emcee").backends.HDFBackend(str(backend_path))
    backend.reset(N_WALKERS, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = __import__("emcee").EnsembleSampler(N_WALKERS, EXPECTED_NDIM, target, moves=moves, backend=backend)
    sampler.run_mcmc(np.asarray(starts, dtype=float), TARGET_STEPS, progress=True, skip_initial_state_check=True)

    with h5py.File(backend_path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    raw_chain = bptrans(chain, True)

    root_rows = []
    for idx, name in enumerate(names):
        series = raw_chain[:, :, idx]
        root_rows.append({"variant": "source_transform", "parameter": name, "smoke_split_rhat": split_rhat(series)})
    rho1_series = np.array([[coordinate_transform(raw_chain[c, w, prior_index_cache["rootb1"]], raw_chain[c, w, prior_index_cache["rootb2"]], mode)[0] for w in range(chain.shape[1])] for c in range(chain.shape[0])])
    rho2_series = np.array([[coordinate_transform(raw_chain[c, w, prior_index_cache["rootb1"]], raw_chain[c, w, prior_index_cache["rootb2"]], mode)[1] for w in range(chain.shape[1])] for c in range(chain.shape[0])])
    summary = {
        "variant": "source_transform",
        "mode": mode,
        "backend_path": rel(backend_path),
        "backend_exists": backend_path.exists(),
        "backend_size_bytes": backend_path.stat().st_size if backend_path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "mean_abs_delta_z_per_step": float(np.nanmean(np.abs(np.diff(chain, axis=0)))) if chain.shape[0] > 1 else math.nan,
        "raw_min": float(np.nanmin(raw_chain)),
        "raw_max": float(np.nanmax(raw_chain)),
        "rho_qe_b1_smoke_rhat": split_rhat(rho1_series),
        "rho_qe_b2_smoke_rhat": split_rhat(rho2_series),
        "source_root_smoke_rhat_max": max(split_rhat(raw_chain[:, :, prior_index_cache["rootb1"]]), split_rhat(raw_chain[:, :, prior_index_cache["rootb2"]])),
        "smoke_rhat_above_1p1_count": int(sum(1 for row in root_rows if math.isfinite(row["smoke_split_rhat"]) and row["smoke_split_rhat"] > 1.1)),
    }
    watched_rows = []
    for name in ["rootb1", "rootb2", "rho_lk", "sig_lk", "LEV", "pac", "theta", "phi_y", "rho_p"]:
        if name in names:
            idx = names.index(name)
            series = raw_chain[:, :, idx]
            watched_rows.append({
                "variant": "source_transform",
                "parameter": name,
                "raw_mean": float(np.nanmean(series)),
                "raw_sd": float(np.nanstd(series)),
                "raw_min": float(np.nanmin(series)),
                "raw_max": float(np.nanmax(series)),
                "smoke_split_rhat": split_rhat(series),
            })
    write_tsv(SUMMARY_TSV, [summary], ["variant", "mode", "backend_path", "backend_exists", "backend_size_bytes", "chain_shape", "log_prob_finite_count", "log_prob_total_count", "log_prob_all_finite", "accepted_moves", "mean_abs_delta_z_per_step", "raw_min", "raw_max", "rho_qe_b1_smoke_rhat", "rho_qe_b2_smoke_rhat", "source_root_smoke_rhat_max", "smoke_rhat_above_1p1_count"])
    write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat"])
    write_tsv(RHAT_TSV, root_rows, ["variant", "parameter", "smoke_split_rhat"])

    result.update({
        "verdict": "D102_SOURCE_TRANSFORM_RUNTIME_NOMINATED_FOR_FURTHER_PROTOCOL" if summary["log_prob_all_finite"] and summary["accepted_moves"] > 0 else "D102_QE_ROOT_SOURCE_TRANSFORM_RUNTIME_DIAGNOSTIC_BLOCKED_WITH_EXACT_REASON",
        "next_frontier": "D103_NEXT_SOURCE_BACKED_NODE" if summary["log_prob_all_finite"] and summary["accepted_moves"] > 0 else "repair_runtime_or_choose_cbl_lev",
        "summary": summary,
        "coordinate_transform": result["coordinate_transform"],
        "d101_verdict": d101.get("verdict"),
        "d100_verdict": read_json(D100_RESULT).get("verdict"),
        "wall_seconds": round(time.time() - started, 6),
    })
    NODE_CARD.write_text(
        "# D102 Node 001: QE Root Source-Transform Runtime Diagnostic\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "This runtime keeps the model fixed and changes only the QE root-block\n"
        "coordinate treatment to the source-transform wrapper nominated by D101.\n",
        encoding="utf-8",
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    prior_index_cache: dict[str, int] = {}
    main()
