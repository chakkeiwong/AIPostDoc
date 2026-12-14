#!/usr/bin/env python3
"""D231 extended generated-data validation continuation for limited B16."""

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
D228 = BASE / "bgs_d228_limited_b16_long_generated_data_posterior_diagnostic_2026_06_30"
D230 = BASE / "bgs_d230_limited_b16_saved_chain_synthetic_validation_audit_2026_06_30"

D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D196_RECOVERY = D196 / "run/d196_recovery_summary.tsv"
D198_RESULT = D198 / "run/d198_scale_consistent_synthetic_truth_repair_result.json"
D213_MATRIX = D213 / "run/d213_clean_dynare_selected_point_matrix.tsv"
D228_RESULT = D228 / "run/d228_long_generated_data_posterior_diagnostic_result.json"
D228_SAMPLE_SUMMARY = D228 / "run/d228_sample_continuation_summary.tsv"
D230_RESULT = D230 / "run/d230_saved_chain_synthetic_validation_audit_result.json"

RESULT_JSON = RUN / "d231_extended_generated_data_validation_continuation_result.json"
SAMPLE_TSV = RUN / "d231_sample_continuation_summary.tsv"
WATCHED_TSV = RUN / "d231_watched_truth_coverage_diagnostics.tsv"
CHAIN_QUALITY_TSV = RUN / "d231_chain_quality_diagnostics.tsv"
VALIDATION_STATUS_TSV = RUN / "d231_validation_status.tsv"
FEASIBILITY_TSV = RUN / "d231_feasibility_matrix.tsv"
PHASE_RESULT = PKG / "d231_phase_result.md"
GAP_LEDGER = PKG / "d231_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d231.md"
NODE_CARD = NODE_DIR / "d231_node_001_extended_generated_data_validation_continuation.md"
COMMITTEE_PACKET = PKG / "committee_synthetic_validation_extended_continuation.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
N_STEPS = 512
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


def split_rhat(samples: np.ndarray) -> float:
    arr = np.asarray(samples, dtype=float)
    if arr.ndim != 2:
        return math.nan
    n_steps, n_walkers = arr.shape
    half_steps = n_steps // 2
    half_walkers = n_walkers // 2
    if half_steps < 8 or half_walkers < 2:
        return math.nan
    blocks = [
        arr[:half_steps, :half_walkers].reshape(-1),
        arr[:half_steps, half_walkers:].reshape(-1),
        arr[half_steps:, :half_walkers].reshape(-1),
        arr[half_steps:, half_walkers:].reshape(-1),
    ]
    n = min(block.size for block in blocks)
    if n < 8:
        return math.nan
    blocks = [block[:n] for block in blocks]
    means = np.asarray([np.mean(block) for block in blocks], dtype=float)
    variances = np.asarray([np.var(block, ddof=1) for block in blocks], dtype=float)
    within = float(np.mean(variances))
    between = float(n * np.var(means, ddof=1))
    if within <= 0 or not math.isfinite(within):
        return math.nan
    var_hat = ((n - 1) / n) * within + between / n
    return float(math.sqrt(max(var_hat / within, 0.0)))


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
    backend_path = OUTPUT / f"d231_seed{seed}_{N_WALKERS}w{N_STEPS}_from_d228.h5"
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


