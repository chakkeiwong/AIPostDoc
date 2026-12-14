#!/usr/bin/env python3
"""D103 source-coefficient vs sorted-root runtime comparison.

This is a package-local diagnostic on the unchanged D75-D pydsge model.  It
compares two wrappers for the QE bond AR(2) root block:

* source_coefficients: sampler coordinates use
  rho_qe_b1 = rootb1 + rootb2 and rho_qe_b2 = -rootb1 * rootb2, then invert
  back to ordered roots before evaluating the unchanged model likelihood;
* sorted_root: sampler coordinates keep the ordinary prior-transformed root
  slots but sort the two root labels before evaluating the unchanged model.

The run is a bounded mechanics comparison only.  It is not a posterior
convergence or BGS-truth claim.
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
D92 = FOUNDATION / "bgs_d92_reconstructed_prior_transform_author_dime_diagnostic_2026_06_26"
D93 = FOUNDATION / "bgs_d93_mode_centered_transformed_dime_diagnostic_2026_06_26"
D94 = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26"
D99 = FOUNDATION / "bgs_d99_loan_quality_10x_scale_sensitivity_and_rholk_siglk_geometry_preflight_2026_06_26"
D100 = FOUNDATION / "bgs_d100_qe_bond_root_measurement_audit_2026_06_26"
D101 = FOUNDATION / "bgs_d101_qe_root_source_transform_parameterization_preflight_2026_06_26"
D102 = FOUNDATION / "bgs_d102_qe_root_source_transform_runtime_diagnostic_2026_06_26"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D92_RUNNER = D92 / "run/d92_reconstructed_prior_transform_author_dime_diagnostic.py"
D93_RUNNER = D93 / "run/d93_mode_centered_transformed_dime_diagnostic.py"
D94_SUMMARY = D94 / "run/d94_variant_summary.tsv"
D99_SUMMARY = D99 / "run/d99_variant_smoke_summary.tsv"
D100_RESULT = D100 / "run/d100_qe_bond_root_measurement_audit_result.json"
D101_RESULT = D101 / "run/d101_qe_root_source_transform_parameterization_preflight_result.json"
D102_RESULT = D102 / "run/d102_qe_root_source_transform_runtime_diagnostic_result.json"
D102_SUMMARY = D102 / "run/d102_variant_summary.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d103_copy.csv"
LOCAL_MODE = LOCAL / "d103_d75d_mode.mat"

RESULT_JSON = RUN / "d103_source_transform_vs_sorted_root_runtime_comparison_result.json"
SOURCE_AUDIT = RUN / "d103_source_artifact_audit.tsv"
COMPAT_PATH = RUN / "d103_compatibility_shim_report.tsv"
SETUP_TSV = RUN / "d103_setup_summary.tsv"
STARTS_TSV = RUN / "d103_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d103_variant_summary.tsv"
WATCHED_TSV = RUN / "d103_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d103_smoke_rhat.tsv"
COORD_RHAT_TSV = RUN / "d103_coordinate_rhat.tsv"
COMPARISON_TSV = RUN / "d103_comparison_summary.tsv"
NODE_CARD = NODE_CARDS / "d103_node_001_source_coefficients_vs_sorted_root_runtime.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
TARGET_STEPS = 128
RADIUS = 0.06
SEED_BASE = 10300
WATCHED_PARAMS = [
    "rootb1",
    "rootb2",
    "rho_lk",
    "sig_lk",
    "LEV",
    "pac",
    "theta",
    "phi_y",
    "rho_p",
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
        ("d92_runner", D92_RUNNER),
        ("d93_runner", D93_RUNNER),
        ("d94_summary", D94_SUMMARY),
        ("d99_summary", D99_SUMMARY),
        ("d100_result", D100_RESULT),
        ("d101_result", D101_RESULT),
        ("d102_result", D102_RESULT),
        ("d102_summary", D102_SUMMARY),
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


def prior_transform_log_jacobian(
    z: np.ndarray,
    prior_specs: dict[str, Any],
    prior_names: list[str],
    skip_indices: set[int] | None = None,
) -> float:
    total = 0.0
    z = np.asarray(z, dtype=float)
    skip_indices = skip_indices or set()
    for idx, name in enumerate(prior_names):
        if idx in skip_indices:
            continue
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


def roots_from_coefficients(rho1: float, rho2: float) -> tuple[float, float, float]:
    disc = rho1 * rho1 + 4.0 * rho2
    if not math.isfinite(disc) or disc <= 0.0:
        return math.nan, math.nan, math.nan
    sqrt_disc = math.sqrt(disc)
    high = 0.5 * (rho1 + sqrt_disc)
    low = 0.5 * (rho1 - sqrt_disc)
    if high < low:
        high, low = low, high
    return high, low, sqrt_disc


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


class CoordinateWrapper:
    def __init__(
        self,
        *,
        variant: str,
        mod,
        bptrans: Callable[[np.ndarray, bool], np.ndarray],
        prior_names: list[str],
        prior_specs: dict[str, Any],
        root1_idx: int,
        root2_idx: int,
    ) -> None:
        self.variant = variant
        self.mod = mod
        self.bptrans = bptrans
        self.prior_names = prior_names
        self.prior_specs = prior_specs
        self.root1_idx = root1_idx
        self.root2_idx = root2_idx

    def raw_to_coord(self, raw: np.ndarray) -> np.ndarray:
        z = self.bptrans(np.asarray(raw, dtype=float), False)
        out = np.asarray(z, dtype=float).copy()
        if self.variant == "source_coefficients":
            rho1, rho2, _ = coefficient_from_roots(float(raw[self.root1_idx]), float(raw[self.root2_idx]))
            out[self.root1_idx] = rho1
            out[self.root2_idx] = rho2
        return out

    def coord_to_raw(self, coord: np.ndarray) -> tuple[np.ndarray | None, dict[str, Any]]:
        coord = np.asarray(coord, dtype=float)
        raw = self.bptrans(coord, True)
        if self.variant == "source_coefficients":
            rho1 = float(coord[self.root1_idx])
            rho2 = float(coord[self.root2_idx])
            high, low, jac_root_to_coeff = roots_from_coefficients(rho1, rho2)
            if not valid_roots(high, low):
                return None, {
                    "status": "invalid_source_coefficients",
                    "rho_qe_b1": rho1,
                    "rho_qe_b2": rho2,
                    "root_high": high,
                    "root_low": low,
                    "jacobian_root_to_coeff": jac_root_to_coeff,
                }
            raw[self.root1_idx] = high
            raw[self.root2_idx] = low
            return raw, {
                "status": "OK",
                "rho_qe_b1": rho1,
                "rho_qe_b2": rho2,
                "root_high": high,
                "root_low": low,
                "jacobian_root_to_coeff": jac_root_to_coeff,
            }
        if self.variant == "sorted_root":
            r1 = float(raw[self.root1_idx])
            r2 = float(raw[self.root2_idx])
            high = max(r1, r2)
            low = min(r1, r2)
            if not valid_roots(high, low):
                return None, {
                    "status": "invalid_sorted_roots",
                    "root_high": high,
                    "root_low": low,
                }
            raw[self.root1_idx] = high
            raw[self.root2_idx] = low
            rho1, rho2, jac_root_to_coeff = coefficient_from_roots(high, low)
            return raw, {
                "status": "OK",
                "rho_qe_b1": rho1,
                "rho_qe_b2": rho2,
                "root_high": high,
                "root_low": low,
                "jacobian_root_to_coeff": jac_root_to_coeff,
            }
        raise RuntimeError(f"unknown variant: {self.variant}")

    def log_jacobian(self, coord: np.ndarray, meta: dict[str, Any]) -> float:
        coord = np.asarray(coord, dtype=float)
        if self.variant == "source_coefficients":
            base = prior_transform_log_jacobian(
                coord,
                self.prior_specs,
                self.prior_names,
                skip_indices={self.root1_idx, self.root2_idx},
            )
            jac = float(meta["jacobian_root_to_coeff"])
            return base - math.log(max(jac, 1e-12))
        if self.variant == "sorted_root":
            return prior_transform_log_jacobian(coord, self.prior_specs, self.prior_names)
        raise RuntimeError(f"unknown variant: {self.variant}")

    def target(self, coord: np.ndarray) -> float:
        try:
            raw, meta = self.coord_to_raw(coord)
            if raw is None:
                return -np.inf
            lp = float(self.mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
            if math.isfinite(lp):
                lp += self.log_jacobian(coord, meta)
            return lp
        except Exception:
            return -np.inf

    def raw_chain_from_coord_chain(self, chain: np.ndarray) -> tuple[np.ndarray, dict[str, np.ndarray]]:
        raw_chain = self.bptrans(chain, True)
        if self.variant == "source_coefficients":
            rho1 = chain[:, :, self.root1_idx]
            rho2 = chain[:, :, self.root2_idx]
            disc = rho1 * rho1 + 4.0 * rho2
            sqrt_disc = np.where(disc >= 0.0, np.sqrt(disc), np.nan)
            high = 0.5 * (rho1 + sqrt_disc)
            low = 0.5 * (rho1 - sqrt_disc)
            raw_chain[:, :, self.root1_idx] = high
            raw_chain[:, :, self.root2_idx] = low
            return raw_chain, {
                "rho_qe_b1": rho1,
                "rho_qe_b2": rho2,
                "root_high": high,
                "root_low": low,
            }
        r1 = raw_chain[:, :, self.root1_idx].copy()
        r2 = raw_chain[:, :, self.root2_idx].copy()
        high = np.maximum(r1, r2)
        low = np.minimum(r1, r2)
        raw_chain[:, :, self.root1_idx] = high
        raw_chain[:, :, self.root2_idx] = low
        return raw_chain, {
            "rho_qe_b1": high + low,
            "rho_qe_b2": -high * low,
            "root_high": high,
            "root_low": low,
        }


def mode_centered_starts(
    wrapper: CoordinateWrapper,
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
    max_attempts = target_n * 100
    while len(starts) < target_n and attempts < max_attempts:
        draw = np.asarray(coord_mode, dtype=float) + rng.normal(loc=0.0, scale=radius, size=len(coord_mode))
        attempts += 1
        raw, meta = wrapper.coord_to_raw(draw)
        if raw is not None:
            raw_lp = float(wrapper.mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
            jac = wrapper.log_jacobian(draw, meta)
            target_lp = raw_lp + jac if math.isfinite(raw_lp) else raw_lp
            finite = bool(np.isfinite(target_lp))
        else:
            raw_lp = math.nan
            jac = math.nan
            target_lp = math.nan
            finite = False
        rows.append(
            {
                "variant": wrapper.variant,
                "seed": seed,
                "radius": radius,
                "attempt_index": attempts,
                "accepted_start_index": len(starts) if finite else "",
                "finite": finite,
                "status": meta.get("status", "UNKNOWN"),
                "raw_logprob": raw_lp,
                "log_jacobian": jac,
                "target_logprob": target_lp,
                "rho_qe_b1": meta.get("rho_qe_b1", ""),
                "rho_qe_b2": meta.get("rho_qe_b2", ""),
                "root_high": meta.get("root_high", ""),
                "root_low": meta.get("root_low", ""),
                "jacobian_root_to_coeff": meta.get("jacobian_root_to_coeff", ""),
                "coord_min": float(np.nanmin(draw)),
                "coord_max": float(np.nanmax(draw)),
                "coord_distance_from_mode": float(np.linalg.norm(draw - coord_mode)),
            }
        )
        if finite:
            starts.append(draw)
    return np.asarray(starts, dtype=float), rows


def run_variant(
    wrapper: CoordinateWrapper,
    ew,
    coord_mode: np.ndarray,
    *,
    seed: int,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    import emcee

    starts, start_rows = mode_centered_starts(wrapper, coord_mode, target_n=N_WALKERS, radius=RADIUS, seed=seed)
    if len(starts) != N_WALKERS:
        raise RuntimeError(f"{wrapper.variant} constructed only {len(starts)} finite starts out of {N_WALKERS}")

    backend_path = OUTPUT / f"d103_{wrapper.variant}_64w128.h5"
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
        rhat_rows.append(
            {
                "variant": wrapper.variant,
                "parameter": name,
                "smoke_split_rhat": split_rhat(raw_chain[:, :, idx]),
            }
        )
    for name in WATCHED_PARAMS:
        if name not in wrapper.prior_names:
            continue
        idx = wrapper.prior_names.index(name)
        series = raw_chain[:, :, idx]
        watched_rows.append(
            {
                "variant": wrapper.variant,
                "parameter": name,
                "raw_mean": float(np.nanmean(series)),
                "raw_sd": float(np.nanstd(series)),
                "raw_min": float(np.nanmin(series)),
                "raw_max": float(np.nanmax(series)),
                "smoke_split_rhat": split_rhat(series),
            }
        )

    coord_rows = [
        {"variant": wrapper.variant, "coordinate": name, "smoke_split_rhat": split_rhat(series)}
        for name, series in coord_series.items()
    ]
    finite_raw_rhats = [row["smoke_split_rhat"] for row in rhat_rows if math.isfinite(row["smoke_split_rhat"])]
    finite_coord_rhats = [row["smoke_split_rhat"] for row in coord_rows if math.isfinite(row["smoke_split_rhat"])]
    summary = {
        "variant": wrapper.variant,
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
        "root_high_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "root_high"),
        "root_low_smoke_rhat": next(row["smoke_split_rhat"] for row in coord_rows if row["coordinate"] == "root_low"),
    }
    return summary, watched_rows, rhat_rows, coord_rows, start_rows


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D103",
        "objective": "source-coefficient vs sorted-root runtime comparison",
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
            result["verdict"] = "D103_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = f"missing inputs: {audit['missing']}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        result["local_input_copy"] = copy_inputs()

        d91 = load_module(D91_RUNNER, "d103_d91_runner")
        d92 = load_module(D92_RUNNER, "d103_d92_runner")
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
        root1_idx = names.index("rootb1")
        root2_idx = names.index("rootb2")
        root_mode_high = max(float(raw_mode[root1_idx]), float(raw_mode[root2_idx]))
        root_mode_low = min(float(raw_mode[root1_idx]), float(raw_mode[root2_idx]))
        rho_mode_1, rho_mode_2, root_mode_jac = coefficient_from_roots(root_mode_high, root_mode_low)
        setup_row = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "projection_complete": projection_complete,
            "projection_missing": ",".join(projection_missing),
            "roundtrip_max_abs": float(np.nanmax(np.abs(roundtrip - raw_mode))),
            "root_mode_high": root_mode_high,
            "root_mode_low": root_mode_low,
            "rho_qe_b1_mode": rho_mode_1,
            "rho_qe_b2_mode": rho_mode_2,
            "root_to_coeff_jacobian_mode": root_mode_jac,
            "raw_mode_logprob": float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set")),
        }
        write_tsv(
            SETUP_TSV,
            [setup_row],
            [
                "loaded_rows",
                "ndim",
                "n_priors",
                "projection_complete",
                "projection_missing",
                "roundtrip_max_abs",
                "root_mode_high",
                "root_mode_low",
                "rho_qe_b1_mode",
                "rho_qe_b2_mode",
                "root_to_coeff_jacobian_mode",
                "raw_mode_logprob",
            ],
        )
        result["setup"] = setup_row
        result["prior_names"] = names
        result["d100_verdict"] = read_json(D100_RESULT).get("verdict")
        result["d101_verdict"] = read_json(D101_RESULT).get("verdict")
        result["d102_verdict"] = read_json(D102_RESULT).get("verdict")
        result["d102_summary"] = read_json(D102_RESULT).get("summary", {})
        if (
            int(getattr(mod, "ndim")) != EXPECTED_NDIM
            or len(names) != EXPECTED_NDIM
            or not projection_complete
            or setup_row["roundtrip_max_abs"] >= 1e-10
        ):
            result["verdict"] = "D103_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = "setup gate failed"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        wrappers = [
            CoordinateWrapper(
                variant="source_coefficients",
                mod=mod,
                bptrans=bptrans,
                prior_names=names,
                prior_specs=mod.prior,
                root1_idx=root1_idx,
                root2_idx=root2_idx,
            ),
            CoordinateWrapper(
                variant="sorted_root",
                mod=mod,
                bptrans=bptrans,
                prior_names=names,
                prior_specs=mod.prior,
                root1_idx=root1_idx,
                root2_idx=root2_idx,
            ),
        ]
        summary_rows: list[dict[str, Any]] = []
        watched_rows: list[dict[str, Any]] = []
        rhat_rows: list[dict[str, Any]] = []
        coord_rows: list[dict[str, Any]] = []
        start_rows: list[dict[str, Any]] = []
        for idx, wrapper in enumerate(wrappers):
            coord_mode = wrapper.raw_to_coord(raw_mode)
            summary, watched, rhats, coords, starts = run_variant(wrapper, ew, coord_mode, seed=SEED_BASE + idx)
            summary_rows.append(summary)
            watched_rows.extend(watched)
            rhat_rows.extend(rhats)
            coord_rows.extend(coords)
            start_rows.extend(starts)

        write_tsv(
            SUMMARY_TSV,
            summary_rows,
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
                "root_high_smoke_rhat",
                "root_low_smoke_rhat",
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
                "rho_qe_b1",
                "rho_qe_b2",
                "root_high",
                "root_low",
                "jacobian_root_to_coeff",
                "coord_min",
                "coord_max",
                "coord_distance_from_mode",
            ],
        )

        by_variant = {row["variant"]: row for row in summary_rows}
        src = by_variant["source_coefficients"]
        sorted_root = by_variant["sorted_root"]
        source_clean = src["log_prob_all_finite"] and src["accepted_moves"] > 0
        sorted_clean = sorted_root["log_prob_all_finite"] and sorted_root["accepted_moves"] > 0
        d102_root_max = float(read_json(D102_RESULT).get("summary", {}).get("source_root_smoke_rhat_max", math.nan))
        comparison = {
            "source_coordinate_rhat_max": src["coordinate_smoke_rhat_max"],
            "sorted_coordinate_rhat_max": sorted_root["coordinate_smoke_rhat_max"],
            "source_raw_rhat_max": src["raw_smoke_rhat_max"],
            "sorted_raw_rhat_max": sorted_root["raw_smoke_rhat_max"],
            "source_accepted_moves": src["accepted_moves"],
            "sorted_accepted_moves": sorted_root["accepted_moves"],
            "d102_source_root_smoke_rhat_max": d102_root_max,
            "source_minus_sorted_coordinate_rhat": src["coordinate_smoke_rhat_max"] - sorted_root["coordinate_smoke_rhat_max"],
            "source_improvement_over_d102_root_max": d102_root_max - src["coordinate_smoke_rhat_max"] if math.isfinite(d102_root_max) else math.nan,
            "sorted_improvement_over_d102_root_max": d102_root_max - sorted_root["coordinate_smoke_rhat_max"] if math.isfinite(d102_root_max) else math.nan,
        }
        write_tsv(COMPARISON_TSV, [comparison], list(comparison.keys()))
        result["summary_rows"] = summary_rows
        result["comparison"] = comparison
        if source_clean and sorted_clean:
            if src["coordinate_smoke_rhat_max"] + 0.02 < sorted_root["coordinate_smoke_rhat_max"]:
                result["verdict"] = "D103_SOURCE_TRANSFORM_WINS_FOR_NEXT_PROTOCOL"
                result["next_frontier"] = "D104_SOURCE_COEFFICIENT_ROOT_PROTOCOL_OR_NEXT_MODEL_BLOCKER"
            elif sorted_root["coordinate_smoke_rhat_max"] + 0.02 < src["coordinate_smoke_rhat_max"]:
                result["verdict"] = "D103_SORTED_ROOT_WINS_FOR_NEXT_PROTOCOL"
                result["next_frontier"] = "D104_SORTED_ROOT_PROTOCOL_OR_NEXT_MODEL_BLOCKER"
            else:
                result["verdict"] = "D103_BOTH_ROOT_COORDINATES_STILL_BLOCKED"
                result["next_frontier"] = "D104_CBL_LEV_STATE_OBSERVATION_CONTRACT_OR_LONGER_ROOT_PROTOCOL"
        elif source_clean:
            result["verdict"] = "D103_SOURCE_TRANSFORM_WINS_FOR_NEXT_PROTOCOL"
            result["next_frontier"] = "D104_SOURCE_COEFFICIENT_ROOT_PROTOCOL_OR_NEXT_MODEL_BLOCKER"
        elif sorted_clean:
            result["verdict"] = "D103_SORTED_ROOT_WINS_FOR_NEXT_PROTOCOL"
            result["next_frontier"] = "D104_SORTED_ROOT_PROTOCOL_OR_NEXT_MODEL_BLOCKER"
        else:
            result["verdict"] = "D103_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["next_frontier"] = "D104_RUNTIME_BLOCKER_REPAIR_OR_CBL_LEV_STATE_OBSERVATION_CONTRACT"

        NODE_CARD.write_text(
            "# D103 Node 001: Source Coefficients vs Sorted Root Runtime\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            "The diagnostic keeps the D75-D pydsge model fixed and compares two "
            "package-local coordinate wrappers for the QE bond AR(2) root block. "
            "It is a bounded mechanics comparison only, not a posterior validity "
            "or final BGS claim.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d103", exc)
        result["verdict"] = "D103_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D103_REPAIR_BEFORE_NEXT_NODE"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
