#!/usr/bin/env python3
"""D110 D107 confirmatory longer protocol.

This package-local diagnostic reruns the current best D107 pydsge mechanics
candidate at a longer bounded smoke length. It retains the D107 package-local
SW/Pfeifer executable-code convention for the investment-specific shock in the
capital accumulation laws and the D105 dual-QE sorted-root coordinate wrapper.

The result is a bounded mechanics diagnostic only.  It does not claim posterior
convergence, posterior validity, a BGS paper typo, final BGS truth, or
source-model correctness.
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
D105 = FOUNDATION / "bgs_d105_dual_qe_sorted_root_runtime_diagnostic_2026_06_26"
D106 = FOUNDATION / "bgs_d106_investment_nominal_policy_source_audit_2026_06_26"
D107 = FOUNDATION / "bgs_d107_sw_executable_capital_shock_convention_sensitivity_2026_06_26"
D109 = FOUNDATION / "bgs_d109_risk_premium_deposit_wedge_scaling_preflight_2026_06_26"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D94_RHAT = D94 / "run/d94_smoke_rhat.tsv"
D104_RESULT = D104 / "run/d104_sorted_root_residual_blocker_localization_result.json"
D105_RESULT = D105 / "run/d105_dual_qe_sorted_root_runtime_diagnostic_result.json"
D105_SUMMARY = D105 / "run/d105_variant_summary.tsv"
D105_RHAT = D105 / "run/d105_smoke_rhat.tsv"
D105_COORD = D105 / "run/d105_coordinate_rhat.tsv"
D105_WATCHED = D105 / "run/d105_watched_parameter_summary.tsv"
D106_CLOSE = D106 / "d106_phase_close_record.md"
D107_RESULT = D107 / "run/d107_sw_executable_capital_shock_convention_sensitivity_result.json"
D107_SUMMARY = D107 / "run/d107_variant_summary.tsv"
D107_RHAT = D107 / "run/d107_smoke_rhat.tsv"
D107_COORD = D107 / "run/d107_coordinate_rhat.tsv"
D107_WATCHED = D107 / "run/d107_watched_parameter_summary.tsv"
D109_CLOSE = D109 / "d109_phase_close_record.md"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d110_copy.csv"
LOCAL_MODE = LOCAL / "d110_d75d_mode.mat"

RESULT_JSON = RUN / "d110_d107_confirmatory_longer_protocol_result.json"
SOURCE_AUDIT = RUN / "d110_source_artifact_audit.tsv"
YAML_PATCH_TSV = RUN / "d110_yaml_variant_patch.tsv"
COMPAT_PATH = RUN / "d110_compatibility_shim_report.tsv"
SETUP_TSV = RUN / "d110_setup_summary.tsv"
STARTS_TSV = RUN / "d110_start_diagnostics.tsv"
SUMMARY_TSV = RUN / "d110_variant_summary.tsv"
WATCHED_TSV = RUN / "d110_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d110_smoke_rhat.tsv"
COORD_RHAT_TSV = RUN / "d110_coordinate_rhat.tsv"
COMPARISON_TSV = RUN / "d110_comparison_summary.tsv"
NODE_CARD = NODE_CARDS / "d110_node_001_d107_confirmatory_longer_protocol.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
TARGET_STEPS = 256
RADIUS = 0.06
# D103-D105 sorted-root used seed 10301; reuse it to keep start geometry comparable.
SEED = 10301
VARIANT = "d107_confirmatory_longer"
WATCHED_PARAMS = [
    "sig_i",
    "phiss",
    "psi",
    "rho_u",
    "rho_p",
    "rho",
    "phi_pi",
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
    "sig_qe_b",
    "sig_qe_k",
    "sig_cbl",
]
INVESTMENT_FAMILY = ["sig_i", "phiss", "psi", "rho_u"]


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
        ("d104_result", D104_RESULT),
        ("d105_result", D105_RESULT),
        ("d105_summary", D105_SUMMARY),
        ("d105_rhat", D105_RHAT),
        ("d105_coordinate_rhat", D105_COORD),
        ("d105_watched", D105_WATCHED),
        ("d106_close", D106_CLOSE),
        ("d107_result", D107_RESULT),
        ("d107_summary", D107_SUMMARY),
        ("d107_rhat", D107_RHAT),
        ("d107_coordinate_rhat", D107_COORD),
        ("d107_watched", D107_WATCHED),
        ("d109_close", D109_CLOSE),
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
    patch_report = apply_capital_shock_code_convention(LOCAL_YAML)
    return {
        "yaml": rel(LOCAL_YAML),
        "data": rel(LOCAL_DATA),
        "mode": rel(LOCAL_MODE),
        "yaml_sha256": sha256(LOCAL_YAML),
        "data_sha256": sha256(LOCAL_DATA),
        "mode_sha256": sha256(LOCAL_MODE),
        "patch_report": patch_report,
    }


def apply_capital_shock_code_convention(path: Path) -> list[dict[str, Any]]:
    """Apply the D110 copy of the D107 capital-shock convention."""
    text = path.read_text(encoding="utf-8")
    replacements = [
        {
            "role": "sticky_capital_accumulation",
            "old": "(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i",
            "new": "k_1*gamma^2*phiss*eps_i",
        },
        {
            "role": "flex_capital_accumulation",
            "old": "(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i",
            "new": "k_1*gamma^2*phiss*eps_i",
        },
    ]
    rows: list[dict[str, Any]] = []
    for item in replacements:
        old = item["old"]
        new = item["new"]
        count_before = text.count(old)
        if count_before <= 0:
            raise RuntimeError(f"missing expected D110 YAML term for {item['role']}: {old}")
        text = text.replace(old, new, 1)
        rows.append(
            {
                "role": item["role"],
                "old": old,
                "new": new,
                "count_before_step": count_before,
                "status": "REPLACED_ONE_OCCURRENCE",
            }
        )
    remaining_old = text.count(replacements[0]["old"])
    if remaining_old != 0:
        raise RuntimeError(f"D110 expected no remaining paper-form capital-shock terms, found {remaining_old}")
    path.write_text(text, encoding="utf-8")
    write_tsv(YAML_PATCH_TSV, rows, ["role", "old", "new", "count_before_step", "status"])
    return rows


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

    backend_path = OUTPUT / f"d110_{VARIANT}_64w256.h5"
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
        "phase": "D110",
        "objective": "D107 confirmatory longer protocol and residual stability audit",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "package_local_coordinate_wrapper_only",
            "package_local_yaml_variant_only",
            "no_bgs_paper_typo_claim",
            "no_risk_premium_runtime_edit",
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
            result["verdict"] = "D110_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = f"missing inputs: {audit['missing']}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        d104_result = read_json(D104_RESULT)
        d105_result = read_json(D105_RESULT)
        d107_result = read_json(D107_RESULT)
        result["d104_verdict"] = d104_result.get("verdict")
        result["d105_verdict"] = d105_result.get("verdict")
        result["d107_verdict"] = d107_result.get("verdict")
        if d104_result.get("verdict") != "D104_QE_CAPITAL_ROOT_COMPANION_NODE_NOMINATED":
            result["verdict"] = "D110_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = f"unexpected D104 verdict: {d104_result.get('verdict')}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        if d105_result.get("verdict") != "D105_DUAL_QE_SORTED_ROOT_IMPROVES_SURFACE":
            result["verdict"] = "D110_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = f"unexpected D105 verdict: {d105_result.get('verdict')}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        if d107_result.get("verdict") != "D107_SW_EXECUTABLE_CAPITAL_SHOCK_CONVENTION_IMPROVES_SURFACE":
            result["verdict"] = "D110_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["blocker"] = f"unexpected D107 verdict: {d107_result.get('verdict')}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        result["local_input_copy"] = copy_inputs()

        d91 = load_module(D91_RUNNER, "d110_d91_runner")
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
            result["verdict"] = "D110_RUNTIME_BLOCKED_WITH_EXACT_REASON"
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

        d105_baseline_rhats = tsv_rhat(D105_RHAT, "dual_qe_sorted_root")
        d107_baseline_rhats = tsv_rhat(D107_RHAT, "sw_exec_capital_shock_convention")
        d110_rhats = {row["parameter"]: row["smoke_split_rhat"] for row in rhat_rows}
        d107_top = sorted(d107_baseline_rhats.items(), key=lambda item: item[1], reverse=True)[:10]
        d110_top = sorted(d110_rhats.items(), key=lambda item: item[1], reverse=True)[:10]
        d105_summary_rows = [row for row in read_tsv(D105_SUMMARY) if row.get("variant") == "dual_qe_sorted_root"]
        d105_summary = d105_summary_rows[0] if d105_summary_rows else {}
        d105_raw_max = float(d105_summary.get("raw_smoke_rhat_max", math.nan))
        d107_summary_rows = [row for row in read_tsv(D107_SUMMARY) if row.get("variant") == "sw_exec_capital_shock_convention"]
        d107_summary = d107_summary_rows[0] if d107_summary_rows else {}
        d107_raw_max = float(d107_summary.get("raw_smoke_rhat_max", math.nan))
        global_change_from_d107 = summary["raw_smoke_rhat_max"] - d107_raw_max if math.isfinite(d107_raw_max) else math.nan
        global_change_from_d105 = summary["raw_smoke_rhat_max"] - d105_raw_max if math.isfinite(d105_raw_max) else math.nan
        d105_investment_max = max(d105_baseline_rhats.get(name, math.nan) for name in INVESTMENT_FAMILY)
        d107_investment_max = max(d107_baseline_rhats.get(name, math.nan) for name in INVESTMENT_FAMILY)
        d110_investment_max = max(d110_rhats.get(name, math.nan) for name in INVESTMENT_FAMILY)
        investment_change_from_d107 = d110_investment_max - d107_investment_max if math.isfinite(d107_investment_max) and math.isfinite(d110_investment_max) else math.nan
        investment_improvement_from_d105 = d105_investment_max - d110_investment_max if math.isfinite(d105_investment_max) and math.isfinite(d110_investment_max) else math.nan
        sig_i_improvement_from_d105 = d105_baseline_rhats.get("sig_i", math.nan) - d110_rhats.get("sig_i", math.nan)
        sig_i_change_from_d107 = d110_rhats.get("sig_i", math.nan) - d107_baseline_rhats.get("sig_i", math.nan)
        capital_pair_max = max(summary["rho_qe_k1_smoke_rhat"], summary["rho_qe_k2_smoke_rhat"], summary["capital_root_high_smoke_rhat"], summary["capital_root_low_smoke_rhat"])
        comparison = {
            "d105_raw_smoke_rhat_max": d105_raw_max,
            "d107_raw_smoke_rhat_max": d107_raw_max,
            "d110_raw_smoke_rhat_max": summary["raw_smoke_rhat_max"],
            "d110_minus_d107_global_max": global_change_from_d107,
            "d110_minus_d105_global_max": global_change_from_d105,
            "d105_investment_family_max_rhat": d105_investment_max,
            "d107_investment_family_max_rhat": d107_investment_max,
            "d110_investment_family_max_rhat": d110_investment_max,
            "investment_family_change_d110_minus_d107": investment_change_from_d107,
            "investment_family_improvement_d105_minus_d110": investment_improvement_from_d105,
            "d105_sig_i_rhat": d105_baseline_rhats.get("sig_i", math.nan),
            "d107_sig_i_rhat": d107_baseline_rhats.get("sig_i", math.nan),
            "d110_sig_i_rhat": d110_rhats.get("sig_i", math.nan),
            "sig_i_change_d110_minus_d107": sig_i_change_from_d107,
            "sig_i_improvement_d105_minus_d110": sig_i_improvement_from_d105,
            "d107_top10": ",".join(name for name, _ in d107_top),
            "d110_top10": ",".join(name for name, _ in d110_top),
            "capital_qe_coordinate_rhat_max": capital_pair_max,
            "finite_and_moved": summary["log_prob_all_finite"] and summary["accepted_moves"] > 0,
        }
        write_tsv(COMPARISON_TSV, [comparison], list(comparison.keys()))
        result["summary"] = summary
        result["comparison"] = comparison
        if comparison["finite_and_moved"] and (not math.isfinite(global_change_from_d107) or global_change_from_d107 <= 0.05):
            result["verdict"] = "D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE"
            result["next_frontier"] = "D111_CURRENT_BEST_CODE_AND_REPORT_CONSOLIDATION_OR_TARGETED_RESIDUAL_NODE"
        elif comparison["finite_and_moved"]:
            result["verdict"] = "D110_D107_CANDIDATE_UNSTABLE_NEEDS_NEW_SOURCE_NODE"
            result["next_frontier"] = "D111_RESIDUAL_SOURCE_NODE_AFTER_D110_INSTABILITY"
        else:
            result["verdict"] = "D110_RUNTIME_BLOCKED_WITH_EXACT_REASON"
            result["next_frontier"] = "D110_RUNTIME_REPAIR_BEFORE_NEXT_NODE"

        NODE_CARD.write_text(
            "# D110 Node 001: D107 Confirmatory Longer Protocol\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            "D110 reruns the D107 package-local capital-shock convention "
            "candidate at 64 walkers x 256 steps. It is a bounded mechanics "
            "and residual-stability diagnostic only, not posterior convergence "
            "or a final BGS truth claim.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d110", exc)
        result["verdict"] = "D110_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D110_REPAIR_BEFORE_NEXT_NODE"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
