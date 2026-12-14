#!/usr/bin/env python3
"""D105 dual-QE sorted-root runtime diagnostic.

This package-local diagnostic keeps the D75-D pydsge model, data, and priors
unchanged.  It extends the D103 sorted-root wrapper from the bond QE AR(2)
roots (`rootb1/rootb2`) to the parallel capital/loan QE AR(2) roots
(`rootk1/rootk2`) before evaluating the unchanged model likelihood.

The result is a bounded mechanics diagnostic only.  It does not claim posterior
convergence, posterior validity, final BGS truth, or source-model correctness.
"""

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
from typing import Any, Callable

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
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D94 = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26"
D103 = FOUNDATION / "bgs_d103_source_transform_vs_sorted_root_runtime_comparison_2026_06_26"
D104 = FOUNDATION / "bgs_d104_sorted_root_residual_blocker_localization_2026_06_26"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D94_RHAT = D94 / "run/d94_smoke_rhat.tsv"
D103_RESULT = D103 / "run/d103_source_transform_vs_sorted_root_runtime_comparison_result.json"
D103_SUMMARY = D103 / "run/d103_variant_summary.tsv"
D103_RHAT = D103 / "run/d103_smoke_rhat.tsv"
D103_COORD = D103 / "run/d103_coordinate_rhat.tsv"
D104_RESULT = D104 / "run/d104_sorted_root_residual_blocker_localization_result.json"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d105_copy.csv"
LOCAL_MODE = LOCAL / "d105_d75d_mode.mat"

RESULT_JSON = RUN / "d105_dual_qe_sorted_root_runtime_diagnostic_result.json"
SOURCE_AUDIT = RUN / "d105_source_artifact_audit.tsv"
COMPAT_PATH = RUN / "d105_compatibility_shim_report.tsv"
SETUP_TSV = RUN / "d105_setup_summary.tsv"
STARTS_TSV = RUN / "d105_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d105_variant_summary.tsv"
WATCHED_TSV = RUN / "d105_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d105_smoke_rhat.tsv"
COORD_RHAT_TSV = RUN / "d105_coordinate_rhat.tsv"
COMPARISON_TSV = RUN / "d105_comparison_summary.tsv"
NODE_CARD = NODE_CARDS / "d105_node_001_dual_qe_sorted_root_runtime.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
TARGET_STEPS = 128
RADIUS = 0.06
# D103 sorted-root used seed 10301; reuse it to keep start geometry comparable.
SEED = 10301
VARIANT = "dual_qe_sorted_root"
WATCHED_PARAMS = [
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
    "rho_lk",
    "sig_lk",
    "LEV",
    "pac",
    "theta",
    "phi_y",
    "rho_p",
    "sig_i",
    "sig_qe_b",
    "sig_qe_k",
    "sig_cbl",
]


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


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


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("d76_yaml", D76_YAML),
        ("d76_data", D76_DATA),
        ("d76_mode", D76_MODE),
        ("d91_runner", D91_RUNNER),
        ("d94_rhat", D94_RHAT),
        ("d103_result", D103_RESULT),
        ("d103_summary", D103_SUMMARY),
        ("d103_rhat", D103_RHAT),
        ("d103_coordinate_rhat", D103_COORD),
        ("d104_result", D104_RESULT),
    ]
    rows = [
        {
            "role": role,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
        }
        for role, path in artifacts
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def copy_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D76_YAML, LOCAL_YAML)
    shutil.copy2(D76_DATA, LOCAL_DATA)
    shutil.copy2(D76_MODE, LOCAL_MODE)
    return {
        "yaml": rel(LOCAL_YAML),
        "data": rel(LOCAL_DATA),
        "mode": rel(LOCAL_MODE),
        "yaml_sha256": sha256(LOCAL_YAML),
        "data_sha256": sha256(LOCAL_DATA),
        "mode_sha256": sha256(LOCAL_MODE),
    }


