#!/usr/bin/env python3
"""D228 long generated-data posterior diagnostic for limited B16."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
OUTPUT = RUN / "output"
NODE_DIR = PKG / "node_cards"

D110 = BASE / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D196 = BASE / "bgs_d196_measurement_error_consistent_corrected_synthetic_recovery_2026_06_29"
D198 = BASE / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"
D213 = BASE / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29"
D227 = BASE / "bgs_d227_limited_b16_medium_generated_data_posterior_diagnostic_2026_06_30"

D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D196_RECOVERY = D196 / "run/d196_recovery_summary.tsv"
D198_RESULT = D198 / "run/d198_scale_consistent_synthetic_truth_repair_result.json"
D213_MATRIX = D213 / "run/d213_clean_dynare_selected_point_matrix.tsv"
D227_RESULT = D227 / "run/d227_medium_generated_data_posterior_diagnostic_result.json"
D227_SAMPLE_SUMMARY = D227 / "run/d227_sample_continuation_summary.tsv"

RESULT_JSON = RUN / "d228_long_generated_data_posterior_diagnostic_result.json"
SAMPLE_TSV = RUN / "d228_sample_continuation_summary.tsv"
WATCHED_TSV = RUN / "d228_watched_truth_coverage_diagnostics.tsv"
FEASIBILITY_TSV = RUN / "d228_feasibility_matrix.tsv"
PHASE_RESULT = PKG / "d228_phase_result.md"
GAP_LEDGER = PKG / "d228_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d228.md"
NODE_CARD = NODE_DIR / "d228_node_001_long_generated_data_posterior_diagnostic.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
N_STEPS = 256
WATCHED_PARAMS = [
    "phi_pi",
    "sig_i",
    "sig_r",
    "sig_z",
    "sig_cbl",
    "rho_cbl",
    "phi_y",
    "LEV",
    "pac",
    "theta",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
]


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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


def scaled_truth_vector(raw_full: np.ndarray, names: list[str], scale: float, shock_sigmas: list[str]) -> np.ndarray:
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            idx = names.index(name)
            out[idx] = max(float(raw_full[idx]) * scale, 1e-8)
    return out


def sample_by_seed(rows: list[dict[str, str]]) -> dict[int, dict[str, str]]:
    return {int(row["seed"]): row for row in rows}


def load_last_coords(path: Path) -> np.ndarray:
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
    if chain.shape[-1] != EXPECTED_NDIM or chain.shape[1] != N_WALKERS:
        raise RuntimeError(f"unexpected backend chain shape {chain.shape} at {path}")
    return np.asarray(chain[-1, :, :], dtype=float)


def run_continuation(wrapper: Any, starts: np.ndarray, seed: int) -> dict[str, Any]:
    import emcee
    import emcwrap as ew

    OUTPUT.mkdir(parents=True, exist_ok=True)
    backend_path = OUTPUT / f"d228_seed{seed}_{N_WALKERS}w{N_STEPS}_from_d227.h5"
    if backend_path.exists():
        backend_path.unlink()
    backend = emcee.backends.HDFBackend(str(backend_path))
    backend.reset(N_WALKERS, EXPECTED_NDIM)
    moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
    sampler = emcee.EnsembleSampler(N_WALKERS, EXPECTED_NDIM, wrapper.target, moves=moves, backend=backend)
    started = time.time()
    sampler.run_mcmc(starts, N_STEPS, progress=False, skip_initial_state_check=True)
    seconds = time.time() - started
    with h5py.File(backend_path, "r") as handle:
        coord_chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    accepted_moves = int(np.sum(accepted))
    proposal_denominator = max((int(log_prob.shape[0]) - 1) * int(log_prob.shape[1]), 1)
    return {
        "backend_path": rel(backend_path),
        "seconds": round(seconds, 6),
        "coord_chain": coord_chain,
        "chain_shape": list(coord_chain.shape),
        "finite_log_prob_count": int(np.isfinite(log_prob).sum()),
        "log_prob_count": int(log_prob.size),
        "all_log_prob_finite": bool(np.isfinite(log_prob).all()),
        "accepted_moves": accepted_moves,
        "proposal_denominator": proposal_denominator,
        "acceptance_fraction": float(accepted_moves / proposal_denominator),
        "initial_best_target": float(np.nanmax(log_prob[0, :])),
        "final_best_target": float(np.nanmax(log_prob[-1, :])),
        "best_target": float(np.nanmax(log_prob)),
    }


def watched_rows(seed: int, nobs: int, names: list[str], raw_truth: np.ndarray, raw_chain: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    flat = raw_chain.reshape(-1, raw_chain.shape[-1])
    for name in WATCHED_PARAMS:
        if name not in names:
            continue
        idx = names.index(name)
        vals = flat[:, idx]
        truth = float(raw_truth[idx])
        q05 = float(np.nanquantile(vals, 0.05))
        q50 = float(np.nanquantile(vals, 0.50))
        q95 = float(np.nanquantile(vals, 0.95))
        sd = float(np.nanstd(vals))
        rows.append(
            {
                "seed": seed,
                "nobs": nobs,
                "parameter": name,
                "truth_value": truth,
                "pilot_q05": q05,
                "pilot_median": q50,
                "pilot_q95": q95,
                "pilot_mean": float(np.nanmean(vals)),
                "pilot_sd": sd,
                "truth_inside_05_95": q05 <= truth <= q95,
                "median_minus_truth": q50 - truth,
                "median_minus_truth_sd_units": (q50 - truth) / sd if sd > 0 and math.isfinite(sd) else math.nan,
            }
        )
    return rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D228 Phase Result: Long Generated-Data Posterior Diagnostic\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D228 is a longer bounded diagnostic. It does not claim posterior convergence, publication-grade synthetic validation, final BGS truth, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D228 Gap Ledger Update\n\n"
        f"Independent synthetic-data/known-truth blocker remains `{result.get('committee_validation_status', 'open')}`.\n\n"
        f"D228 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D228\n\n"
        f"D228 verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D228 Node 001: Long Generated-Data Posterior Diagnostic\n\n"
        "Hypothesis: the D227 generated-data posterior diagnostic can be extended to a longer bounded diagnostic and clarify the `pac` truth-coverage warning.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    sample_rows_out: list[dict[str, Any]] = []
    watched_out: list[dict[str, Any]] = []
    feasibility_rows: list[dict[str, Any]] = []
    result: dict[str, Any] = {
        "phase": "D228",
        "objective": "long generated-data posterior diagnostic for limited B16",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_convergence",
            "no_publication_grade_synthetic_validation",
            "no_final_bgs_truth",
            "no_committee_submission_readiness",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        required = [D110_RUNNER, D139A_SCRIPT, D183_SCRIPT, D196_RECOVERY, D198_RESULT, D213_MATRIX, D227_RESULT, D227_SAMPLE_SUMMARY]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D228_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING"
            result["missing"] = [rel(path) for path in missing]
            result["verdict_explanation"] = "Required D228 input artifacts are missing."
            return 1
        d227_result = load_json(D227_RESULT)
        d198_result = load_json(D198_RESULT)
        d213_rows = read_tsv(D213_MATRIX)
        d213_pass = bool(d213_rows) and all(row.get("classification") == "clean_replay_pass" for row in d213_rows)
        upstream_pass = d227_result.get("all_samples_diagnostic_pass") is True and d198_result.get("parity_pass") is True and d213_pass
        feasibility_rows.append(
            {
                "check": "upstream_d198_d213_d227_contract",
                "status": "PASS" if upstream_pass else "FAIL",
                "evidence": f"D227 pass={d227_result.get('all_samples_diagnostic_pass')}; D213 pass={d213_pass}",
                "claim_boundary": "long diagnostic only",
            }
        )
        if not upstream_pass:
            result["verdict"] = "D228_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING"
            result["verdict_explanation"] = "Upstream D198/D213/D227 contract is not accepted."
            return 1

        d139a = load_module(D139A_SCRIPT, "d228_d139a")
        d183 = load_module(D183_SCRIPT, "d228_d183")
        d110 = load_module(D110_RUNNER, "d228_d110")
        d91 = load_module(d139a.D91_RUNNER, "d228_d91_shims")
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        from emcwrap.tools import get_prior as get_emc_prior

        d227_samples = sample_by_seed(read_tsv(D227_SAMPLE_SUMMARY))
        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
        for sample in read_tsv(D196_RECOVERY):
            seed = int(sample["seed"])
            nobs = int(sample["nobs"])
            scale = float(sample["scale"])
            d227_row = d227_samples.get(seed)
            if d227_row is None:
                raise RuntimeError(f"missing D227 sample row for seed {seed}")
            starts = load_last_coords(ROOT / d227_row["backend_path"])
            npz_path = ROOT / sample["npz_path"]
            mod, _loaded, names, raw_full = d183.setup_model_for_sample(d139a, npz_path)
            raw_scale = scaled_truth_vector(raw_full, names, scale, shock_sigmas)
            _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
            wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
            target_truth = float(wrapper.target(wrapper.raw_to_coord(raw_scale)))
            continuation = run_continuation(wrapper, starts, seed)
            raw_chain, _series = wrapper.raw_chain_from_coord_chain(continuation.pop("coord_chain"))
            diagnostic_pass = (
                continuation["chain_shape"] == [N_STEPS, N_WALKERS, EXPECTED_NDIM]
                and continuation["all_log_prob_finite"] is True
                and 0.0 <= float(continuation["acceptance_fraction"]) <= 1.0
                and math.isfinite(target_truth)
            )
            sample_rows_out.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": scale,
                    "target_truth": target_truth,
                    "diagnostic_pass": diagnostic_pass,
                    "best_minus_truth_target": continuation["best_target"] - target_truth,
                    "best_minus_d227_best_target": continuation["best_target"] - float(d227_row["best_target"]),
                    **continuation,
                }
            )
            watched_out.extend(watched_rows(seed, nobs, names, raw_scale, raw_chain))
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        all_pass = bool(sample_rows_out) and all(row["diagnostic_pass"] for row in sample_rows_out)
        mean_accept = float(np.mean([float(row["acceptance_fraction"]) for row in sample_rows_out])) if sample_rows_out else math.nan
        worst_best_minus_truth = max(float(row["best_minus_truth_target"]) for row in sample_rows_out) if sample_rows_out else math.nan
        watched_finite_sd = [
            abs(float(row["median_minus_truth_sd_units"]))
            for row in watched_out
            if math.isfinite(float(row["median_minus_truth_sd_units"]))
        ]
        max_abs_sd_units = max(watched_finite_sd) if watched_finite_sd else math.nan
        truth_coverage = float(np.mean([1.0 if row["truth_inside_05_95"] else 0.0 for row in watched_out])) if watched_out else math.nan
        uncovered = [
            {"seed": row["seed"], "parameter": row["parameter"], "median_minus_truth_sd_units": row["median_minus_truth_sd_units"]}
            for row in watched_out
            if row["truth_inside_05_95"] is False
        ]
        if all_pass:
            verdict = "D228_LONG_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_PASS_VALIDATION_OPEN"
            explanation = (
                "All three generated-data continuations run for 256 additional steps from D227 with finite log probabilities and corrected acceptance fractions. "
                "D228 clarifies longer-run watched-parameter truth coverage, but still leaves committee validation open because this is a bounded diagnostic rather than a convergence or recovery protocol."
            )
            exit_code = 0
        else:
            verdict = "D228_LONG_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_BLOCKED"
            explanation = "At least one long generated-data continuation failed finite-chain or acceptance gates."
            exit_code = 1
        result.update(
            {
                "verdict": verdict,
                "committee_validation_status": "independent_synthetic_known_truth_validation_still_open",
                "verdict_explanation": explanation,
                "sample_count": len(sample_rows_out),
                "all_samples_diagnostic_pass": all_pass,
                "mean_acceptance_fraction": mean_accept,
                "worst_best_minus_truth_target": worst_best_minus_truth,
                "max_watched_abs_median_minus_truth_sd_units": max_abs_sd_units,
                "watched_truth_05_95_coverage_fraction": truth_coverage,
                "uncovered_watched_rows": uncovered,
                "artifacts": {
                    "sample_summary": rel(SAMPLE_TSV),
                    "watched_truth_coverage": rel(WATCHED_TSV),
                    "feasibility_matrix": rel(FEASIBILITY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d196_recovery_sha256": sha256(D196_RECOVERY),
                    "d198_result_sha256": sha256(D198_RESULT),
                    "d213_matrix_sha256": sha256(D213_MATRIX),
                    "d227_result_sha256": sha256(D227_RESULT),
                    "d227_sample_summary_sha256": sha256(D227_SAMPLE_SUMMARY),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D228_LONG_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_BLOCKED"
        result["committee_validation_status"] = "independent_synthetic_known_truth_validation_still_open"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
        return 1
    finally:
        write_tsv(
            SAMPLE_TSV,
            sample_rows_out,
            [
                "seed",
                "nobs",
                "scale",
                "target_truth",
                "diagnostic_pass",
                "best_minus_truth_target",
                "best_minus_d227_best_target",
                "backend_path",
                "seconds",
                "chain_shape",
                "finite_log_prob_count",
                "log_prob_count",
                "all_log_prob_finite",
                "accepted_moves",
                "proposal_denominator",
                "acceptance_fraction",
                "initial_best_target",
                "final_best_target",
                "best_target",
            ],
        )
        write_tsv(
            WATCHED_TSV,
            watched_out,
            [
                "seed",
                "nobs",
                "parameter",
                "truth_value",
                "pilot_q05",
                "pilot_median",
                "pilot_q95",
                "pilot_mean",
                "pilot_sd",
                "truth_inside_05_95",
                "median_minus_truth",
                "median_minus_truth_sd_units",
            ],
        )
        write_tsv(FEASIBILITY_TSV, feasibility_rows, ["check", "status", "evidence", "claim_boundary"])
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
