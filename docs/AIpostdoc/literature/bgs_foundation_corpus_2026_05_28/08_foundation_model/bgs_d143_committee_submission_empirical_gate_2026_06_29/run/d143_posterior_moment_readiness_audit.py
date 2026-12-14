#!/usr/bin/env python3
"""D143 posterior moment/readiness audit for the D136 B16 chains.

This script reads existing D132+D136 HDF backends only. It does not run MCMC,
does not edit model/source files, and does not claim publication-grade posterior
validity. The diagnostic asks whether the current chains can support a
posterior-moment table with explicit caveats, and what remains missing for a
committee-submission posterior claim.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D136 = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28"
D138 = FOUNDATION / "bgs_d138_post_d137_final_code_doc_gate_audit_2026_06_28"

D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D136_RESULT = D136 / "run/d136_b16_strong_tau_continuation_result.json"
D138_AUDIT = D138 / "run/d138_final_code_doc_gate_audit_result.json"

POSTERIOR_TSV = RUN / "d143_b16_posterior_moment_audit.tsv"
CHAIN_TSV = RUN / "d143_b16_chain_diagnostic_audit.tsv"
RESULT_JSON = RUN / "d143_posterior_moment_readiness_audit_result.json"

EXPECTED_NDIM = 45
SEED_BACKENDS = {
    13221: (
        D132 / "run/output/d132_b16_tau_ext1_64w12288_4p_seed13221_64w12288_4p.h5",
        D136 / "run/output/d136_b16_strong_tau_seed13221_append4096_4p.h5",
    ),
    13222: (
        D132 / "run/output/d132_b16_tau_ext2_64w12288_4p_seed13222_64w12288_4p.h5",
        D136 / "run/output/d136_b16_strong_tau_seed13222_append4096_4p.h5",
    ),
}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def active_hdf_steps(path: Path) -> int:
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs["iteration"])


def read_chain(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    steps = active_hdf_steps(path)
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:steps], dtype=float)
        log_prob = np.asarray(handle["mcmc/log_prob"][:steps], dtype=float)
        accepted = np.asarray(handle["mcmc/accepted"][:steps])
    if chain.ndim != 3 or chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected backend chain shape for {path}: {chain.shape}")
    return chain, log_prob, accepted


def rough_integrated_time(values: np.ndarray, max_lag: int | None = None) -> float:
    values = np.asarray(values, dtype=float)
    if values.ndim != 2:
        return math.nan
    n_steps, n_walkers = values.shape
    if n_steps < 8 or n_walkers < 2:
        return math.nan
    max_lag = min(max_lag or (n_steps // 2), n_steps - 2)
    centered = values - np.nanmean(values, axis=0, keepdims=True)
    var0 = np.nanmean(centered * centered)
    if not math.isfinite(var0) or var0 <= 0:
        return math.nan
    rho_sum = 0.0
    for lag in range(1, max_lag + 1):
        cov = np.nanmean(centered[:-lag, :] * centered[lag:, :])
        rho = float(cov / var0)
        if not math.isfinite(rho) or rho <= 0.0:
            break
        rho_sum += rho
    return float(max(1.0 + 2.0 * rho_sum, 1.0))


def split_rhat(split_vectors: list[np.ndarray]) -> float:
    if len(split_vectors) < 2:
        return math.nan
    lengths = [len(v) for v in split_vectors]
    n = min(lengths)
    if n < 2:
        return math.nan
    chains = np.asarray([np.asarray(v[:n], dtype=float) for v in split_vectors], dtype=float)
    m = chains.shape[0]
    means = np.nanmean(chains, axis=1)
    variances = np.nanvar(chains, axis=1, ddof=1)
    w = float(np.nanmean(variances))
    if not math.isfinite(w) or w <= 0:
        return math.nan
    b = float(n * np.nanvar(means, ddof=1))
    var_hat = ((n - 1.0) / n) * w + b / n
    return float(math.sqrt(max(var_hat / w, 0.0)))


def summarize_parameter(
    name: str,
    idx: int,
    seed_raw: dict[int, np.ndarray],
    seed_tau: dict[int, float],
) -> dict[str, Any]:
    flat_by_seed = {seed: raw[:, :, idx].reshape(-1) for seed, raw in seed_raw.items()}
    pooled = np.concatenate(list(flat_by_seed.values()))
    split_vectors: list[np.ndarray] = []
    for raw in seed_raw.values():
        half = raw.shape[0] // 2
        split_vectors.append(raw[:half, :, idx].reshape(-1))
        split_vectors.append(raw[half:, :, idx].reshape(-1))
    tau_values = [value for value in seed_tau.values() if math.isfinite(value) and value > 0]
    max_tau = max(tau_values) if tau_values else math.nan
    total_draws = int(sum(len(values) for values in flat_by_seed.values()))
    conservative_ess = float(total_draws / max_tau) if math.isfinite(max_tau) and max_tau > 0 else math.nan
    sd = float(np.nanstd(pooled, ddof=1))
    mcse_mean = float(sd / math.sqrt(conservative_ess)) if math.isfinite(conservative_ess) and conservative_ess > 0 else math.nan
    means = [float(np.nanmean(values)) for values in flat_by_seed.values()]
    medians = [float(np.nanmedian(values)) for values in flat_by_seed.values()]
    seed_mean_spread = float(max(means) - min(means)) if means else math.nan
    seed_median_spread = float(max(medians) - min(medians)) if medians else math.nan
    return {
        "parameter": name,
        "mean": float(np.nanmean(pooled)),
        "sd": sd,
        "mcse_mean_conservative": mcse_mean,
        "q01": float(np.nanquantile(pooled, 0.01)),
        "q05": float(np.nanquantile(pooled, 0.05)),
        "q50": float(np.nanquantile(pooled, 0.50)),
        "q95": float(np.nanquantile(pooled, 0.95)),
        "q99": float(np.nanquantile(pooled, 0.99)),
        "seed_mean_spread": seed_mean_spread,
        "seed_median_spread": seed_median_spread,
        "split_rhat_walker_pooled": split_rhat(split_vectors),
        "max_rough_tau": max_tau,
        "conservative_ess": conservative_ess,
        "total_draws": total_draws,
        "diagnostic_status": "OK",
    }


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D143",
        "objective": "posterior moment/readiness audit for D136 B16 chains",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "env_threads": {
            "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS", "NA"),
            "OPENBLAS_NUM_THREADS": os.environ.get("OPENBLAS_NUM_THREADS", "NA"),
            "MKL_NUM_THREADS": os.environ.get("MKL_NUM_THREADS", "NA"),
            "NUMEXPR_NUM_THREADS": os.environ.get("NUMEXPR_NUM_THREADS", "NA"),
        },
        "non_claims": [
            "no_new_mcmc",
            "no_active_lamb_cbl_repair",
            "no_full54_or_full_section5_truth",
            "no_independent_counterfactual_generation",
            "no_unique_bgs_truth",
            "no_source_yaml_data_model_edit",
        ],
        "diagnostic_contract": {
            "rhat_gate_for_moment_table": 1.05,
            "conservative_ess_floor_for_moment_table": 400.0,
            "mcse_over_sd_floor_for_mean_table": 0.05,
            "independent_seed_count_floor": 2,
            "publication_grade_requires_extra": [
                "predeclared posterior moment set",
                "stronger independent-chain convergence check",
                "posterior predictive or synthetic correctness check",
                "counterfactual/shock extraction gate for economic interpretation",
            ],
        },
    }
    try:
        missing = [
            rel(path)
            for paths in SEED_BACKENDS.values()
            for path in paths
            if not path.exists()
        ]
        for path in [D132_RUNNER, D136_RESULT, D138_AUDIT]:
            if not path.exists():
                missing.append(rel(path))
        if missing:
            result["verdict"] = "D143_POSTERIOR_AUDIT_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        d136_result = load_json(D136_RESULT)
        d138_audit = load_json(D138_AUDIT)
        d132 = load_module(D132_RUNNER, "d143_d132_runner")
        d91 = d132.load_module(d132.D91_RUNNER, "d143_d91_runner")
        d110 = d132.load_module(d132.D110_RUNNER, "d143_d110_runner")
        wrapper, names, _loaded, _raw_mode = d132.setup_wrapper(d91, d110)
        if len(names) != EXPECTED_NDIM:
            raise RuntimeError(f"expected {EXPECTED_NDIM} names, got {len(names)}")

        seed_raw: dict[int, np.ndarray] = {}
        seed_tau_by_param: dict[int, list[float]] = {}
        chain_rows: list[dict[str, Any]] = []
        for seed, (old_backend, new_backend) in SEED_BACKENDS.items():
            old_chain, old_log_prob, old_accepted = read_chain(old_backend)
            new_chain, new_log_prob, new_accepted = read_chain(new_backend)
            coord_chain = np.concatenate([old_chain, new_chain], axis=0)
            log_prob = np.concatenate([old_log_prob, new_log_prob], axis=0)
            accepted = np.concatenate([old_accepted, new_accepted], axis=0)
            raw_chain, _coord_series = wrapper.raw_chain_from_coord_chain(coord_chain)
            seed_raw[seed] = raw_chain
            tau_values: list[float] = []
            for idx in range(EXPECTED_NDIM):
                tau_values.append(rough_integrated_time(raw_chain[:, :, idx]))
            seed_tau_by_param[seed] = tau_values
            chain_rows.append(
                {
                    "seed": seed,
                    "old_backend": rel(old_backend),
                    "new_backend": rel(new_backend),
                    "combined_shape": "x".join(map(str, coord_chain.shape)),
                    "raw_shape": "x".join(map(str, raw_chain.shape)),
                    "log_prob_all_finite": bool(np.isfinite(log_prob).all()),
                    "accepted_moves": int(np.asarray(accepted).sum()),
                    "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
                    "log_prob_max": float(np.nanmax(log_prob)),
                    "log_prob_q50": float(np.nanquantile(log_prob, 0.50)),
                    "max_rough_tau": float(np.nanmax(tau_values)),
                    "min_steps_over_50_tau": float(coord_chain.shape[0] / (50.0 * np.nanmax(tau_values))),
                }
            )

        moment_rows = []
        for idx, name in enumerate(names):
            seed_tau = {seed: seed_tau_by_param[seed][idx] for seed in seed_tau_by_param}
            moment_rows.append(summarize_parameter(name, idx, seed_raw, seed_tau))
        moment_rows = sorted(moment_rows, key=lambda row: row["parameter"])

        for row in moment_rows:
            mcse_over_sd = (
                float(row["mcse_mean_conservative"]) / float(row["sd"])
                if float(row["sd"]) > 0 and math.isfinite(float(row["mcse_mean_conservative"]))
                else math.nan
            )
            row["mcse_over_sd"] = mcse_over_sd
            if not math.isfinite(float(row["split_rhat_walker_pooled"])) or float(row["split_rhat_walker_pooled"]) > 1.05:
                row["diagnostic_status"] = "WARN_RHAT"
            elif not math.isfinite(float(row["conservative_ess"])) or float(row["conservative_ess"]) < 400:
                row["diagnostic_status"] = "WARN_ESS"
            elif math.isfinite(mcse_over_sd) and mcse_over_sd > 0.05:
                row["diagnostic_status"] = "WARN_MCSE"

        write_tsv(
            CHAIN_TSV,
            chain_rows,
            [
                "seed",
                "old_backend",
                "new_backend",
                "combined_shape",
                "raw_shape",
                "log_prob_all_finite",
                "accepted_moves",
                "acceptance_fraction",
                "log_prob_max",
                "log_prob_q50",
                "max_rough_tau",
                "min_steps_over_50_tau",
            ],
        )
        write_tsv(
            POSTERIOR_TSV,
            moment_rows,
            [
                "parameter",
                "mean",
                "sd",
                "mcse_mean_conservative",
                "mcse_over_sd",
                "q01",
                "q05",
                "q50",
                "q95",
                "q99",
                "seed_mean_spread",
                "seed_median_spread",
                "split_rhat_walker_pooled",
                "max_rough_tau",
                "conservative_ess",
                "total_draws",
                "diagnostic_status",
            ],
        )

        max_rhat = float(np.nanmax([float(row["split_rhat_walker_pooled"]) for row in moment_rows]))
        min_ess = float(np.nanmin([float(row["conservative_ess"]) for row in moment_rows]))
        max_mcse_over_sd = float(np.nanmax([float(row["mcse_over_sd"]) for row in moment_rows]))
        warn_rows = [row for row in moment_rows if row["diagnostic_status"] != "OK"]
        finite_chains = all(bool(row["log_prob_all_finite"]) and int(row["accepted_moves"]) > 0 for row in chain_rows)
        moment_table_gate = finite_chains and max_rhat <= 1.05 and min_ess >= 400 and max_mcse_over_sd <= 0.05

        result.update(
            {
                "d136_verdict": d136_result.get("verdict"),
                "d138_endpoint_pass": d138_audit.get("endpoint_pass"),
                "chain_tsv": rel(CHAIN_TSV),
                "posterior_tsv": rel(POSTERIOR_TSV),
                "chain_rows": chain_rows,
                "summary": {
                    "seed_count": len(chain_rows),
                    "parameters": len(moment_rows),
                    "finite_and_moving": finite_chains,
                    "max_split_rhat_walker_pooled": max_rhat,
                    "min_conservative_ess": min_ess,
                    "max_mcse_over_sd": max_mcse_over_sd,
                    "warning_parameter_count": len(warn_rows),
                    "worst_rhat_parameters": sorted(
                        [
                            {
                                "parameter": row["parameter"],
                                "split_rhat_walker_pooled": row["split_rhat_walker_pooled"],
                                "conservative_ess": row["conservative_ess"],
                                "mcse_over_sd": row["mcse_over_sd"],
                            }
                            for row in moment_rows
                        ],
                        key=lambda row: float(row["split_rhat_walker_pooled"]),
                        reverse=True,
                    )[:10],
                    "low_ess_parameters": sorted(
                        [
                            {
                                "parameter": row["parameter"],
                                "split_rhat_walker_pooled": row["split_rhat_walker_pooled"],
                                "conservative_ess": row["conservative_ess"],
                                "max_rough_tau": row["max_rough_tau"],
                            }
                            for row in moment_rows
                        ],
                        key=lambda row: float(row["conservative_ess"]),
                    )[:10],
                },
                "moment_table_gate": moment_table_gate,
            }
        )
        if moment_table_gate:
            result["verdict"] = "D143_B16_POSTERIOR_MOMENT_TABLE_DIAGNOSTIC_PASS_WITH_PUBLICATION_LIMITS"
            result["claim_boundary"] = (
                "Existing D136 chains support a diagnostic posterior parameter table for "
                "the restricted B16 surface, but this still is not a publication-grade "
                "posterior/economic-interpretation claim because active CBL, synthetic "
                "correctness, and counterfactual gates remain unresolved."
            )
        else:
            result["verdict"] = "D143_B16_POSTERIOR_MOMENT_TABLE_BLOCKED_BY_DIAGNOSTICS"
            result["claim_boundary"] = (
                "Existing D136 chains should remain posterior-diagnostic evidence only; "
                "do not report posterior moments as committee evidence until warning "
                "diagnostics are resolved or explicitly accepted under a stronger contract."
            )
        return 0
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