def stable_log_sigmoid_jac(z: np.ndarray) -> np.ndarray:
    return -np.logaddexp(0, -z) - np.logaddexp(0, z)


def prior_transform_log_jacobian(z: np.ndarray, prior_specs: dict[str, Any], prior_names: list[str]) -> float:
    total = 0.0
    z = np.asarray(z, dtype=float)
    for idx, name in enumerate(prior_names):
        spec = prior_specs[name]
        ptype = str(spec[0] if len(spec) == 3 else spec[-3])
        if ptype in {"gamma", "inv_gamma", "inv_gamma_dynare"}:
            total += float(z[idx])
        elif ptype == "beta":
            total += float(stable_log_sigmoid_jac(z[idx]))
        elif ptype in {"normal", "uniform"}:
            total += 0.0
        else:
            raise RuntimeError(f"unknown prior transform type for {name}: {ptype}")
    return total


def coefficient_from_roots(root1: float, root2: float) -> tuple[float, float, float]:
    rho1 = root1 + root2
    rho2 = -root1 * root2
    return rho1, rho2, abs(root1 - root2)


def valid_roots(high: float, low: float) -> bool:
    return bool(np.isfinite(high) and np.isfinite(low) and 0.0 < low < 1.0 and 0.0 < high < 1.0 and high > low)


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


def tsv_rhat(path: Path, variant: str | None = None) -> dict[str, float]:
    out: dict[str, float] = {}
    for row in read_tsv(path):
        if variant is not None and row.get("variant") != variant:
            continue
        name = row.get("parameter", "")
        if name:
            out[name] = float(row["smoke_split_rhat"])
    return out


