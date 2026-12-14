#!/usr/bin/env python3
"""D224 limited-B16 generated-data posterior/equivalent preflight.

This is a bounded mechanics and feasibility diagnostic.  It does not claim
posterior convergence, publication-grade known-truth validation, final BGS truth,
or committee readiness.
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
LOCAL = PKG / "local_inputs"
OUTPUT = RUN / "output"
NODE_DIR = PKG / "node_cards"

D110 = BASE / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D196 = BASE / "bgs_d196_measurement_error_consistent_corrected_synthetic_recovery_2026_06_29"
D197 = BASE / "bgs_d197_recovery_surface_source_profile_2026_06_29"
D198 = BASE / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"
D213 = BASE / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29"
D221 = BASE / "bgs_d221_limited_b16_posterior_interpretation_packet_2026_06_29"
D222 = BASE / "bgs_d222_append_only_equivalence_defense_for_limited_b16_posterior_2026_06_29"
D223 = BASE / "bgs_d223_limited_b16_known_truth_validation_after_posterior_gate_2026_06_29"

D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D197_SCRIPT = D197 / "run/d197_recovery_surface_source_profile.py"
D196_RECOVERY = D196 / "run/d196_recovery_summary.tsv"
D198_RESULT = D198 / "run/d198_scale_consistent_synthetic_truth_repair_result.json"
D198_POINTS = D198 / "run/d198_point_evaluations.tsv"
D213_RESULT = D213 / "run/d213_clean_dynare_selected_point_harness_result.json"
D213_MATRIX = D213 / "run/d213_clean_dynare_selected_point_matrix.tsv"
D221_RESULT = D221 / "d221_phase_result.md"
D222_RESULT = D222 / "d222_phase_result.md"
D223_RESULT = D223 / "d223_phase_result.md"

RESULT_JSON = RUN / "d224_generated_data_posterior_equivalent_preflight_result.json"
FEASIBILITY_TSV = RUN / "d224_feasibility_matrix.tsv"
MECHANICS_TSV = RUN / "d224_posterior_mechanics_summary.tsv"
PHASE_RESULT = PKG / "d224_phase_result.md"
GAP_LEDGER = PKG / "d224_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d224.md"
NODE_CARD = NODE_DIR / "d224_node_001_generated_data_posterior_preflight.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
N_STEPS = 16
START_RADIUS = 0.03
START_SEED = 22401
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


def finite_bool(value: float) -> bool:
    return bool(math.isfinite(float(value)))


def scaled_truth_vector(raw_full: np.ndarray, names: list[str], scale: float, shock_sigmas: list[str]) -> np.ndarray:
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            idx = names.index(name)
            out[idx] = max(float(raw_full[idx]) * scale, 1e-8)
    return out


def point_from_d198(seed: int, point: str) -> dict[str, str]:
    rows = [row for row in read_tsv(D198_POINTS) if int(row["seed"]) == seed and row["point"] == point]
    if len(rows) != 1:
        raise RuntimeError(f"expected one D198 row for seed={seed} point={point}, got {len(rows)}")
    return rows[0]


def d213_pass_summary() -> dict[str, Any]:
    result = load_json(D213_RESULT)
    matrix = read_tsv(D213_MATRIX)
    pass_count = sum(1 for row in matrix if row.get("classification") == "clean_replay_pass")
    total = len(matrix)
    residual_key = (
        "abs_direct_minus_pydsge_likelihood"
        if matrix and "abs_direct_minus_pydsge_likelihood" in matrix[0]
        else "pydsge_resid"
    )
    residuals = [
        abs(float(row[residual_key]))
        for row in matrix
        if row.get(residual_key) not in {"", None} and math.isfinite(float(row[residual_key]))
    ]
    return {
        "verdict": result.get("verdict", ""),
        "pass_count": pass_count,
        "row_count": total,
        "all_rows_pass": pass_count == total and total > 0,
        "residual_key": residual_key,
        "worst_abs_pydsge_resid": max(residuals) if residuals else math.inf,
    }


def finite_starts(wrapper: Any, center: np.ndarray) -> tuple[np.ndarray, list[dict[str, Any]]]:
    rng = np.random.default_rng(START_SEED)
    starts: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    attempts = 0
    while len(starts) < N_WALKERS and attempts < MAX_START_ATTEMPTS:
        attempts += 1
        draw = np.asarray(center, dtype=float) + rng.normal(0.0, START_RADIUS, size=len(center))
        raw, meta = wrapper.coord_to_raw(draw)
        if raw is None:
            target = -math.inf
            raw_lprob = math.nan
            jac = math.nan
            finite = False
        else:
            raw_lprob = float(wrapper.mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
            jac = float(wrapper.log_jacobian(draw))
            target = raw_lprob + jac if math.isfinite(raw_lprob) else raw_lprob
            finite = bool(math.isfinite(target))
        row = {
            "attempt": attempts,
            "accepted_index": len(starts) if finite else "",
            "finite": finite,
            "status": meta.get("status", "UNKNOWN"),
            "raw_lprob": raw_lprob,
            "log_jacobian": jac,
            "target": target,
            "distance_from_truth_coord": float(np.linalg.norm(draw - center)),
        }
        rows.append(row)
        if finite:
            starts.append(draw)
    return np.asarray(starts, dtype=float), rows


def run_mechanics(wrapper: Any, starts: np.ndarray) -> dict[str, Any]:
    import emcee
    import emcwrap as ew

    OUTPUT.mkdir(parents=True, exist_ok=True)
    backend_path = OUTPUT / f"d224_generated_data_truth_center_{N_WALKERS}w{N_STEPS}.h5"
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
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    finite_log_prob = np.isfinite(log_prob)
    accepted_moves = int(np.sum(accepted))
    proposal_denominator = max((int(log_prob.shape[0]) - 1) * int(log_prob.shape[1]), 1)
    return {
        "backend_path": rel(backend_path),
        "seconds": seconds,
        "chain_shape": list(chain.shape),
        "log_prob_shape": list(log_prob.shape),
        "finite_log_prob_count": int(finite_log_prob.sum()),
        "log_prob_count": int(log_prob.size),
        "all_log_prob_finite": bool(finite_log_prob.all()),
        "accepted_moves": accepted_moves,
        "proposal_denominator": proposal_denominator,
        "acceptance_fraction": float(accepted_moves / proposal_denominator),
        "initial_best_target": float(np.nanmax(log_prob[0, :])) if log_prob.shape[0] else math.nan,
        "final_best_target": float(np.nanmax(log_prob[-1, :])) if log_prob.shape[0] else math.nan,
        "best_target": float(np.nanmax(log_prob)) if log_prob.size else math.nan,
    }


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    validation_status = result.get("committee_validation_status", "UNKNOWN")
    PHASE_RESULT.write_text(
        "# D224 Phase Result: Limited-B16 Generated-Data Posterior/Equivalent Preflight\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"Committee validation status: `{validation_status}`\n\n"
        f"{explanation}\n\n"
        "D224 is a generated-data posterior-mechanics feasibility preflight. It does not close publication-grade synthetic known-truth validation, final-candidate posterior validation, final BGS truth, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D224 Gap Ledger Update\n\n"
        f"Independent synthetic-data/known-truth blocker: `{validation_status}`.\n\n"
        f"D224 verdict: `{verdict}`.\n\n"
        "If D224 passes, the next blocker is no longer basic generated-data posterior-route feasibility; it is a reviewed generated-data posterior/equivalent validation ladder across the declared sample set and final candidate scope.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D224\n\n"
        f"D224 verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "Plain-language implication: this phase can show whether the generated-data posterior route is runnable for limited B16. It cannot by itself say the BGS model is validated.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D224 Node 001: Generated-Data Posterior Route Feasibility\n\n"
        "Hypothesis: after D198/D213, the limited-B16 generated-data known-truth blocker can move from selected-point likelihood checks to a posterior-mechanics validation route.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    feasibility_rows: list[dict[str, Any]] = []
    mechanics_rows: list[dict[str, Any]] = []
    result: dict[str, Any] = {
        "phase": "D224",
        "objective": "limited-B16 generated-data posterior/equivalent validation preflight",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_convergence",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_source_yaml_data_model_edit",
            "no_shock_extraction_or_counterfactual",
        ],
    }

    try:
        required = [
            D110_RUNNER,
            D139A_SCRIPT,
            D183_SCRIPT,
            D197_SCRIPT,
            D196_RECOVERY,
            D198_RESULT,
            D198_POINTS,
            D213_RESULT,
            D213_MATRIX,
            D221_RESULT,
            D222_RESULT,
            D223_RESULT,
        ]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D224_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING"
            result["missing"] = [rel(path) for path in missing]
            result["verdict_explanation"] = "Required upstream artifacts are missing; D224 cannot distinguish runtime infeasibility from missing evidence."
            return 1

        d198_result = load_json(D198_RESULT)
        d213_summary = d213_pass_summary()
        d223_text = D223_RESULT.read_text(encoding="utf-8", errors="replace")
        upstream_pass = (
            d198_result.get("parity_pass") is True
            and int(d198_result.get("d196_local_beats_scale_truth_count", -1)) == 0
            and int(d198_result.get("d197_endpoint_beats_scale_truth_count", -1)) == 0
            and d213_summary["all_rows_pass"] is True
            and "TARGET_CLASS_TRANSFER_REJECTED" in d223_text
        )
        feasibility_rows.append(
            {
                "check": "upstream_target_class_guard_and_selected_point_bridge",
                "status": "PASS" if upstream_pass else "FAIL",
                "evidence": f"D198 parity={d198_result.get('parity_pass')}; D213 pass={d213_summary['pass_count']}/{d213_summary['row_count']}; D223 target-class guard present={'TARGET_CLASS_TRANSFER_REJECTED' in d223_text}",
                "claim_boundary": "selected-point bridge plus target-class guard, not validation closure",
            }
        )
        if not upstream_pass:
            result["verdict"] = "D224_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING"
            result["verdict_explanation"] = "The upstream D198/D213/D223 evidence contract is not in the expected accepted-but-open state."
            return 1

        d139a = load_module(D139A_SCRIPT, "d224_d139a_bridge")
        d183 = load_module(D183_SCRIPT, "d224_d183_bridge")
        d197 = load_module(D197_SCRIPT, "d224_d197_bridge")
        d110 = load_module(D110_RUNNER, "d224_d110_bridge")

        # Use the first D196 accepted-amplitude sample as a bounded mechanics
        # preflight.  This keeps D224 diagnostic rather than a hidden MCMC run.
        samples = read_tsv(D196_RECOVERY)
        if not samples:
            raise RuntimeError("D196 recovery summary has no samples")
        sample = samples[0]
        seed = int(sample["seed"])
        nobs = int(sample["nobs"])
        scale = float(sample["scale"])
        npz_path = ROOT / sample["npz_path"]
        if not npz_path.exists():
            raise RuntimeError(f"missing synthetic npz sample {npz_path}")

        mod, _loaded, names, raw_full = d183.setup_model_for_sample(d139a, npz_path)
        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
        raw_scale = scaled_truth_vector(raw_full, names, scale, shock_sigmas)
        ev_scale = d183.evaluate(mod, raw_scale)
        scale_row = point_from_d198(seed, "scale_consistent_truth")
        scale_consistent = (
            ev_scale["finite"]
            and abs(float(scale_row["lprob"]) - float(ev_scale["lprob"])) < 1e-6
            and abs(float(scale_row["llike"]) - float(ev_scale["llike"])) < 1e-6
        )
        feasibility_rows.append(
            {
                "check": "scale_consistent_truth_replay_in_pydsge",
                "status": "PASS" if scale_consistent else "FAIL",
                "evidence": f"seed={seed}; nobs={nobs}; lprob={ev_scale['lprob']}; llike={ev_scale['llike']}",
                "claim_boundary": "generated-data truth finite, not posterior validation",
            }
        )
        if not scale_consistent:
            result["verdict"] = "D224_GENERATED_DATA_POSTERIOR_ROUTE_BLOCKED_WITH_EXACT_RUNTIME_REASON"
            result["verdict_explanation"] = "The D198 scale-consistent truth could not be replayed consistently in pydsge, so posterior mechanics would test the wrong target."
            return 1

        from emcwrap.tools import get_prior as get_emc_prior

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
        target_truth = float(wrapper.target(coord_truth)) if transform_pass else -math.inf
        feasibility_rows.append(
            {
                "check": "transformed_coordinate_truth_mapping",
                "status": "PASS" if transform_pass and math.isfinite(target_truth) else "FAIL",
                "evidence": f"coord_dim={len(coord_truth)}; target_truth={target_truth}; meta={meta}",
                "claim_boundary": "coordinate mechanics only",
            }
        )
        if not (transform_pass and math.isfinite(target_truth)):
            result["verdict"] = "D224_GENERATED_DATA_POSTERIOR_ROUTE_BLOCKED_WITH_EXACT_RUNTIME_REASON"
            result["verdict_explanation"] = "The scale-consistent generated-data truth does not map to a finite transformed-coordinate posterior target."
            return 1

        starts, start_rows = finite_starts(wrapper, coord_truth)
        start_pass = len(starts) == N_WALKERS
        feasibility_rows.append(
            {
                "check": "finite_start_construction_around_generated_truth",
                "status": "PASS" if start_pass else "FAIL",
                "evidence": f"finite_starts={len(starts)}/{N_WALKERS}; attempts={len(start_rows)}; radius={START_RADIUS}",
                "claim_boundary": "start geometry only",
            }
        )
        if not start_pass:
            result["verdict"] = "D224_GENERATED_DATA_POSTERIOR_ROUTE_BLOCKED_WITH_EXACT_RUNTIME_REASON"
            result["verdict_explanation"] = f"Only {len(starts)} finite transformed starts were constructed around the generated-data truth."
            return 1

        mechanics = run_mechanics(wrapper, starts)
        mechanics_pass = (
            mechanics["chain_shape"] == [N_STEPS, N_WALKERS, EXPECTED_NDIM]
            and mechanics["all_log_prob_finite"] is True
            and math.isfinite(float(mechanics["acceptance_fraction"]))
        )
        mechanics_row = {
            "sample_seed": seed,
            "nobs": nobs,
            "scale": scale,
            "walkers": N_WALKERS,
            "steps": N_STEPS,
            "target_truth": target_truth,
            **mechanics,
            "mechanics_pass": mechanics_pass,
        }
        mechanics_rows.append(mechanics_row)
        feasibility_rows.append(
            {
                "check": "tiny_generated_data_posterior_mechanics_rung",
                "status": "PASS" if mechanics_pass else "FAIL",
                "evidence": f"shape={mechanics['chain_shape']}; finite={mechanics['finite_log_prob_count']}/{mechanics['log_prob_count']}; acceptance={mechanics['acceptance_fraction']}",
                "claim_boundary": "bounded mechanics preflight, not convergence or validation",
            }
        )
        if not mechanics_pass:
            result["verdict"] = "D224_GENERATED_DATA_POSTERIOR_ROUTE_BLOCKED_WITH_EXACT_RUNTIME_REASON"
            result["verdict_explanation"] = "The tiny generated-data posterior mechanics rung failed finite-chain gates."
            return 1

        best_minus_truth = float(mechanics["best_target"] - target_truth)
        result.update(
            {
                "verdict": "D224_GENERATED_DATA_POSTERIOR_MECHANICS_PREFLIGHT_PASSES_VALIDATION_OPEN",
                "committee_validation_status": "independent_synthetic_known_truth_validation_still_open",
                "verdict_explanation": (
                    "D224 shows that the generated-data posterior route is mechanically runnable for limited B16 on one D198/D196 accepted-amplitude sample: "
                    "the scale-consistent truth replays finitely, transforms to the D110 coordinate system, yields finite starts, and completes a tiny DIME mechanics rung with finite log probabilities. "
                    "This narrows the blocker from basic feasibility to a reviewed generated-data posterior/equivalent validation ladder. It does not close committee validation because the rung is tiny, single-sample, and not a convergence or recovery protocol."
                ),
                "sample_seed": seed,
                "sample_nobs": nobs,
                "sample_scale": scale,
                "target_truth": target_truth,
                "best_minus_truth_target_in_tiny_chain": best_minus_truth,
                "d213_summary": d213_summary,
                "artifacts": {
                    "feasibility_matrix": rel(FEASIBILITY_TSV),
                    "mechanics_summary": rel(MECHANICS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d198_result_sha256": sha256(D198_RESULT),
                    "d198_points_sha256": sha256(D198_POINTS),
                    "d213_result_sha256": sha256(D213_RESULT),
                    "d213_matrix_sha256": sha256(D213_MATRIX),
                    "d196_recovery_sha256": sha256(D196_RECOVERY),
                },
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D224_GENERATED_DATA_POSTERIOR_ROUTE_BLOCKED_WITH_EXACT_RUNTIME_REASON"
        result["committee_validation_status"] = "independent_synthetic_known_truth_validation_still_open"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-60:]
        return 1
    finally:
        write_tsv(
            FEASIBILITY_TSV,
            feasibility_rows,
            ["check", "status", "evidence", "claim_boundary"],
        )
        write_tsv(
            MECHANICS_TSV,
            mechanics_rows,
            [
                "sample_seed",
                "nobs",
                "scale",
                "walkers",
                "steps",
                "target_truth",
                "backend_path",
                "seconds",
                "chain_shape",
                "log_prob_shape",
                "finite_log_prob_count",
                "log_prob_count",
                "all_log_prob_finite",
                "accepted_moves",
                "proposal_denominator",
                "acceptance_fraction",
                "initial_best_target",
                "final_best_target",
                "best_target",
                "mechanics_pass",
            ],
        )
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
