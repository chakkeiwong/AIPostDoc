#!/usr/bin/env python3
"""D225 multi-sample generated-data posterior-mechanics ladder.

Bounded mechanics only: no posterior convergence or committee validation claim.
"""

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

D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D196_RECOVERY = D196 / "run/d196_recovery_summary.tsv"
D198_RESULT = D198 / "run/d198_scale_consistent_synthetic_truth_repair_result.json"
D198_POINTS = D198 / "run/d198_point_evaluations.tsv"
D213_RESULT = D213 / "run/d213_clean_dynare_selected_point_harness_result.json"
D213_MATRIX = D213 / "run/d213_clean_dynare_selected_point_matrix.tsv"

RESULT_JSON = RUN / "d225_multi_sample_generated_data_posterior_ladder_result.json"
SAMPLE_TSV = RUN / "d225_sample_mechanics_summary.tsv"
FEASIBILITY_TSV = RUN / "d225_feasibility_matrix.tsv"
PHASE_RESULT = PKG / "d225_phase_result.md"
GAP_LEDGER = PKG / "d225_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d225.md"
NODE_CARD = NODE_DIR / "d225_node_001_multi_sample_generated_data_ladder.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
N_STEPS = 16
START_RADIUS = 0.03
START_SEED_BASE = 22500
MAX_START_ATTEMPTS = N_WALKERS * 120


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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


def d198_scale_row(seed: int) -> dict[str, str]:
    rows = [row for row in read_tsv(D198_POINTS) if int(row["seed"]) == seed and row["point"] == "scale_consistent_truth"]
    if len(rows) != 1:
        raise RuntimeError(f"expected one D198 scale-consistent row for seed {seed}, got {len(rows)}")
    return rows[0]


def d213_summary() -> dict[str, Any]:
    result = load_json(D213_RESULT)
    matrix = read_tsv(D213_MATRIX)
    residual_key = "abs_direct_minus_pydsge_likelihood"
    pass_count = sum(1 for row in matrix if row.get("classification") == "clean_replay_pass")
    residuals = [
        float(row[residual_key])
        for row in matrix
        if row.get(residual_key) not in {"", None} and math.isfinite(float(row[residual_key]))
    ]
    return {
        "verdict": result.get("verdict", ""),
        "pass_count": pass_count,
        "row_count": len(matrix),
        "all_rows_pass": pass_count == len(matrix) and len(matrix) > 0,
        "worst_abs_residual": max(residuals) if residuals else math.inf,
    }