def chain_quality_rows(seed: int, names: list[str], raw_chain: np.ndarray, watched_by_key: dict[tuple[int, str], dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for name in WATCHED_PARAMS:
        if name not in names:
            continue
        idx = names.index(name)
        vals = raw_chain[:, :, idx]
        flat = vals.reshape(-1)
        early = vals[: vals.shape[0] // 2, :].reshape(-1)
        late = vals[vals.shape[0] // 2 :, :].reshape(-1)
        sd = float(np.nanstd(flat))
        drift = float(np.nanmedian(late) - np.nanmedian(early))
        drift_sd = drift / sd if sd > 0 and math.isfinite(sd) else math.nan
        rhat = split_rhat(vals)
        watched = watched_by_key.get((seed, name), {})
        truth_inside = watched.get("truth_inside_05_95", "")
        status_bits = []
        if math.isfinite(rhat) and rhat > 1.1:
            status_bits.append("rhat_gt_1p1")
        if math.isfinite(drift_sd) and abs(drift_sd) > 0.5:
            status_bits.append("early_late_drift_gt_0p5sd")
        if watched and truth_inside is False:
            status_bits.append("truth_outside_05_95")
        rows.append(
            {
                "seed": seed,
                "parameter": name,
                "status": "pass_saved_chain_local_checks" if not status_bits else ";".join(status_bits),
                "rhat": rhat,
                "early_late_median_drift": drift,
                "early_late_median_drift_sd_units": drift_sd,
                "truth_inside_05_95": truth_inside,
            }
        )
    return rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D231 Phase Result: Extended Generated-Data Validation Continuation\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D231 is a bounded validation-continuation rung. It does not claim final BGS truth, final-candidate selection, exact OBC validation, official effect-size validation, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D231 Gap Ledger Update\n\n"
        f"Independent synthetic-data/known-truth blocker remains `{result.get('committee_validation_status', 'open')}`.\n\n"
        f"D231 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D231\n\n"
        f"D231 verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D231 Node 001: Extended Generated-Data Validation Continuation\n\n"
        "Hypothesis: extending the D228 generated-data posterior diagnostics can close or sharply classify the limited-B16 independent synthetic-data/known-truth blocker.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )
    COMMITTEE_PACKET.write_text(
        "# Committee Synthetic Validation Extended Continuation\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "This packet is limited to the limited-B16 generated-data validation lane. It does not validate the full BGS paper model, exact OBC counterfactual paths, or official QE/CBL effect sizes.\n",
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
    chain_quality_out: list[dict[str, Any]] = []
    validation_status_rows: list[dict[str, Any]] = []
    feasibility_rows: list[dict[str, Any]] = []
    result: dict[str, Any] = {
        "phase": "D231",
        "objective": "extended generated-data validation continuation for limited B16",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_committee_submission_readiness",
            "no_final_candidate_selection",
            "no_full_amplitude_synthetic_validation",
            "no_exact_obc_validation",
            "no_official_effect_size_validation",
            "no_publication_grade_synthetic_validation",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        required = [D110_RUNNER, D139A_SCRIPT, D183_SCRIPT, D196_RECOVERY, D198_RESULT, D213_MATRIX, D228_RESULT, D228_SAMPLE_SUMMARY, D230_RESULT]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D231_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
            result["missing"] = [rel(path) for path in missing]
            result["verdict_explanation"] = "Required D231 input artifacts are missing."
            return 1
        d228_result = load_json(D228_RESULT)
        d230_result = load_json(D230_RESULT)
        d198_result = load_json(D198_RESULT)
        d213_rows = read_tsv(D213_MATRIX)
        d213_pass = bool(d213_rows) and all(row.get("classification") == "clean_replay_pass" for row in d213_rows)
        upstream_pass = (
            d228_result.get("all_samples_diagnostic_pass") is True
            and d230_result.get("verdict") == "D230_SAVED_CHAIN_AUDIT_PASS_VALIDATION_BLOCKER_OPEN"
            and d198_result.get("parity_pass") is True
            and d213_pass
        )
        feasibility_rows.append(
            {
                "check": "upstream_d198_d213_d228_d230_contract",
                "status": "PASS" if upstream_pass else "FAIL",
                "evidence": f"D228 pass={d228_result.get('all_samples_diagnostic_pass')}; D230={d230_result.get('verdict')}; D213 pass={d213_pass}",
                "claim_boundary": "limited-B16 validation continuation only",
            }
        )
        if not upstream_pass:
            result["verdict"] = "D231_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
            result["verdict_explanation"] = "Upstream D198/D213/D228/D230 contract is not accepted."
            return 1

        d139a = load_module(D139A_SCRIPT, "d231_d139a")
        d183 = load_module(D183_SCRIPT, "d231_d183")
        d110 = load_module(D110_RUNNER, "d231_d110")
        d91 = load_module(d139a.D91_RUNNER, "d231_d91_shims")
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        from emcwrap.tools import get_prior as get_emc_prior

        d228_samples = sample_by_seed(read_tsv(D228_SAMPLE_SUMMARY))
        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
        for sample in read_tsv(D196_RECOVERY):
            seed = int(sample["seed"])
            nobs = int(sample["nobs"])
            scale = float(sample["scale"])
            d228_row = d228_samples.get(seed)
            if d228_row is None:
                raise RuntimeError(f"missing D228 sample row for seed {seed}")
            starts = load_last_coords(ROOT / d228_row["backend_path"])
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
                    "best_minus_d228_best_target": continuation["best_target"] - float(d228_row["best_target"]),
                    **continuation,
                }
            )
            new_watched = watched_rows(seed, nobs, names, raw_scale, raw_chain)
            watched_out.extend(new_watched)
            watched_by_key = {(int(row["seed"]), str(row["parameter"])): row for row in new_watched}
            chain_quality_out.extend(chain_quality_rows(seed, names, raw_chain, watched_by_key))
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
        rhat_fail_rows = [row for row in chain_quality_out if "rhat_gt_1p1" in str(row.get("status", ""))]
        drift_fail_rows = [row for row in chain_quality_out if "early_late_drift_gt_0p5sd" in str(row.get("status", ""))]
        max_rhat = max([float(row["rhat"]) for row in chain_quality_out if math.isfinite(float(row["rhat"]))], default=math.nan)
        max_abs_drift = max([abs(float(row["early_late_median_drift_sd_units"])) for row in chain_quality_out if math.isfinite(float(row["early_late_median_drift_sd_units"]))], default=math.nan)
        for row in watched_out:
            related = [cq for cq in chain_quality_out if cq.get("seed") == row["seed"] and cq.get("parameter") == row["parameter"]]
            cq = related[0] if related else {}
            fail_bits = []
            if row["truth_inside_05_95"] is False:
                fail_bits.append("truth_outside_05_95")
            if "rhat_gt_1p1" in str(cq.get("status", "")):
                fail_bits.append("rhat_gt_1p1")
            if "early_late_drift_gt_0p5sd" in str(cq.get("status", "")):
                fail_bits.append("early_late_drift_gt_0p5sd")
            validation_status_rows.append(
                {
                    "seed": row["seed"],
                    "parameter": row["parameter"],
                    "truth_inside_05_95": row["truth_inside_05_95"],
                    "median_minus_truth_sd_units": row["median_minus_truth_sd_units"],
                    "rhat": cq.get("rhat", ""),
                    "early_late_median_drift_sd_units": cq.get("early_late_median_drift_sd_units", ""),
                    "validation_status": "pass_limited_validation_local_checks" if not fail_bits else "fail_" + "_and_".join(fail_bits),
                }
            )
        limited_validation_candidate = (
            all_pass
            and not uncovered
            and not rhat_fail_rows
            and not drift_fail_rows
            and math.isfinite(worst_best_minus_truth)
            and worst_best_minus_truth <= 1.0
        )
        if limited_validation_candidate:
            verdict = "D231_EXTENDED_GENERATED_DATA_CONTINUATION_LIMITED_VALIDATION_CANDIDATE"
            explanation = (
                "All three generated-data continuations pass finite runtime and declared limited-validation candidate gates. This only nominates limited-B16 validation; it does not validate the full BGS model."
            )
            exit_code = 0
        elif all_pass:
            verdict = "D231_EXTENDED_GENERATED_DATA_CONTINUATION_PASS_VALIDATION_BLOCKER_OPEN"
            explanation = (
                "All three generated-data continuations run with finite log probabilities, but the limited-B16 known-truth validation blocker remains open. "
                f"Uncovered watched rows={len(uncovered)}, R-hat rows above 1.1={len(rhat_fail_rows)}, drift rows above 0.5 sd={len(drift_fail_rows)}, "
                f"and worst best-minus-truth target gap is about {worst_best_minus_truth:.4g}."
            )
            exit_code = 0
        else:
            verdict = "D231_RUNTIME_BLOCKED"
            explanation = "At least one extended generated-data continuation failed finite-chain or acceptance gates."
            exit_code = 1
        result.update(
            {
                "verdict": verdict,
                "committee_validation_status": "limited_b16_validation_candidate_only" if limited_validation_candidate else "independent_synthetic_known_truth_validation_still_open",
                "verdict_explanation": explanation,
                "sample_count": len(sample_rows_out),
                "all_samples_diagnostic_pass": all_pass,
                "mean_acceptance_fraction": mean_accept,
                "worst_best_minus_truth_target": worst_best_minus_truth,
                "max_watched_abs_median_minus_truth_sd_units": max_abs_sd_units,
                "max_watched_split_rhat": max_rhat,
                "max_abs_early_late_median_drift_sd_units": max_abs_drift,
                "watched_truth_05_95_coverage_fraction": truth_coverage,
                "uncovered_watched_rows": uncovered,
                "rhat_fail_row_count": len(rhat_fail_rows),
                "drift_fail_row_count": len(drift_fail_rows),
                "artifacts": {
                    "sample_summary": rel(SAMPLE_TSV),
                    "watched_truth_coverage": rel(WATCHED_TSV),
                    "chain_quality_diagnostics": rel(CHAIN_QUALITY_TSV),
                    "validation_status": rel(VALIDATION_STATUS_TSV),
                    "feasibility_matrix": rel(FEASIBILITY_TSV),
                    "committee_packet": rel(COMMITTEE_PACKET),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d196_recovery_sha256": sha256(D196_RECOVERY),
                    "d198_result_sha256": sha256(D198_RESULT),
                    "d213_matrix_sha256": sha256(D213_MATRIX),
                    "d228_result_sha256": sha256(D228_RESULT),
                    "d228_sample_summary_sha256": sha256(D228_SAMPLE_SUMMARY),
                    "d230_result_sha256": sha256(D230_RESULT),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D231_RUNTIME_BLOCKED"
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
                "best_minus_d228_best_target",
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
            CHAIN_QUALITY_TSV,
            chain_quality_out,
            [
                "seed",
                "parameter",
                "status",
                "rhat",
                "early_late_median_drift",
                "early_late_median_drift_sd_units",
                "truth_inside_05_95",
            ],
        )
        write_tsv(
            VALIDATION_STATUS_TSV,
            validation_status_rows,
            [
                "seed",
                "parameter",
                "truth_inside_05_95",
                "median_minus_truth_sd_units",
                "rhat",
                "early_late_median_drift_sd_units",
                "validation_status",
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