class DualSortedRootWrapper:
    def __init__(
        self,
        *,
        mod,
        bptrans: Callable[[np.ndarray, bool], np.ndarray],
        prior_names: list[str],
        prior_specs: dict[str, Any],
    ) -> None:
        self.mod = mod
        self.bptrans = bptrans
        self.prior_names = prior_names
        self.prior_specs = prior_specs
        self.bond = (prior_names.index("rootb1"), prior_names.index("rootb2"))
        self.capital = (prior_names.index("rootk1"), prior_names.index("rootk2"))
        self.pairs = [("bond", self.bond), ("capital", self.capital)]

    def raw_to_coord(self, raw: np.ndarray) -> np.ndarray:
        return self.bptrans(np.asarray(raw, dtype=float), False)

    def coord_to_raw(self, coord: np.ndarray) -> tuple[np.ndarray | None, dict[str, Any]]:
        raw = self.bptrans(np.asarray(coord, dtype=float), True)
        meta: dict[str, Any] = {"status": "OK"}
        for prefix, (idx1, idx2) in self.pairs:
            r1 = float(raw[idx1])
            r2 = float(raw[idx2])
            high = max(r1, r2)
            low = min(r1, r2)
            if not valid_roots(high, low):
                meta.update({"status": f"invalid_{prefix}_roots", f"{prefix}_root_high": high, f"{prefix}_root_low": low})
                return None, meta
            raw[idx1] = high
            raw[idx2] = low
            rho1, rho2, jac = coefficient_from_roots(high, low)
            meta[f"{prefix}_root_high"] = high
            meta[f"{prefix}_root_low"] = low
            meta[f"{prefix}_rho_qe_1"] = rho1
            meta[f"{prefix}_rho_qe_2"] = rho2
            meta[f"{prefix}_root_to_coeff_jacobian"] = jac
        return raw, meta

    def log_jacobian(self, coord: np.ndarray) -> float:
        return prior_transform_log_jacobian(coord, self.prior_specs, self.prior_names)

    def target(self, coord: np.ndarray) -> float:
        try:
            raw, meta = self.coord_to_raw(coord)
            if raw is None:
                return -np.inf
            lp = float(self.mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
            if math.isfinite(lp):
                lp += self.log_jacobian(np.asarray(coord, dtype=float))
            return lp
        except Exception:
            return -np.inf

    def raw_chain_from_coord_chain(self, chain: np.ndarray) -> tuple[np.ndarray, dict[str, np.ndarray]]:
        raw_chain = self.bptrans(chain, True)
        series: dict[str, np.ndarray] = {}
        for prefix, (idx1, idx2) in self.pairs:
            r1 = raw_chain[:, :, idx1].copy()
            r2 = raw_chain[:, :, idx2].copy()
            high = np.maximum(r1, r2)
            low = np.minimum(r1, r2)
            raw_chain[:, :, idx1] = high
            raw_chain[:, :, idx2] = low
            rho1 = high + low
            rho2 = -high * low
            if prefix == "bond":
                series["rho_qe_b1"] = rho1
                series["rho_qe_b2"] = rho2
                series["bond_root_high"] = high
                series["bond_root_low"] = low
            else:
                series["rho_qe_k1"] = rho1
                series["rho_qe_k2"] = rho2
                series["capital_root_high"] = high
                series["capital_root_low"] = low
        return raw_chain, series


def mode_centered_starts(
    wrapper: DualSortedRootWrapper,
    coord_mode: np.ndarray,
    *,
    target_n: int,
    radius: float,
    seed: int,
) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = np.random.default_rng(seed)
    starts: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    attempts = 0
    max_attempts = target_n * 80
    while len(starts) < target_n and attempts < max_attempts:
        draw = np.asarray(coord_mode, dtype=float) + rng.normal(loc=0.0, scale=radius, size=len(coord_mode))
        attempts += 1
        raw, meta = wrapper.coord_to_raw(draw)
        if raw is not None:
            raw_lp = float(wrapper.mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
            jac = wrapper.log_jacobian(draw)
            target_lp = raw_lp + jac if math.isfinite(raw_lp) else raw_lp
            finite = bool(np.isfinite(target_lp))
        else:
            raw_lp = math.nan
            jac = math.nan
            target_lp = math.nan
            finite = False
        rows.append(
            {
                "variant": VARIANT,
                "seed": seed,
                "radius": radius,
                "attempt_index": attempts,
                "accepted_start_index": len(starts) if finite else "",
                "finite": finite,
                "status": meta.get("status", "UNKNOWN"),
                "raw_logprob": raw_lp,
                "log_jacobian": jac,
                "target_logprob": target_lp,
                "bond_root_high": meta.get("bond_root_high", ""),
                "bond_root_low": meta.get("bond_root_low", ""),
                "capital_root_high": meta.get("capital_root_high", ""),
                "capital_root_low": meta.get("capital_root_low", ""),
                "coord_min": float(np.nanmin(draw)),
                "coord_max": float(np.nanmax(draw)),
                "coord_distance_from_mode": float(np.linalg.norm(draw - coord_mode)),
            }
        )
        if finite:
            starts.append(draw)
    return np.asarray(starts, dtype=float), rows


def run_variant(wrapper: DualSortedRootWrapper, ew, coord_mode: np.ndarray) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    import emcee

    starts, start_rows = mode_centered_starts(wrapper, coord_mode, target_n=N_WALKERS, radius=RADIUS, seed=SEED)
    if len(starts) != N_WALKERS:
        raise RuntimeError(f"{VARIANT} constructed only {len(starts)} finite starts out of {N_WALKERS}")

    backend_path = OUTPUT / f"d105_{VARIANT}_64w128.h5"
    if backend_path.exists():
        backend_path.unlink()
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(N_WALKERS, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = emcee.EnsembleSampler(N_WALKERS, EXPECTED_NDIM, wrapper.target, moves=moves, backend=backend)
    sampler.run_mcmc(starts, TARGET_STEPS, progress=True, skip_initial_state_check=True)

    with h5py.File(backend_path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])

    raw_chain, coord_series = wrapper.raw_chain_from_coord_chain(chain)
    flat_raw = raw_chain.reshape(-1, raw_chain.shape[-1])
    flat_coord = chain.reshape(-1, chain.shape[-1])
    step_delta = np.diff(chain, axis=0)

    rhat_rows: list[dict[str, Any]] = []
    watched_rows: list[dict[str, Any]] = []
    for idx, name in enumerate(wrapper.prior_names):
        rhat_rows.append({"variant": VARIANT, "parameter": name, "smoke_split_rhat": split_rhat(raw_chain[:, :, idx])})
    for name in WATCHED_PARAMS:
        if name not in wrapper.prior_names:
            continue
        idx = wrapper.prior_names.index(name)
        series = raw_chain[:, :, idx]
        watched_rows.append(
            {
                "variant": VARIANT,
                "parameter": name,
                "raw_mean": float(np.nanmean(series)),
                "raw_sd": float(np.nanstd(series)),
                "raw_min": float(np.nanmin(series)),
                "raw_max": float(np.nanmax(series)),
                "smoke_split_rhat": split_rhat(series),
            }
        )
    coord_rows = [{"variant": VARIANT, "coordinate": name, "smoke_split_rhat": split_rhat(series)} for name, series in coord_series.items()]
    finite_raw_rhats = [row["smoke_split_rhat"] for row in rhat_rows if math.isfinite(row["smoke_split_rhat"])]
    finite_coord_rhats = [row["smoke_split_rhat"] for row in coord_rows if math.isfinite(row["smoke_split_rhat"])]
    summary = {
        "variant": VARIANT,
        "backend_path": rel(backend_path),
        "backend_exists": backend_path.exists(),
        "backend_size_bytes": backend_path.stat().st_size if backend_path.exists() else 0,
        "chain_shape": list(chain.shape),
        "log_prob_finite_count": int(np.isfinite(log_prob).sum()),
        "log_prob_total_count": int(log_prob.size),
        "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": int(np.asarray(accepted).sum()),
        "mean_abs_delta_coord_per_step": float(np.nanmean(np.abs(step_delta))) if step_delta.size else math.nan,
        "coord_min": float(np.nanmin(flat_coord)),
        "coord_max": float(np.nanmax(flat_coord)),
        "raw_min": float(np.nanmin(flat_raw)),
        "raw_max": float(np.nanmax(flat_raw)),
        "raw_smoke_rhat_max": max(finite_raw_rhats) if finite_raw_rhats else math.nan,
        "raw_smoke_rhat_above_1p1_count": int(sum(1 for value in finite_raw_rhats if value > 1.1)),
        "coordinate_smoke_rhat_max": max(finite_coord_rhats) if finite_coord_rhats else math.nan,
        "rho_qe_b1_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "rho_qe_b1"),
        "rho_qe_b2_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "rho_qe_b2"),
        "rho_qe_k1_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "rho_qe_k1"),
        "rho_qe_k2_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "rho_qe_k2"),
        "bond_root_high_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "bond_root_high"),
        "bond_root_low_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "bond_root_low"),
        "capital_root_high_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "capital_root_high"),
        "capital_root_low_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "capital_root_low"),
        "rootk1_smoke_rhat": next(row["smoke_split_rhat"] for row in rhat_rows if row["parameter"] == "rootk1"),
        "rootk2_smoke_rhat": next(row["smoke_split_rhat"] for row in rhat_rows if row["parameter"] == "rootk2"),
        "sig_i_smoke_rhat": next(row["smoke_split_rhat"] for row in rhat_rows if row["parameter"] == "sig_i"),
    }
    return summary, watched_rows, rhat_rows, coord_rows, start_rows


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D105",
        "objective": "dual-QE sorted-root runtime diagnostic",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "package_local_coordinate_wrapper_only",
            "no_source_yaml_or_model_edit",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_final_code_doc_gate_pass",
            "no_shock_extraction",
            "no_counterfactual",
        ],
    }
    try:
        audit = source_artifact_audit()
        result["source_artifact_audit"] = audit
        if audit["missing"]:
            result["verdict"] = "D105_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = f"missing inputs: {audit['missing']}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        d103_result = read_json(D103_RESULT)
        d104_result = read_json(D104_RESULT)
        result["d103_verdict"] = d103_result.get("verdict")
        result["d104_verdict"] = d104_result.get("verdict")
        if d104_result.get("verdict") != "D104_QE_CAPITAL_ROOT_COMPANION_NODE_NOMINATED":
            result["verdict"] = "D105_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = f"unexpected D104 verdict: {d104_result.get('verdict')}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        result["local_input_copy"] = copy_inputs()

        d91 = load_module(D91_RUNNER, "d105_d91_runner")
        d91.LOCAL_YAML = LOCAL_YAML
        d91.LOCAL_DATA = LOCAL_DATA
        d91.LOCAL_MODE = LOCAL_MODE
        d91.COMPAT_PATH = COMPAT_PATH
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

        from pydsge import DSGE
        import emcwrap as ew
        from emcwrap.tools import get_prior as get_emc_prior

        mod, loaded = d91.setup_model(DSGE)
        names = d91.prior_names(mod)
        raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
        frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
        z_mode = bptrans(raw_mode, False)
        roundtrip = bptrans(z_mode, True)
        setup_row = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "projection_complete": projection_complete,
            "projection_missing": ",".join(projection_missing),
            "roundtrip_max_abs": float(np.nanmax(np.abs(roundtrip - raw_mode))),
            "raw_mode_logprob": float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")),
            "seed": SEED,
            "radius": RADIUS,
            "n_walkers": N_WALKERS,
            "target_steps": TARGET_STEPS,
        }
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row
        result["prior_names"] = names
        if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not projection_complete or setup_row["roundtrip_max_abs"] >= 1e-10:
            result["verdict"] = "D105_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = "setup gate failed"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        wrapper = DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
        coord_mode = wrapper.raw_to_coord(raw_mode)
        summary, watched_rows, rhat_rows, coord_rows, start_rows = run_variant(wrapper, ew, coord_mode)
        write_tsv(
            SUMMARY_TSV,
            [summary],
            [
                "variant",
                "backend_path",
                "backend_exists",
                "backend_size_bytes",
                "chain_shape",
                "log_prob_finite_count",
                "log_prob_total_count",
                "log_prob_all_finite",
                "accepted_moves",
                "mean_abs_delta_coord_per_step",
                "coord_min",
                "coord_max",
                "raw_min",
                "raw_max",
                "raw_smoke_rhat_max",
                "raw_smoke_rhat_above_1p1_count",
                "coordinate_smoke_rhat_max",
                "rho_qe_b1_smoke_rhat",
                "rho_qe_b2_smoke_rhat",
                "rho_qe_k1_smoke_rhat",
                "rho_qe_k2_smoke_rhat",
                "bond_root_high_smoke_rhat",
                "bond_root_low_smoke_rhat",
                "capital_root_high_smoke_rhat",
                "capital_root_low_smoke_rhat",
                "rootk1_smoke_rhat",
                "rootk2_smoke_rhat",
                "sig_i_smoke_rhat",
            ],
        )
        write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat"])
        write_tsv(RHAT_TSV, rhat_rows, ["variant", "parameter", "smoke_split_rhat"])
        write_tsv(COORD_RHAT_TSV, coord_rows, ["variant", "coordinate", "smoke_split_rhat"])
        write_tsv(
            STARTS_TSV,
            start_rows,
            [
                "variant",
                "seed",
                "radius",
                "attempt_index",
                "accepted_start_index",
                "finite",
                "status",
                "raw_logprob",
                "log_jacobian",
                "target_logprob",
                "bond_root_high",
                "bond_root_low",
                "capital_root_high",
                "capital_root_low",
                "coord_min",
                "coord_max",
                "coord_distance_from_mode",
            ],
        )

        d103_rhats = tsv_rhat(D103_RHAT, "sorted_root")
        d94_rhats = tsv_rhat(D94_RHAT)
        d105_rhats = {row["parameter"]: row["smoke_split_rhat"] for row in rhat_rows}
        d103_summary_rows = [row for row in read_tsv(D103_SUMMARY) if row.get("variant") == "sorted_root"]
        d103_summary = d103_summary_rows[0] if d103_summary_rows else {}
        d103_raw_max = float(d103_summary.get("raw_smoke_rhat_max", math.nan))
        rootk2_d103 = d103_rhats.get("rootk2", math.nan)
        rootk2_d105 = d105_rhats.get("rootk2", math.nan)
        rootk1_d103 = d103_rhats.get("rootk1", math.nan)
        rootk1_d105 = d105_rhats.get("rootk1", math.nan)
        sig_qe_k_d103 = d103_rhats.get("sig_qe_k", math.nan)
        sig_qe_k_d105 = d105_rhats.get("sig_qe_k", math.nan)
        global_change = summary["raw_smoke_rhat_max"] - d103_raw_max if math.isfinite(d103_raw_max) else math.nan
        rootk2_improvement = rootk2_d103 - rootk2_d105 if math.isfinite(rootk2_d103) else math.nan
        capital_pair_max = max(summary["rho_qe_k1_smoke_rhat"], summary["rho_qe_k2_smoke_rhat"], summary["capital_root_high_smoke_rhat"], summary["capital_root_low_smoke_rhat"])
        comparison = {
            "d103_raw_smoke_rhat_max": d103_raw_max,
            "d105_raw_smoke_rhat_max": summary["raw_smoke_rhat_max"],
            "d105_minus_d103_global_max": global_change,
            "d103_rootk1_rhat": rootk1_d103,
            "d105_rootk1_rhat": rootk1_d105,
            "d103_rootk2_rhat": rootk2_d103,
            "d105_rootk2_rhat": rootk2_d105,
            "rootk2_improvement_d103_minus_d105": rootk2_improvement,
            "d94_rootk2_rhat": d94_rhats.get("rootk2", math.nan),
            "d103_sig_qe_k_rhat": sig_qe_k_d103,
            "d105_sig_qe_k_rhat": sig_qe_k_d105,
            "capital_qe_coordinate_rhat_max": capital_pair_max,
            "d105_sig_i_rhat": summary["sig_i_smoke_rhat"],
            "finite_and_moved": summary["log_prob_all_finite"] and summary["accepted_moves"] > 0,
        }
        write_tsv(COMPARISON_TSV, [comparison], list(comparison.keys()))
        result["summary"] = summary
        result["comparison"] = comparison
        if comparison["finite_and_moved"] and math.isfinite(rootk2_improvement) and rootk2_improvement > 0.02 and (not math.isfinite(global_change) or global_change <= 0.05):
            result["verdict"] = "D105_DUAL_QE_SORTED_ROOT_IMPROVES_SURFACE"
            result["next_frontier"] = "D106_RESIDUAL_INVESTMENT_NOMINAL_POLICY_AUDIT_OR_LONGER_DUAL_QE_PROTOCOL"
        elif comparison["finite_and_moved"]:
            result["verdict"] = "D105_DUAL_QE_SORTED_ROOT_NOT_SUPPORTED_MOVE_TO_INVESTMENT_NOMINAL"
            result["next_frontier"] = "D106_INVESTMENT_NOMINAL_POLICY_SOURCE_AUDIT_AND_RUNTIME_DELTA"
        else:
            result["verdict"] = "D105_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["next_frontier"] = "D105_RUNTIME_REPAIR_OR_INVESTMENT_NOMINAL_POLICY_AUDIT"

        NODE_CARD.write_text(
            "# D105 Node 001: Dual-QE Sorted-Root Runtime Diagnostic\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            "D105 keeps the D75-D pydsge model fixed and sorts both the bond-QE "
            "and capital-QE AR(2) root pairs before evaluating the unchanged "
            "likelihood. It is a bounded mechanics diagnostic only.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d105", exc)
        result["verdict"] = "D105_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D105_REPAIR_BEFORE_NEXT_NODE"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