def finite_starts(wrapper: Any, center: np.ndarray, seed: int) -> tuple[np.ndarray, int]:
    rng = np.random.default_rng(seed)
    starts: list[np.ndarray] = []
    attempts = 0
    while len(starts) < N_WALKERS and attempts < MAX_START_ATTEMPTS:
        attempts += 1
        draw = np.asarray(center, dtype=float) + rng.normal(0.0, START_RADIUS, size=len(center))
        raw, _meta = wrapper.coord_to_raw(draw)
        if raw is None:
            continue
        raw_lprob = float(wrapper.mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        target = raw_lprob + float(wrapper.log_jacobian(draw)) if math.isfinite(raw_lprob) else raw_lprob
        if math.isfinite(target):
            starts.append(draw)
    return np.asarray(starts, dtype=float), attempts


def run_mechanics(wrapper: Any, starts: np.ndarray, seed: int) -> dict[str, Any]:
    import emcee
    import emcwrap as ew

    OUTPUT.mkdir(parents=True, exist_ok=True)
    backend_path = OUTPUT / f"d225_seed{seed}_{N_WALKERS}w{N_STEPS}.h5"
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
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
        chain = np.asarray(handle["mcmc/chain"])
    accepted_moves = int(np.sum(accepted))
    proposal_denominator = max((int(log_prob.shape[0]) - 1) * int(log_prob.shape[1]), 1)
    return {
        "backend_path": rel(backend_path),
        "seconds": round(seconds, 6),
        "chain_shape": list(chain.shape),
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


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D225 Phase Result: Multi-Sample Generated-Data Posterior Ladder\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D225 is a bounded multi-sample posterior-mechanics ladder. It does not claim posterior convergence, publication-grade synthetic validation, final BGS truth, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D225 Gap Ledger Update\n\n"
        f"Independent synthetic-data/known-truth blocker remains `{result.get('committee_validation_status', 'open')}`.\n\n"
        f"D225 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D225\n\n"
        f"D225 verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D225 Node 001: Multi-Sample Generated-Data Posterior Mechanics\n\n"
        "Hypothesis: the generated-data posterior mechanics route that passed D224 on one sample also runs across all three accepted-amplitude synthetic samples.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    sample_rows: list[dict[str, Any]] = []
    feasibility_rows: list[dict[str, Any]] = []
    result: dict[str, Any] = {
        "phase": "D225",
        "objective": "multi-sample generated-data posterior-mechanics ladder for limited B16",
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
        required = [D110_RUNNER, D139A_SCRIPT, D183_SCRIPT, D196_RECOVERY, D198_RESULT, D198_POINTS, D213_RESULT, D213_MATRIX]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D225_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING"
            result["missing"] = [rel(path) for path in missing]
            result["verdict_explanation"] = "Required D225 inputs are missing."
            return 1
        d198 = load_json(D198_RESULT)
        d213 = d213_summary()
        upstream_pass = (
            d198.get("parity_pass") is True
            and int(d198.get("d196_local_beats_scale_truth_count", -1)) == 0
            and int(d198.get("d197_endpoint_beats_scale_truth_count", -1)) == 0
            and d213["all_rows_pass"] is True
        )
        feasibility_rows.append(
            {
                "check": "upstream_d198_d213_contract",
                "status": "PASS" if upstream_pass else "FAIL",
                "evidence": f"D198 parity={d198.get('parity_pass')}; D213={d213['pass_count']}/{d213['row_count']}; worst residual={d213['worst_abs_residual']}",
                "claim_boundary": "bridge readiness only",
            }
        )
        if not upstream_pass:
            result["verdict"] = "D225_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING"
            result["verdict_explanation"] = "The upstream bridge contract is not accepted."
            return 1

        d139a = load_module(D139A_SCRIPT, "d225_d139a")
        d183 = load_module(D183_SCRIPT, "d225_d183")
        d110 = load_module(D110_RUNNER, "d225_d110")
        # D224 reaches emcwrap through D183 setup after the compatibility
        # shims are installed.  D225 imports emcwrap directly, so install the
        # same shims before that import.
        d91 = load_module(d139a.D91_RUNNER, "d225_d91_shims")
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        from emcwrap.tools import get_prior as get_emc_prior

        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
        for sample in read_tsv(D196_RECOVERY):
            seed = int(sample["seed"])
            nobs = int(sample["nobs"])
            scale = float(sample["scale"])
            npz_path = ROOT / sample["npz_path"]
            mod, _loaded, names, raw_full = d183.setup_model_for_sample(d139a, npz_path)
            raw_scale = scaled_truth_vector(raw_full, names, scale, shock_sigmas)
            ev_scale = d183.evaluate(mod, raw_scale)
            d198_row = d198_scale_row(seed)
            truth_replay_pass = (
                ev_scale["finite"]
                and abs(float(d198_row["lprob"]) - float(ev_scale["lprob"])) < 1e-6
                and abs(float(d198_row["llike"]) - float(ev_scale["llike"])) < 1e-6
            )
            _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
            wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
            coord_truth = wrapper.raw_to_coord(raw_scale)
            raw_back, meta = wrapper.coord_to_raw(coord_truth)
            transform_pass = (
                raw_back is not None
                and meta.get("status") == "OK"
                and np.all(np.isfinite(coord_truth))
                and np.max(np.abs(raw_back - raw_scale)) < 1e-8
            )
            target_truth = float(wrapper.target(coord_truth)) if transform_pass else math.nan
            starts, attempts = finite_starts(wrapper, coord_truth, START_SEED_BASE + seed)
            start_pass = len(starts) == N_WALKERS
            mechanics = run_mechanics(wrapper, starts, seed) if start_pass else {
                "backend_path": "",
                "seconds": math.nan,
                "chain_shape": [],
                "finite_log_prob_count": 0,
                "log_prob_count": 0,
                "all_log_prob_finite": False,
                "accepted_moves": 0,
                "proposal_denominator": 0,
                "acceptance_fraction": math.nan,
                "initial_best_target": math.nan,
                "final_best_target": math.nan,
                "best_target": math.nan,
            }
            mechanics_pass = (
                start_pass
                and mechanics["chain_shape"] == [N_STEPS, N_WALKERS, EXPECTED_NDIM]
                and mechanics["all_log_prob_finite"] is True
                and math.isfinite(float(mechanics["acceptance_fraction"]))
            )
            sample_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": scale,
                    "truth_lprob": ev_scale["lprob"],
                    "truth_llike": ev_scale["llike"],
                    "target_truth": target_truth,
                    "truth_replay_pass": truth_replay_pass,
                    "transform_pass": transform_pass,
                    "finite_starts": len(starts),
                    "start_attempts": attempts,
                    "start_pass": start_pass,
                    "mechanics_pass": mechanics_pass,
                    "best_minus_truth_target": mechanics["best_target"] - target_truth if math.isfinite(mechanics["best_target"]) and math.isfinite(target_truth) else math.nan,
                    **mechanics,
                }
            )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        all_pass = bool(sample_rows) and all(row["truth_replay_pass"] and row["transform_pass"] and row["start_pass"] and row["mechanics_pass"] for row in sample_rows)
        worst_best_minus_truth = max(float(row["best_minus_truth_target"]) for row in sample_rows if math.isfinite(float(row["best_minus_truth_target"]))) if sample_rows else math.nan
        mean_acceptance = float(np.mean([float(row["acceptance_fraction"]) for row in sample_rows])) if sample_rows else math.nan
        if all_pass:
            verdict = "D225_MULTI_SAMPLE_GENERATED_DATA_POSTERIOR_MECHANICS_PASS_VALIDATION_OPEN"
            explanation = (
                "All three accepted-amplitude synthetic samples replay finitely at the scale-consistent truth, map into the transformed-coordinate posterior geometry, "
                "construct 64 finite starts, and complete the tiny 64-walker by 16-step DIME mechanics rung with finite log probabilities. "
                "This supports multi-sample mechanics readiness for a later reviewed generated-data posterior/equivalent validation ladder, but it remains far below posterior convergence or committee validation."
            )
            exit_code = 0
        else:
            verdict = "D225_MULTI_SAMPLE_GENERATED_DATA_POSTERIOR_MECHANICS_BLOCKED"
            explanation = "At least one accepted-amplitude synthetic sample failed truth replay, transform, finite-start, or finite-chain mechanics gates."
            exit_code = 1
        result.update(
            {
                "verdict": verdict,
                "committee_validation_status": "independent_synthetic_known_truth_validation_still_open",
                "verdict_explanation": explanation,
                "sample_count": len(sample_rows),
                "all_samples_mechanics_pass": all_pass,
                "worst_best_minus_truth_target": worst_best_minus_truth,
                "mean_acceptance_fraction": mean_acceptance,
                "d213_summary": d213,
                "artifacts": {
                    "sample_summary": rel(SAMPLE_TSV),
                    "feasibility_matrix": rel(FEASIBILITY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d196_recovery_sha256": sha256(D196_RECOVERY),
                    "d198_result_sha256": sha256(D198_RESULT),
                    "d198_points_sha256": sha256(D198_POINTS),
                    "d213_result_sha256": sha256(D213_RESULT),
                    "d213_matrix_sha256": sha256(D213_MATRIX),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D225_MULTI_SAMPLE_GENERATED_DATA_POSTERIOR_MECHANICS_BLOCKED"
        result["committee_validation_status"] = "independent_synthetic_known_truth_validation_still_open"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-60:]
        return 1
    finally:
        write_tsv(
            SAMPLE_TSV,
            sample_rows,
            [
                "seed",
                "nobs",
                "scale",
                "truth_lprob",
                "truth_llike",
                "target_truth",
                "truth_replay_pass",
                "transform_pass",
                "finite_starts",
                "start_attempts",
                "start_pass",
                "mechanics_pass",
                "best_minus_truth_target",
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
        write_tsv(FEASIBILITY_TSV, feasibility_rows, ["check", "status", "evidence", "claim_boundary"])
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
